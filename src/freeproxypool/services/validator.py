# -*- coding: utf-8 -*-
"""验证服务。

从待验队列批量消费 → 三层验证（TCP / 代理功能 / 多轮复检）→ 写入有效池。
所有统计（``check:last_run`` / ``check:pass_rate`` / ``check:total``）都由本服务
产出 —— 旧版这些统计由旧的 ``helper/scheduler.py`` 写入，而容器里根本不跑那个
进程，导致管理后台"校验"面板长期显示为空。
"""
import random
import signal
import time

from .. import config_center as cc
from ..core.logging import attach_redis_sink, get_logger, set_log_level
from ..core.version import VERSION
from ..db.queue import ProxyQueue
from ..helper.check import check

log = get_logger("validator")

#: 单批消费条数
BATCH_SIZE = 200
#: 队列为空时的休眠秒数
IDLE_SLEEP = 3
#: 队列校验进度统计周期的最长秒数：采集持续入队时队列可能长期抽不空，
#: 到期后按当前队列深度滚动开启新周期，保证进度能正常收口。
CYCLE_MAX_SECONDS = 600

_running = True

#: 当前"抽干待验队列"这一轮的进度状态（P1-3）
#: total = 本轮开始时的队列深度；checked = 本轮已校验条数
_cycle = {"total": 0, "checked": 0, "started_at": 0.0}


def _stop(_signum=None, _frame=None):
    global _running
    _running = False
    log.info("验证服务收到退出信号，准备停止")


def _record_source_outcomes(proxies) -> None:
    """把本批校验结果按采集来源累计，供采集端按来源质量排序入队。

    只统计真实校验结果：``deferred``（目标看护跳过）与未落账的条目不参与，
    通过记 passed+1、其余结果记 checked+1。统计失败不影响主流程。
    """
    totals = {}
    for proxy in proxies or []:
        outcome = getattr(proxy, "_check_outcome", "")
        if not outcome or outcome == "deferred":
            continue
        names = getattr(proxy, "source", None) or []
        if isinstance(names, str):
            names = names.split("/")
        passed_add = 1 if outcome == "pass" else 0
        for name in names:
            name = str(name).strip()
            if not name:
                continue
            passed, checked = totals.get(name, (0, 0))
            totals[name] = (passed + passed_add, checked + 1)
    for name, (passed, checked) in totals.items():
        try:
            cc.record_fetcher_outcome(name, passed, checked)
        except Exception:
            pass


def validate_batch(queue: ProxyQueue = None) -> dict:
    """消费一批待验代理并完成校验，返回统计。

    v0.1.0（P1-3）：写进度记录 —— 线上待验队列曾积压 4.5 万条，
    "还剩多少要验"是值班最想知道的事。
    """
    from ..helper import progress

    queue = queue or ProxyQueue()

    if not _cycle["total"]:
        # 新一轮"抽干队列"：先把起始深度记为总量
        try:
            depth = queue.depth()
        except Exception:
            depth = 0
        _cycle["total"] = depth
        _cycle["checked"] = 0
        _cycle["started_at"] = time.time()
        if depth:
            progress.start("check", depth, "正在校验待验队列")

    items = queue.pop_batch(BATCH_SIZE)
    if not items:
        if _cycle["total"]:
            progress.finish("check", checked=min(_cycle["checked"], _cycle["total"]),
                            total=_cycle["total"], message="待验队列已抽干")
            _cycle["total"] = 0
            _cycle["checked"] = 0
            _cycle["started_at"] = 0.0
        return {"checked": 0, "passed": 0, "failed": 0, "deferred": 0,
                "added": 0, "removed": 0}

    # v0.1.0：载荷携带采集来源，兼容旧的裸 ip:port 条目
    from ..db.queue import decode
    proxies = [decode(item) for item in items]
    stats = check(proxies, work_type="raw")
    _record_source_outcomes(proxies)
    # checked 已含全部条目（helper.check._run 维持 passed + failed + deferred
    # == checked），直接用它做分母；旧代码再 + failed 会把失败条数重复计入、
    # 稀释通过率。目标看护生效时 deferred 是"没验"而不是"失败"，同样剔除。
    deferred = stats.get("deferred", 0)
    effective = max(1, stats.get("checked", 0) - deferred)
    pass_rate = round(stats.get("passed", 0) / effective, 4)

    cc.mark_stat("check:last_total", stats.get("passed", 0))
    cc.mark_stat("check:last_run")
    cc.mark_stat("check:pass_rate", pass_rate)
    cc.mark_stat("check:total",
                 int(cc.get_stat("check:total", 0)) + stats.get("checked", 0))

    now = time.time()
    if _cycle["total"] and (
        _cycle["checked"] + len(items) >= _cycle["total"]
        or (now - (_cycle.get("started_at") or now)) > CYCLE_MAX_SECONDS
    ):
        # 已处理完本轮初始估算量，或周期超时仍在持续入队：
        # 收口当前周期并按最新队列深度滚动开启新周期，避免 checked 无限大于 total。
        try:
            new_depth = queue.depth()
        except Exception:
            new_depth = 0
        _cycle["total"] = max(new_depth, len(items))
        _cycle["checked"] = len(items)
        _cycle["started_at"] = now
        progress.start("check", _cycle["total"], "正在校验待验队列")
    else:
        _cycle["checked"] += len(items)
        # 起始深度没测到或并发队列比估算更深时，总量不小于已校验数
        _cycle["total"] = max(_cycle["total"], _cycle["checked"])
        if not _cycle.get("started_at"):
            _cycle["started_at"] = now

    progress.update("check", checked=_cycle["checked"], total=_cycle["total"],
                    passed=stats.get("passed", 0), failed=stats.get("failed", 0),
                    message="已校验 %d/%d 条" % (_cycle["checked"], _cycle["total"]))

    log.info("本批验证完成：消费 %d 条，通过 %d 条，入池 %d 条，通过率 %.1f%%",
             len(items), stats.get("passed", 0), stats.get("added", 0), pass_rate * 100)
    if deferred:
        log.info("目标看护跳过 %d 条（校验目标疑似不可达，失败不惩罚，待目标恢复后重验）",
                 deferred)
    return stats


def main() -> None:
    signal.signal(signal.SIGINT, _stop)
    signal.signal(signal.SIGTERM, _stop)

    set_log_level(cc.get("LOG_LEVEL", "INFO"))
    attach_redis_sink(cc.KEY_LOGS, max_logs=2000)
    log.info("FreeProxyPool 验证服务 v%s 已启动", VERSION)

    queue = ProxyQueue()
    while _running:
        try:
            stats = validate_batch(queue)
            if not stats.get("checked"):
                time.sleep(IDLE_SLEEP)
        except Exception as exc:
            log.error("验证轮次异常：%s", exc, exc_info=True)
            time.sleep(IDLE_SLEEP)

    log.info("验证服务已退出")


if __name__ == "__main__":
    main()
# -*- coding: utf-8 -*-
"""已知不可用 / 需要额外前置条件的采集源（全部默认禁用）。

保留这些定义而不是直接删除，原因有二：

1. **留痕**。这些源都曾经工作过，写明"什么时候、因为什么失效"，
   比删掉之后过半年又有人重新加回来强。
2. **可恢复**。多数站点只是临时改版或封禁了裸 UA 抓取，
   站点恢复后把 ``enabled`` 改回 True（或在管理后台勾选）即可复用，
   不需要重新写解析逻辑。

所有源的 ``status_note`` 会展示在管理后台的采集源列表里。
"""
from ..baseFetcher import BaseFetcher


class Daili66Fetcher(BaseFetcher):
    """66 代理（66ip.cn）。"""

    name = "daili66"
    url = "http://www.66ip.cn/"
    enabled = False
    status_note = "服务器对裸 UA 抓取返回 403；免费列表页改版，原 mo.php 接口已 404。需补 Cookie + Referer 并适配新页面结构。"


class DocipFetcher(BaseFetcher):
    """多利代理（docip.com）。"""

    name = "docip"
    url = "http://www.docip.com/"
    enabled = False
    status_note = "域名已出售并重定向到 hugedomains.com，端点不可用。"


class FreeVPNNodeFetcher(BaseFetcher):
    """FreeVPNNode。"""

    name = "freevpnnode"
    url = "https://www.freevpnnode.com/free-proxy-list/"
    enabled = False
    status_note = "列表页重定向后无有效表格数据，代理数据依赖 JS 加载，requests 拿不到。"


class GoodipsFetcher(BaseFetcher):
    """ goodness 代理（goodips.cn）。"""

    name = "goodips"
    url = "http://www.goodips.cn/"
    enabled = False
    status_note = "域名 DNS 已无法解析，端点不可用。"


class IhuanFetcher(BaseFetcher):
    """小幻代理（ip.ihuan.me）。"""

    name = "ihuan"
    url = "https://ip.ihuan.me/"
    enabled = False
    is_html = True
    status_note = "免费代理数据已停更三年，几乎不可用。"


class KxdailiFetcher(BaseFetcher):
    """快代理（kxdaili.com）。"""

    name = "kxdaili"
    url = "http://www.kxdaili.com/dailiip.html"
    enabled = False
    is_html = True
    status_note = "站点可达但代理列数据约 800 天未更新；部署服务器出口 IP 曾被站点按 IP 封禁（连续 500）。"


class ProxiflyFetcher(BaseFetcher):
    """Proxifly。"""

    name = "proxifly"
    url = "https://proxifly.dev/free-proxy"
    enabled = False
    status_note = "正文为 JS 动态加载，requests 只能拿到空壳页面；已知 API 端点返回空响应。需无头浏览器或反向其内部 API。"


# ---- 2026-12-12 核实：以下 GitHub 原始列表的仓库已被删除，或上游文件已移除 ----
# 定义保留在此而不是直接删掉：管理后台仍能看到源名与失效原因，
# 已经写进配置中心的启停 / URL 覆盖也不会因为源名消失而变成悬空配置。
# 这些源一律清空抓取地址（urls = []）：即使被误开启，也不会再向
# 已失效的端点发请求；原地址写在 status_note 里留痕。


class TheSpeedXFetcher(BaseFetcher):
    """TheSpeedX/PROXY-List —— 原独立的 HTTPS 子列表。"""

    name = "thespeedx"
    url = "https://github.com/TheSpeedX/PROXY-List"
    urls = []
    enabled = False
    status_note = ("上游 https.txt 已从仓库移除（2026-12-12 核实返回 404，"
                   "现仅保留 http.txt / socks4.txt / socks5.txt）。"
                   "HTTP 列表已由 thespeedx_http 源采集，本源无需恢复。")


class PrxchkFetcher(BaseFetcher):
    """prxchk/proxy-list。"""

    name = "prxchk"
    url = "https://github.com/prxchk/proxy-list"
    urls = []
    enabled = False
    status_note = ("列表自 2024-04 起停更（2026-12-12 核实最后提交仍为 2024-04-13，仅 58 条），"
                   "代理几乎全部失效。原路径 proxies/http.txt 已 404；"
                   "如日后恢复更新，现存地址为仓库根目录的 http.txt。")


class Rx4096Fetcher(BaseFetcher):
    """RX4096/proxy-list。"""

    name = "rx4096"
    url = "https://github.com/RX4096/proxy-list"
    urls = []
    enabled = False
    status_note = ("仓库已删除（2026-12-12 核实 GitHub 与原列表地址 online/http.txt、"
                   "online/https.txt 均返回 404）。")


class MertguvencliFetcher(BaseFetcher):
    """mertguvencli/http-proxy-list。"""

    name = "mertguvencli"
    url = "https://github.com/mertguvencli/http-proxy-list"
    urls = []
    enabled = False
    status_note = "仓库已删除（2026-12-12 核实 GitHub 与原列表地址 proxy-list/data.txt 均返回 404）。"


class UptimerBotFetcher(BaseFetcher):
    """UptimerBot/proxy-list。"""

    name = "uptimerbot"
    url = "https://github.com/UptimerBot/proxy-list"
    urls = []
    enabled = False
    status_note = "仓库已删除（2026-12-12 核实 GitHub 与原列表地址 proxies/http.txt 均返回 404）。"
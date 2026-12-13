# -*- coding: utf-8 -*-
"""GitHub 持续维护的免费代理纯文本列表。

这一组是本项目**最稳定**的数据来源：仓库由社区机器人按小时更新，
内容就是一行一个 ``ip:port``，不依赖 HTML 解析、不限速、不需要认证。
"""
from ..baseFetcher import BaseFetcher


class TheSpeedXHttpFetcher(BaseFetcher):
    """TheSpeedX/PROXY-List — HTTP 列表，日更量级。"""

    name = "thespeedx_http"
    url = "https://github.com/TheSpeedX/PROXY-List"
    urls = ["https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt"]


class MonosansFetcher(BaseFetcher):
    """monosans/proxy-list — HTTP 列表。"""

    name = "monosans"
    url = "https://github.com/monosans/proxy-list"
    urls = ["https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt"]


class JetkaiFetcher(BaseFetcher):
    """jetkai/proxy-list — 仅收录"在线可用"的代理。"""

    name = "jetkai"
    url = "https://github.com/jetkai/proxy-list"
    urls = [
        "https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-http.txt",
        "https://raw.githubusercontent.com/jetkai/proxy-list/main/online-proxies/txt/proxies-https.txt",
    ]


class MuRongPigFetcher(BaseFetcher):
    """MuRongPIG/Proxy-Master。"""

    name = "murongpig"
    url = "https://github.com/MuRongPIG/Proxy-Master"
    urls = ["https://raw.githubusercontent.com/MuRongPIG/Proxy-Master/main/http.txt"]


class ProxyListToFetcher(BaseFetcher):
    name = "proxylistto"
    url = "https://github.com/proxylist-to/proxy-list"
    urls = ["https://raw.githubusercontent.com/proxylist-to/proxy-list/main/http.txt"]


class RdavydovFetcher(BaseFetcher):
    name = "rdavydov"
    url = "https://github.com/rdavydov/proxy-list"
    urls = ["https://raw.githubusercontent.com/rdavydov/proxy-list/main/proxies/http.txt"]


class IplocateFetcher(BaseFetcher):
    name = "iplocate"
    url = "https://github.com/iplocate/free-proxy-list"
    urls = ["https://raw.githubusercontent.com/iplocate/free-proxy-list/main/protocols/http.txt"]


class Proxy4parsingFetcher(BaseFetcher):
    name = "proxy4parsing"
    url = "https://github.com/proxy4parsing/proxy-list"
    urls = ["https://raw.githubusercontent.com/proxy4parsing/proxy-list/main/http.txt"]


class HendrikbgrFetcher(BaseFetcher):
    name = "hendrikbgr"
    url = "https://github.com/hendrikbgr/Free-Proxy-Repo"
    urls = ["https://raw.githubusercontent.com/hendrikbgr/Free-Proxy-Repo/master/proxy_list.txt"]


class ClarketmFetcher(BaseFetcher):
    name = "clarketm"
    url = "https://github.com/clarketm/proxy-list"
    urls = ["https://raw.githubusercontent.com/clarketm/proxy-list/master/proxy-list-raw.txt"]


class HProxyFetcher(BaseFetcher):
    """hproxy 官方 API，一次可拉上万条。"""

    name = "hproxy"
    url = "https://hproxy.com/free-proxy-list"
    urls = ["https://hproxy.com/api/proxy-list?format=txt&protocol=http&limit=10000"]


class ProxyScrapeFetcher(BaseFetcher):
    """ProxyScrape v4 API。"""

    name = "proxyscrape"
    url = "https://proxyscrape.com/free-proxy-list"
    urls = [
        "https://api.proxyscrape.com/v4/free-proxy-list/get"
        "?request=display_proxies&protocol=http&proxy_format=ipport&format=text"
    ]


class ErcinDedeogluFetcher(BaseFetcher):
    """ErcinDedeoglu/proxies —— 体量较大，默认禁用，按需开启。

    与 :class:`fetcher.sources.socks.HookzofSocks5Fetcher` 是同一个取舍：
    列表有 6.5 万条，单源就能填满采集队列。保留定义是为了让"需要更多
    HTTP 供给"的部署可以在管理后台一键开启，而不用自己找地址、改代码。

    实测（2026-12-13，方法与数据见 docs/06）：去重后约 3.6 万条是现有
    默认源没有的；抽样 100 条的单轮通过率约 7%（现有最大源约 2%）。
    """

    name = "ercindededeoglu"
    url = "https://github.com/ErcinDedeoglu/proxies"
    urls = ["https://raw.githubusercontent.com/ErcinDedeoglu/proxies/main/proxies/http.txt"]
    enabled = False
    status_note = ("单列表约 6.5 万条（其中约 3.6 万条为现有默认源所没有），单源即可填满 5 万条采集队列，"
                   "会挤掉其它来源；默认禁用，需要更多 HTTP 供给时在后台单独启用。"
                   "2026-12-13 抽样单轮通过率约 7%（现有最大源约 2%）。")
"""
FIU Data API Client
FIU数据API客户端 - 支持港美A日股和OTC股票的数据获取和股票搜索

主要功能:
- 港股、A股、美股、日股、OTC股票分时数据获取
- 1日分时和5日分时数据支持
- 股票代码搜索功能
- 自动token管理和刷新
- 线程安全的token获取机制

使用示例:
    from fiu import FiuTrendClient, TrendType, SessionId, fiu_find_stock

    # 趋势数据客户端
    client = FiuTrendClient()

    # 获取港股腾讯1日分时数据
    hk_data = client.get_hk_trend("00700.hk", TrendType.DAILY)

    # 获取A股中国国航5日分时数据
    cn_data = client.get_cn_trend("601888.sh", TrendType.FIVE_DAYS)

    # 获取美股苹果盘中时段1日分时数据
    us_data = client.get_us_trend("AAPL", TrendType.DAILY, SessionId.MARKET)

    # 获取日股丰田1日分时数据
    jp_data = client.get_jp_trend("7203.jp", TrendType.DAILY)

    # 获取OTC股票分时数据
    otc_data = client.get_otc_trend("DIDIY", TrendType.DAILY, SessionId.MARKET)

    # 股票搜索功能
    # 搜索单个股票
    symbol_info = fiu_find_stock("腾讯")
    print(f"股票: {symbol_info['chineseName']} ({symbol_info['marketSymbol']})")

环境变量配置:
    FIU_AUTH_URL: FIU认证服务器URL
    FIU_AUTH_MOBILE: 登录手机号
    FIU_AUTH_VERIFY_CODE: 验证码
    SEARCH_TOKEN: 搜索API认证令牌（可选）
"""

from .fiu_trend import (
    FiuTrendClient,
    TrendType,
    SessionId,
)

from .fiu_kline import (
    FiuKLineClient,
    KLineType,
    CandleMode,
    OrderMode,
    TimeMode,
)

from .fiu_search_symbol import (
    search_list as search_symbols,
    search_one as search_symbol,
)


__version__ = "1.0.0"
__author__ = "FIU Data Team"

# 导出主要类和枚举
__all__ = [
    "FiuTrendClient",
    "TrendType",
    "SessionId",
    "fiu_find_stock",
    "fiu_find_stocks",
    "FiuKLineClient",
    "KLineType",
    "CandleMode",
    "OrderMode",
    "TimeMode",
]


# 默认客户端实例（可选）
def create_client() -> FiuTrendClient:
    """
    创建默认的FiuTrendClient实例

    Returns:
        FiuTrendClient: 配置好的客户端实例
    """
    return FiuTrendClient()


def create_kline_client() -> FiuKLineClient:
    """
    创建默认的FiuKLineClient实例

    Returns:
        FiuKLineClient: 配置好的K线数据客户端实例
    """
    return FiuKLineClient()


# 便捷函数
def fiu_find_stock(keyword: str) -> dict:
    """
    便捷函数：搜索股票代码

    Args:
        keyword: 搜索关键词（股票代码、公司名称等）

    Returns:
        dict: 股票信息，包含symbol, marketSymbol, chineseName等字段
    """
    return search_symbol(keyword)


def fiu_find_stocks(keyword: str) -> list:
    """
    便捷函数：搜索多个匹配的股票代码

    Args:
        keyword: 搜索关键词（股票代码、公司名称等）

    Returns:
        list: 股票信息列表
    """
    return search_symbols(keyword)

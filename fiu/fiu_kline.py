from datetime import datetime
from zoneinfo import ZoneInfo
import requests
import json
import os
import logging
from typing import Dict, Any, Optional
from enum import Enum

try:
    from .fiu_trend import get_fiu_token_manager
except ImportError:
    from fiu_trend import get_fiu_token_manager


class KLineType(Enum):
    """K线类型枚举"""

    DAILY = 0
    WEEKLY = 1
    MONTHLY = 2
    QUARTERLY = 3
    YEARLY = 4
    MIN1 = 5
    MIN5 = 6
    MIN15 = 7
    MIN30 = 8
    MIN60 = 9
    MIN120 = 10
    MIN3 = 11
    MIN240 = 12


class CandleMode(Enum):
    """复权模式枚举"""

    NO_ADJ = 0
    FRONT_ADJ = 1
    BACK_ADJ = 2


class OrderMode(Enum):
    """排序方式枚举"""

    DESC = 0
    ASC = 1


class TimeMode(Enum):
    """时间模式枚举"""

    REALTIME = 0
    DELAY = 1


class FiuKLineClient:
    """FIU K线数据客户端"""

    def __init__(self):
        self._token_manager = get_fiu_token_manager()
        self.base_headers = {
            "Org-Data-Enable": "false",
            "Dept-Code": os.getenv("FIU_DEPT_CODE"),
            "Tenant-Id": os.getenv("FIU_TENANT_ID"),
            "Authorization": os.getenv("FIU_BASIC_AUTHORIZATION"),
            "User-Agent": "Apifox/1.0.0 (https://apifox.com)",
            "Content-Type": "application/json",
            "Accept": "*/*",
            "Connection": "keep-alive",
        }
        self.otc_base_headers = {
            "User-Agent": "Apifox/1.0.0 (https://apifox.com)",
            "Content-Type": "application/json",
            "Accept": "*/*",
            "Connection": "keep-alive",
        }

    def _get_fiu_auth_header(self) -> str:
        """获取FIU认证头"""
        if self._token_manager:
            token = self._token_manager.get_fiu_token()
            if token:
                return f"bearer {token}"
        return ""

    def _make_request(
        self,
        url: str,
        payload: Dict[str, Any],
        use_fiu_auth: bool = True,
        headers: Optional[Dict[str, str]] = None,
    ) -> Dict[str, Any]:
        """发起请求"""
        if headers:
            request_headers = headers.copy()
        else:
            request_headers = (
                self.base_headers.copy()
                if use_fiu_auth
                else self.otc_base_headers.copy()
            )

        # Add Fiu-Auth header with current token
        if use_fiu_auth:
            fiu_auth = self._get_fiu_auth_header()
            if fiu_auth:
                request_headers["Fiu-Auth"] = fiu_auth

        response = requests.post(url, headers=request_headers, data=json.dumps(payload))
        response.raise_for_status()
        return response.json()

    def build_req_date(
        self,
        date: str = "",
        kline_type: KLineType = KLineType.MIN1,
        tz: ZoneInfo = ZoneInfo("Asia/Shanghai"),
    ) -> str:
        """构建请求日期
        - date: 查询日期/时间

        K线类型为日周月季年时，时间必须为格式为"yyyy-MM-dd"这种时间格式。
        K线类型为分K级别时，时间必须为格式为"yyyy-MM-dd HH:mm:ss"这种时间格式。
        """
        if date:
            return date

        now_time = datetime.now(tz)
        if kline_type in [
            KLineType.MIN1,
            KLineType.MIN5,
            KLineType.MIN15,
        ]:
            return now_time.strftime("%Y-%m-%d %H:%M:%S")
        return now_time.strftime("%Y-%m-%d")

    def get_hk_kline(
        self,
        symbol: str,
        kline_type: KLineType = KLineType.MIN1,
        candle_mode: CandleMode = CandleMode.NO_ADJ,
        order_mode: OrderMode = OrderMode.DESC,
        date: str = "",
        time_mode: TimeMode = TimeMode.REALTIME,
        number: int = 200,
    ) -> Dict[str, Any]:
        """
        获取港股K线数据

        Args:
            symbol: 股票代码
            kline_type: K线类型
            candle_mode: 复权模式
            order_mode: 排序方式
            date: 查询日期/时间
            time_mode: 时间模式
            number: 查询条数
        """
        url = "https://mdci.szfiu.com/h5/stock/hk/ss/v1/chart/kline/list"
        payload = {
            "candleMode": candle_mode.value,
            "date": self.build_req_date(date, kline_type),
            "number": number,
            "orderMode": order_mode.value,
            "symbol": symbol,
            "timeMode": time_mode.value,
            "type": kline_type.value,
        }
        return self._make_request(url, payload)

    def get_cn_kline(
        self,
        symbol: str,
        kline_type: KLineType = KLineType.MIN1,
        candle_mode: CandleMode = CandleMode.NO_ADJ,
        order_mode: OrderMode = OrderMode.DESC,
        date: str = "",
        time_mode: TimeMode = TimeMode.REALTIME,
        number: int = 200,
    ) -> Dict[str, Any]:
        """
        获取A股K线数据

        Args:
            symbol: 股票代码
            kline_type: K线类型
            candle_mode: 复权模式
            order_mode: 排序方式
            date: 查询日期/时间
            time_mode: 时间模式
            number: 查询条数
        """
        url = "https://mdci.szfiu.com/h5/stock/hs/lv1/v1/chart/kline/list"
        payload = {
            "candleMode": candle_mode.value,
            "date": self.build_req_date(date, kline_type),
            "number": number,
            "orderMode": order_mode.value,
            "symbol": symbol,
            "timeMode": time_mode.value,
            "type": kline_type.value,
        }
        return self._make_request(url, payload)

    def get_us_kline(
        self,
        symbol: str,
        kline_type: KLineType = KLineType.MIN1,
        candle_mode: CandleMode = CandleMode.NO_ADJ,
        order_mode: OrderMode = OrderMode.DESC,
        date: str = "",
        time_mode: TimeMode = TimeMode.REALTIME,
        number: int = 200,
    ) -> Dict[str, Any]:
        """
        获取美股K线数据

        Args:
            symbol: 股票代码
            kline_type: K线类型
            candle_mode: 复权模式
            order_mode: 排序方式
            date: 查询日期/时间
            time_mode: 时间模式
            number: 查询条数
        """
        url = "https://mdci.szfiu.com/h5/stock/us/nasdq/v1/chart/kline/list"
        payload = {
            "candleMode": candle_mode.value,
            "date": self.build_req_date(date, kline_type, ZoneInfo("America/New_York")),
            "number": number,
            "orderMode": order_mode.value,
            "symbol": symbol,
            "timeMode": time_mode.value,
            "type": kline_type.value,
        }
        return self._make_request(url, payload)

    def get_jp_kline(
        self,
        symbol: str,
        kline_type: KLineType = KLineType.MIN1,
        candle_mode: CandleMode = CandleMode.NO_ADJ,
        order_mode: OrderMode = OrderMode.DESC,
        date: str = "",
        time_mode: TimeMode = TimeMode.REALTIME,
        number: int = 200,
    ) -> Dict[str, Any]:
        """
        获取日股K线数据

        Args:
            symbol: 股票代码
            kline_type: K线类型
            candle_mode: 复权模式
            order_mode: 排序方式
            date: 查询日期/时间
            time_mode: 时间模式
            number: 查询条数
        """
        url = "https://mdci.szfiu.com/h5/stock/jp/v1/chart/kline/list"
        payload = {
            "candleMode": candle_mode.value,
            "date": self.build_req_date(date, kline_type, ZoneInfo("Asia/Tokyo")),
            "number": number,
            "orderMode": order_mode.value,
            "symbol": symbol,
            "timeMode": time_mode.value,
            "type": kline_type.value,
        }
        return self._make_request(url, payload)

    def get_otc_kline(
        self,
        symbol: str,
        kline_type: KLineType = KLineType.MIN1,
        candle_mode: CandleMode = CandleMode.NO_ADJ,
        order_mode: OrderMode = OrderMode.DESC,
        date: str = "",
        time_mode: TimeMode = TimeMode.REALTIME,
        number: int = 200,
    ) -> Dict[str, Any]:
        """
        获取OTC股票K线数据

        Args:
            symbol: 股票代码
            kline_type: K线类型
            candle_mode: 复权模式
            order_mode: 排序方式
            date: 查询日期/时间
            time_mode: 时间模式
            number: 查询条数
        """
        url = "https://mdcc.szfiu.com/api/stock/us/otc/v2/kline/page"
        payload = {
            "candleMode": candle_mode.value,
            "date": self.build_req_date(date, kline_type),
            "number": number,
            "orderMode": order_mode.value,
            "symbol": symbol,
            "timeMode": time_mode.value,
            "type": kline_type.value,
        }
        return self._make_request(
            url, payload, use_fiu_auth=False, headers=self.otc_base_headers
        )


if __name__ == "__main__":
    # Test code
    client = FiuKLineClient()

    try:
        print("Testing Hong Kong stock K-line data:")
        hk_data = client.get_hk_kline("00700.hk", KLineType.MIN1, number=5)
        print(f"HK data success: {hk_data.get('success')}")
        records = hk_data.get("data", {}).get("records", [])
        print(f"HK data count: {len(records)}")

        print("\nTesting A stock K-line data:")
        cn_data = client.get_cn_kline("600519.sh", KLineType.MIN1, number=5)
        print(f"CN data success: {cn_data.get('success')}")
        records = cn_data.get("data", {}).get("records", [])
        print(f"CN data count: {len(records)}")

        print("\nTesting US stock K-line data:")
        us_data = client.get_us_kline("AAPL", KLineType.MIN1, number=5)
        print(f"US data success: {us_data.get('success')}")
        records = us_data.get("data", {}).get("records", [])
        print(f"US data count: {len(records)}")

        print("\nTesting Japan stock K-line data:")
        jp_data = client.get_jp_kline("7203.jp", KLineType.MIN1, number=5)
        print(f"JP data success: {jp_data.get('success')}")
        records = jp_data.get("data", {}).get("records", [])
        print(f"JP data count: {len(records)}")

        print("\nTesting OTC stock K-line data:")
        otc_data = client.get_otc_kline("DIDIY", KLineType.MIN1, number=5)
        print(f"OTC data success: {otc_data.get('success')}")
        records = otc_data.get("data", {}).get("list", [])
        print(f"OTC data count: {len(records)}")

    except Exception as e:
        print(f"Error: {e}")

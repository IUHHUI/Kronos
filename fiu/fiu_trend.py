import requests
import json
import os
import threading
import logging
from datetime import datetime
from typing import Dict, Any, Optional
from enum import Enum


class TrendType(Enum):
    DAILY = 1
    FIVE_DAYS = 5


class SessionId(Enum):
    PRE_MARKET = -1
    MARKET = 1
    AFTER_MARKET = -2
    ALL_DAY = 2


class FiuTokenManager:
    """FIU Token管理器 - 基于时间检查的简单token刷新"""

    def __init__(self):
        """
        初始化Token管理器

        Args:
            token_url: 获取token的URL
        """
        self.logger = logging.getLogger(__name__)
        self._token_fiu_auth = ""
        self._token_lock = threading.Lock()
        self._last_refresh = None

        # 首次获取token
        self._fetch_token()

    def _fetch_token(self) -> bool:
        self._fetch_fiu_auth_token()
        return True

    def _fetch_fiu_auth_token(self) -> bool:
        auth_url = os.getenv("FIU_AUTH_URL", "")
        mobile = os.getenv("FIU_AUTH_MOBILE", "")
        verifycode = os.getenv("FIU_AUTH_VERIFY_CODE", "")

        if auth_url and mobile and verifycode:
            url = auth_url + "/oauth/token"
            headers = {
                "Content-Type": "application/x-www-form-urlencoded",
                "Authorization": os.getenv("FIU_BASIC_AUTHORIZATION"),
                "Tenant-Id": os.getenv("FIU_TENANT_ID"),
                "Dept-Code": os.getenv("FIU_DEPT_CODE"),
            }
            data = {
                "grant_type": "sms_code",
                "mobile": mobile,
                "id": "",
                "code": "DynamicCode",
                "value": verifycode,
            }

            try:
                response = requests.post(url, headers=headers, data=data)
                response.raise_for_status()

                json_data = response.json()
                data_payload = json_data.get("data")
                if data_payload:
                    access_token = data_payload.get("access_token")
                    if access_token:
                        self._token_fiu_auth = access_token
                        return True
            except Exception as e:
                self.logger.error(f"获取FIU API令牌失败: {str(e)}")
        return False

    def get_fiu_token(self) -> str:
        """
        获取当前有效的token，如果超过50分钟则自动刷新

        Returns:
            str: 当前token
        """
        if self._should_refresh_token():
            self.logger.debug("Token已超过50分钟，开始自动刷新...")
            with self._token_lock:
                if self._should_refresh_token():
                    self._fetch_token()

        return self._token_fiu_auth

    def _should_refresh_token(self) -> bool:
        """
        检查是否应该刷新token（超过10分钟）

        Returns:
            bool: 是否应该刷新token
        """
        if not self._last_refresh:
            return True

        elapsed = datetime.now() - self._last_refresh
        return elapsed.total_seconds() > 10 * 60  # 10分钟


# 全局token管理器实例
_token_manager = None
_token_manager_lock = threading.Lock()


def get_fiu_token_manager() -> Optional[FiuTokenManager]:
    """
    获取全局FIU token管理器实例

    Returns:
        FiuTokenManager: token管理器实例，如果未配置则返回None
    """
    global _token_manager

    if _token_manager is None:
        with _token_manager_lock:
            if _token_manager is None:
                try:
                    _token_manager = FiuTokenManager()
                except Exception as e:
                    logging.getLogger(__name__).error(
                        f"初始化FIU token管理器失败: {str(e)}"
                    )
                    return None

    return _token_manager


class FiuTrendClient:
    def __init__(self):
        self._token_manager = get_fiu_token_manager()
        self.base_headers = {
            "Org-Data-Enable": "false",
            "Authorization": os.getenv("FIU_BASIC_AUTHORIZATION"),
            "Tenant-Id": os.getenv("FIU_TENANT_ID"),
            "Dept-Code": os.getenv("FIU_DEPT_CODE"),
            "User-Agent": "Apifox/1.0.0 (https://apifox.com)",
            "Content-Type": "application/json",
            "Accept": "*/*",
            "Connection": "keep-alive",
        }

    def _get_fiu_auth_header(self) -> str:
        if self._token_manager:
            token = self._token_manager.get_fiu_token()
            if token:
                return f"bearer {token}"
        return ""

    def _make_request(
        self,
        url: str,
        payload: Dict[str, Any],
        headers: Optional[Dict[str, str]] = None,
    ) -> Dict[str, Any]:
        request_headers = self.base_headers.copy()

        # Add Fiu-Auth header with current token
        fiu_auth = self._get_fiu_auth_header()
        if fiu_auth:
            request_headers["Fiu-Auth"] = fiu_auth

        if headers:
            request_headers.update(headers)

        response = requests.post(url, headers=request_headers, data=json.dumps(payload))
        response.raise_for_status()
        return response.json()

    def get_hk_trend(
        self,
        symbol: str,
        trend_type: TrendType = TrendType.DAILY,
        search_mode: int = 0,
        time_mode: int = 0,
    ) -> Dict[str, Any]:
        url = "https://mdci.szfiu.com/h5/stock/hk/ss/v1/chart/trend"
        payload = {
            "searchMode": search_mode,
            "symbol": symbol,
            "timeMode": time_mode,
            "trendType": trend_type.value,
        }
        return self._make_request(url, payload)

    def get_cn_trend(
        self,
        symbol: str,
        trend_type: TrendType = TrendType.DAILY,
        search_mode: int = 0,
        time_mode: int = 1,
    ) -> Dict[str, Any]:
        url = "https://mdci.szfiu.com/h5/stock/hs/lv1/v1/chart/trend"
        payload = {
            "searchMode": search_mode,
            "symbol": symbol,
            "timeMode": time_mode,
            "trendType": trend_type.value,
        }
        return self._make_request(url, payload)

    def get_us_trend(
        self,
        symbol: str,
        trend_type: TrendType = TrendType.DAILY,
        session_id: SessionId = SessionId.MARKET,
        search_mode: int = 0,
        time_mode: int = 0,
    ) -> Dict[str, Any]:
        url = "https://mdci.szfiu.com/h5/stock/us/nasdq/v1/chart/trend"
        payload = {
            "searchMode": search_mode,
            "sessionId": session_id.value,
            "symbol": symbol,
            "timeMode": time_mode,
            "trendType": trend_type.value,
        }
        return self._make_request(url, payload)

    def get_jp_trend(
        self,
        symbol: str,
        trend_type: TrendType = TrendType.DAILY,
        search_mode: int = 0,
        time_mode: int = 0,
    ) -> Dict[str, Any]:
        url = "https://mdci.szfiu.com/h5/stock/jp/v1/chart/trend"
        payload = {
            "searchMode": search_mode,
            "symbol": symbol,
            "timeMode": time_mode,
            "trendType": trend_type.value,
        }
        return self._make_request(url, payload)

    def get_otc_trend(
        self,
        symbol: str,
        trend_type: TrendType = TrendType.DAILY,
        session_id: SessionId = SessionId.MARKET,
    ) -> Dict[str, Any]:
        url = "https://mdcc.szfiu.com/api/stock/us/otc/v1/trend"
        payload = {
            "sessionId": session_id.value,
            "symbol": symbol,
            "trendtype": str(trend_type.value),
        }
        headers = {
            "User-Agent": "Apifox/1.0.0 (https://apifox.com)",
            "Content-Type": "application/json",
            "Accept": "*/*",
            "Host": "mdcc.szfiu.com",
            "Connection": "keep-alive",
        }
        return self._make_request(url, payload, headers)


if __name__ == "__main__":
    client = FiuTrendClient()

    try:
        print("Testing Hong Kong stock trend data:")
        hk_data = client.get_hk_trend("00700.hk", TrendType.DAILY)
        print(f"HK data success: {hk_data.get('success')}")
        print(f"HK data count: {len(hk_data.get('data', []))}")

        print("\nTesting A-share stock trend data:")
        cn_data = client.get_cn_trend("601888.sh", TrendType.DAILY)
        print(f"CN data success: {cn_data.get('success')}")
        print(f"CN data count: {len(cn_data.get('data', []))}")

        print("\nTesting US stock trend data:")
        us_data = client.get_us_trend("AAPL", TrendType.DAILY, SessionId.MARKET)
        print(f"US data success: {us_data.get('success')}")
        print(f"US data count: {len(us_data.get('data', []))}")

        print("\nTesting Japan stock trend data:")
        jp_data = client.get_jp_trend("7203.jp", TrendType.DAILY)
        print(f"JP data success: {jp_data.get('success')}")
        print(f"JP data count: {len(jp_data.get('data', []))}")

        print("\nTesting OTC stock trend data:")
        otc_data = client.get_otc_trend("DIDIY", TrendType.DAILY, SessionId.MARKET)
        print(f"OTC data success: {otc_data.get('success')}")
        print(f"OTC data count: {len(otc_data.get('data', []))}")

    except Exception as e:
        print(f"Error: {e}")

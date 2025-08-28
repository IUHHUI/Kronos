# 港股K线数据


## 参数说明：
- symbol: 股票代码
- candleMode: 复权模式：0（不复权）、1（前复权）、2（后复权）。默认值:0。
- orderMode: 排序方式：0（日期倒序）、1（正序）。默认值:0。
- date: 查询日期/时间。<br/>K线类型为日周月季年时，时间格式为"yyyy-MM-dd"。<br/>K线类型为分K级别时，时间必须为格式为"yyyy-MM-dd HH:mm:ss", 默认值:0。
- timeMode: 时间模式：0（实时）、1（延时）。默认值:0。
- number: 查询条数。默认值:200。
- type: K线类型：0（日）、1（周）、2（月）、3（季）、4（年）、5（1分）、6（5分）、7（15分）、8（30分）、9（60分）、10（120分）、11（3分）、11（240分）。默认值:5。


## 请求:
``` python
import requests
import json

url = "https://mdci.szfiu.com/h5/stock/hk/ss/v1/chart/kline/list"

payload = json.dumps({
   "candleMode": 0,
   "date": "2025-08-29 11:00:00",
   "number": 100,
   "orderMode": 0,
   "symbol": "00700.hk",
   "timeMode": 0,
   "type": 5
})
headers = {
   'User-Agent': 'Apifox/1.0.0 (https://apifox.com)',
   'Content-Type': 'application/json',
   'Accept': '*/*',
   'Host': 'mdci.szfiu.com',
   'Connection': 'keep-alive'
}

response = requests.request("POST", url, headers=headers, data=payload)

print(response.text)
```


## 返回：
``` json
{
    "code": 200,
    "success": true,
    "data": {
        "pages": 18207,
        "current": 1,
        "size": 100,
        "total": 100,
        "records": [
            {
                "date": "2025-08-29 11:00:00",
                "open": 595.500000,
                "close": 596.000000,
                "low": 595.500000,
                "high": 596.000000,
                "volume": 34710.0,
                "amount": 20682745.000000,
                "change": 0.500000,
                "changeRate": 0.08,
                "turnoverRate": null,
                "preClose": 594.000000,
                "totalVolume": 6830181.0,
                "totalAmount": 4079234445.250000
            },
            {
                "date": "2025-08-29 10:59:00",
                "open": 596.500000,
                "close": 595.500000,
                "low": 595.500000,
                "high": 596.500000,
                "volume": 50724.0,
                "amount": 30234031.600000,
                "change": -1.000000,
                "changeRate": -0.17,
                "turnoverRate": null,
                "preClose": 594.000000,
                "totalVolume": 6795471.0,
                "totalAmount": 4058551700.250000
            },
            // ... omitted for brevity
            {
                "date": "2025-08-28 15:53:00",
                "open": 594.500000,
                "close": 595.000000,
                "low": 594.000000,
                "high": 595.000000,
                "volume": 50222.0,
                "amount": 29860698.000000,
                "change": 1.000000,
                "changeRate": 0.17,
                "turnoverRate": null,
                "preClose": 599.000000,
                "totalVolume": 19332338.0,
                "totalAmount": 11483778263.910000
            },
            {
                "date": "2025-08-28 15:52:00",
                "open": 594.000000,
                "close": 594.000000,
                "low": 593.500000,
                "high": 594.000000,
                "volume": 103972.0,
                "amount": 61753064.379999,
                "change": 0.500000,
                "changeRate": 0.08,
                "turnoverRate": null,
                "preClose": 599.000000,
                "totalVolume": 19282116.0,
                "totalAmount": 11453917565.910000
            }
        ]
    },
    "msg": "操作成功"
}
```


# A股K线数据

## 请求:
``` python
import requests
import json

url = "https://mdci.szfiu.com/h5/stock/hs/lv1/v1/chart/kline/list"

payload = json.dumps({
   "candleMode": 0,
   "date": "2025-08-29 11:00:00",
   "number": 100,
   "orderMode": 0,
   "symbol": "600519.sh",
   "timeMode": 0,
   "type": 5
})
headers = {
   'User-Agent': 'Apifox/1.0.0 (https://apifox.com)',
   'Content-Type': 'application/json',
   'Accept': '*/*',
   'Host': 'mdci.szfiu.com',
   'Connection': 'keep-alive'
}

response = requests.request("POST", url, headers=headers, data=payload)

print(response.text)
```


## 返回：
``` json
{
    "code": 200,
    "success": true,
    "data": {
        "pages": 3,
        "current": 0,
        "size": 100,
        "total": 211,
        "records": [
            {
                "date": "2025-08-29 11:00:00",
                "open": 1464.510,
                "close": 1463.990,
                "low": 1463.940,
                "high": 1464.550,
                "volume": 15400.000,
                "amount": 22546944.000,
                "change": -0.580,
                "changeRate": -0.0400,
                "turnoverRate": null,
                "preClose": 1464.570,
                "totalVolume": 3675388,
                "totalAmount": 5394339300.00000
            },
            {
                "date": "2025-08-29 10:59:00",
                "open": 1466.050,
                "close": 1464.570,
                "low": 1464.550,
                "high": 1466.100,
                "volume": 24182.000,
                "amount": 35438080.000,
                "change": -1.530,
                "changeRate": -0.1000,
                "turnoverRate": null,
                "preClose": 1466.100,
                "totalVolume": 3659988.000,
                "totalAmount": 5371792356.00000
            },
            {
                "date": "2025-08-29 10:58:00",
                "open": 1466.500,
                "close": 1466.100,
                "low": 1466.030,
                "high": 1466.600,
                "volume": 6700.000,
                "amount": 9825280.000,
                "change": -0.500,
                "changeRate": -0.0300,
                "turnoverRate": null,
                "preClose": 1466.600,
                "totalVolume": null,
                "totalAmount": null
            },
            ...
            {
                "date": "2025-08-28 14:53:00",
                "open": 1445.500,
                "close": 1445.630,
                "low": 1445.100,
                "high": 1445.630,
                "volume": 12700.000,
                "amount": 18358272.000,
                "change": 0.560,
                "changeRate": 0.0400,
                "turnoverRate": null,
                "preClose": 1445.070,
                "totalVolume": null,
                "totalAmount": null
            },
            {
                "date": "2025-08-28 14:52:00",
                "open": 1445.230,
                "close": 1445.070,
                "low": 1444.970,
                "high": 1445.500,
                "volume": 18600.000,
                "amount": 26878976.000,
                "change": -0.270,
                "changeRate": -0.0200,
                "turnoverRate": null,
                "preClose": 1445.340,
                "totalVolume": null,
                "totalAmount": null
            }
        ]
    },
    "msg": "操作成功"
}
```


# 美股K线数据

## 请求:
``` python
import requests
import json

url = "https://mdci.szfiu.com/h5/stock/us/nasdq/v1/chart/kline/list"

payload = json.dumps({
   "candleMode": 0,
   "date": "2025-08-29 11:00:00",
   "number": 100,
   "orderMode": 0,
   "symbol": "AAPL",
   "timeMode": 0,
   "type": 5
})
headers = {
   'User-Agent': 'Apifox/1.0.0 (https://apifox.com)',
   'Content-Type': 'application/json',
   'Accept': '*/*',
   'Host': 'mdci.szfiu.com',
   'Connection': 'keep-alive'
}

response = requests.request("POST", url, headers=headers, data=payload)

print(response.text)
```


## 返回：
``` json
```

# 日股K线数据

## 请求:
``` python
import requests
import json

url = "https://mdci.szfiu.com/h5/stock/jp/v1/chart/kline/list"

payload = json.dumps({
   "candleMode": 0,
   "date": "2025-08-29 11:00:00",
   "number": 100,
   "orderMode": 0,
   "symbol": "7203.jp",
   "timeMode": 0,
   "type": 5
})
headers = {
   'User-Agent': 'Apifox/1.0.0 (https://apifox.com)',
   'Content-Type': 'application/json',
   'Accept': '*/*',
   'Host': 'mdci.szfiu.com',
   'Connection': 'keep-alive'
}

response = requests.request("POST", url, headers=headers, data=payload)

print(response.text)
```


# OTC股K线数据


## 参数说明：
- symbol: OTC股票代码
- candleMode: 复权模式：0（不复权）、1（前复权）、2（后复权）。默认值:0。
- orderMode: 排序方式：0（日期倒序）、1（正序）。默认值:0。
- date: 查询日期/时间。<br/>K线类型为日周月季年时，时间格式为"yyyy-MM-dd"。<br/>K线类型为分K级别时，时间必须为格式为"yyyy-MM-dd HH:mm:ss", 默认值:0。
- timeMode: 时间模式：0（实时）、1（延时）。默认值:0。
- number: 查询条数。默认值:200。
- type: K线类型：0（日）、1（周）、2（月）、3（季）、4（年）、5（1分）、6（5分）、7（15分）、8（30分）、9（60分）、10（120分）、11（3分）、11（240分）。默认值:5。


## 请求:
``` python
import requests
import json

url = "https://mdcc.szfiu.com/api/stock/us/otc/v2/kline/page"

payload = json.dumps({
   "candleMode": 0,
   "date": "2025-08-29 11:00:00",
   "number": 100,
   "orderMode": 0,
   "symbol": "DIDIY",
   "timeMode": 0,
   "type": 5
})
headers = {
   'User-Agent': 'Apifox/1.0.0 (https://apifox.com)',
   'Content-Type': 'application/json',
   'Accept': '*/*',
   'Host': 'mdcc.szfiu.com',
   'Connection': 'keep-alive'
}

response = requests.request("POST", url, headers=headers, data=payload)

print(response.text)
```


## 返回：
``` json
{
	"code": 200,
	"data": {
		"endRow": 99,
		"hasNextPage": false,
		"hasPreviousPage": false,
		"isFirstPage": true,
		"isLastPage": true,
		"list": [
			{
				"amount": 338254.390000,
				"amountLast": 124960987.3954,
				"change": 0.000000,
				"changeRate": 0.0000,
				"close": 5.820000,
				"date": "2025-08-28 16:00:00",
				"high": 5.840000,
				"low": 5.810000,
				"open": 5.830000,
				"preClose": 5.610000,
				"turnoverRate": null,
				"volume": 58161.000000,
				"volumeLast": 21391902
			},
			{
				"amount": 262354.520000,
				"amountLast": 124622733.0054,
				"change": -0.005000,
				"changeRate": -0.0009,
				"close": 5.820000,
				"date": "2025-08-28 15:59:00",
				"high": 5.830000,
				"low": 5.810000,
				"open": 5.825000,
				"preClose": 5.610000,
				"turnoverRate": null,
				"volume": 45070.000000,
				"volumeLast": 21333741
			},
			{
				"amount": 354152.230000,
				"amountLast": 124360378.4854,
				"change": -0.025000,
				"changeRate": -0.0043,
				"close": 5.825000,
				"date": "2025-08-28 15:58:00",
				"high": 5.850000,
				"low": 5.820000,
				"open": 5.850000,
				"preClose": 5.610000,
				"turnoverRate": null,
				"volume": 60614.000000,
				"volumeLast": 21288671
			},
            // ... 列表省略
			{
				"amount": 592076.440000,
				"amountLast": 96220879.3604,
				"change": 0.000000,
				"changeRate": 0.0000,
				"close": 5.840000,
				"date": "2025-08-28 14:23:00",
				"high": 5.840000,
				"low": 5.830000,
				"open": 5.830000,
				"preClose": 5.610000,
				"turnoverRate": null,
				"volume": 101436.000000,
				"volumeLast": 16462345
			},
			{
				"amount": 344747.045000,
				"amountLast": 95628802.9204,
				"change": 0.000000,
				"changeRate": 0.0000,
				"close": 5.840000,
				"date": "2025-08-28 14:22:00",
				"high": 5.840000,
				"low": 5.830000,
				"open": 5.830000,
				"preClose": 5.610000,
				"turnoverRate": null,
				"volume": 59077.000000,
				"volumeLast": 16360909
			},
			{
				"amount": 284735.760000,
				"amountLast": 95284055.8754,
				"change": 0.000000,
				"changeRate": 0.0000,
				"close": 5.840000,
				"date": "2025-08-28 14:21:00",
				"high": 5.840000,
				"low": 5.830000,
				"open": 5.830000,
				"preClose": 5.610000,
				"turnoverRate": null,
				"volume": 48799.000000,
				"volumeLast": 16301832
			}
		],
		"navigateFirstPage": 1,
		"navigateLastPage": 1,
		"navigatePages": 8,
		"navigatepageNums": [
			1
		],
		"nextPage": 0,
		"pageNum": 1,
		"pageSize": 100,
		"pages": 6506,
		"prePage": 0,
		"size": 100,
		"startRow": 0,
		"total": 100
	},
	"msg": "操作成功",
	"success": true
}
```
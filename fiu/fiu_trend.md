# 港股获取分时图数据。

请求参数说明：

- trendType：1：一日分时、5：五日分时
- symbol：股票代码
- searchMode：查询模式，0（全部）
- timeMode：预留字段


请求:
``` python
import requests
import json

url = "https://mdci.szfiu.com/h5/stock/hk/ss/v1/chart/trend"

payload = json.dumps({
   "searchMode": 1,
   "symbol": "00700.hk",
   "timeMode": 0,
   "trendType": 1
})
headers = {
   'Org-Data-Enable': 'false',
   'User-Agent': 'Apifox/1.0.0 (https://apifox.com)',
   'Content-Type': 'application/json',
   'Accept': '*/*',
   'Host': 'mdci.szfiu.com',
   'Connection': 'keep-alive'
}

response = requests.request("POST", url, headers=headers, data=payload)

print(response.text)
```


响应结果：(使用北京时间)
``` json
{
    "code": 200,
    "success": true,
    "data": [
        {
            "time": "2025-08-29 09:31:00",
            "price": 598.000,
            "change": 4.0000,
            "changeRate": 0.67,
            "avgPrice": 595.698,
            "volume": 92297.00,
            "amount": 55094562.50,
            "volumeLast": 757737.0,
            "amountLast": 451226812.750000
        },
        {
            "time": "2025-08-29 09:30:00",
            "price": 595.500,
            "change": 1.5000,
            "changeRate": 0.25,
            "avgPrice": 595.500,
            "volume": 573000.00,
            "amount": 341221500.00,
            "volumeLast": 665440.0,
            "amountLast": 396132250.250000
        }
    ],
    "msg": "操作成功"
}
```


# A股获取分时图数据。


请求参数说明：
- trendType：1：一日分时、5：五日分时
- symbol：股票代码
- searchMode：查询模式，0（全部）
- timeMode：预留字段


请求:
``` python
import requests
import json

url = "https://mdci.szfiu.com/h5/stock/hs/lv1/v1/chart/trend"

payload = json.dumps({
   "searchMode": 0,
   "symbol": "601888.sh",
   "timeMode": 1,
   "trendType": 1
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


响应结果：(使用北京时间)
``` json
{
    "code": 200,
    "success": true,
    "data": [
        {
            "time": "2025-08-29 09:30:00",
            "price": 68.920,
            "change": 0.000,
            "changeRate": 0.00,
            "avgPrice": 68.920,
            "volume": 163900.000,
            "amount": 11295988.000,
            "volumeLast": null,
            "amountLast": null
        },
        {
            "time": "2025-08-29 09:31:00",
            "price": 69.300,
            "change": 0.380,
            "changeRate": 0.55,
            "avgPrice": 68.974,
            "volume": 580905.000,
            "amount": 40075976.000,
            "volumeLast": null,
            "amountLast": null
        },
        {
            "time": "2025-08-29 09:32:00",
            "price": 69.760,
            "change": 0.840,
            "changeRate": 1.22,
            "avgPrice": 69.245,
            "volume": 690100.000,
            "amount": 47987988.000,
            "volumeLast": null,
            "amountLast": null
        },
        // 省略部分数据
        {
            "time": "2025-08-29 09:40:00",
            "price": 70.340,
            "change": 1.420,
            "changeRate": 2.06,
            "avgPrice": 69.853,
            "volume": 905997.000,
            "amount": 63612896.000,
            "volumeLast": null,
            "amountLast": null
        },
        {
            "time": "2025-08-29 09:41:00",
            "price": 70.490,
            "change": 1.570,
            "changeRate": 2.28,
            "avgPrice": 69.903,
            "volume": 688200.000,
            "amount": 48441952.000,
            "volumeLast": 7464551.000,
            "amountLast": 521791744.000
        },
        {
            "time": "2025-08-29 09:42:00",
            "price": 70.460,
            "change": 1.540,
            "changeRate": 2.23,
            "avgPrice": 69.937,
            "volume": 474500.000,
            "amount": 33445376.000,
            "volumeLast": 7939051.000,
            "amountLast": 555237120.000
        }
    ],
    "msg": "操作成功"
}
```

# 美股获取分时图数据。


请求参数说明：
- trendType：1：一日分时、5：五日分时
- symbol：股票代码
- searchMode：查询模式，0（全部）
- timeMode：预留字段
- sessionId: 交易时段, -1 (盘前 04:00-09:30) ; 1 (盘中 09:30-16:00) ;-2 (盘后 16:00-20:00) ; 2 (所有时段 04:00-20:00)

请求:
``` python
import requests
import json

url = "https://mdci.szfiu.com/h5/stock/us/nasdq/v1/chart/trend"

payload = json.dumps({
   "searchMode": 0,
   "sessionId": 1,
   "symbol": "AAPL",
   "timeMode": 0,
   "trendType": 1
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


响应结果：(使用美东时间)
``` json
{
    "code": 200,
    "success": true,
    "data": [
        {
            "time": "2025-08-28 09:31:00",
            "price": 229.51500,
            "change": -0.97500,
            "changeRate": -0.42301,
            "avgPrice": 230.364,
            "volume": 785347.000,
            "amount": 180915558.997,
            "volumeLast": null,
            "amountLast": null
        },
        {
            "time": "2025-08-28 09:32:00",
            "price": 230.16000,
            "change": -0.33000,
            "changeRate": -0.14317,
            "avgPrice": 230.320,
            "volume": 168883.000,
            "amount": 38862987.396,
            "volumeLast": null,
            "amountLast": null
        },
        {
            "time": "2025-08-28 09:33:00",
            "price": 230.44500,
            "change": -0.04500,
            "changeRate": -0.01952,
            "avgPrice": 230.316,
            "volume": 100554.000,
            "amount": 23155345.532,
            "volumeLast": null,
            "amountLast": null
        },
        // ...省略数据
        {
            "time": "2025-08-28 15:58:00",
            "price": 232.79000,
            "change": 2.30000,
            "changeRate": 0.99787,
            "avgPrice": 231.896,
            "volume": 192968.000,
            "amount": 44936281.479,
            "volumeLast": null,
            "amountLast": null
        },
        {
            "time": "2025-08-28 15:59:00",
            "price": 232.72000,
            "change": 2.23000,
            "changeRate": 0.96750,
            "avgPrice": 231.913,
            "volume": 339638.000,
            "amount": 79054808.172,
            "volumeLast": 17771804.000,
            "amountLast": 4121509399.738
        },
        {
            "time": "2025-08-28 16:00:00",
            "price": 232.56000,
            "change": 2.07000,
            "changeRate": 0.89809,
            "avgPrice": 232.086,
            "volume": 6410254.000,
            "amount": 1490806738.892,
            "volumeLast": 24182058.000,
            "amountLast": 5612316138.630
        }
    ],
    "msg": "操作成功"
}
```


# 日股获取分时图数据。

请求参数说明：
- trendType：1：一日分时、5：五日分时
- symbol：股票代码
- searchMode：查询模式，0（全部）
- timeMode：预留字段

请求:
``` python
import requests
import json

url = "https://mdci.szfiu.com/h5/stock/jp/v1/chart/trend"

payload = json.dumps({
   "searchMode": 0,
   "symbol": "7203.jp",
   "timeMode": 0,
   "trendType": 1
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

响应结果： (使用东京时间)
``` json
{
    "code": 200,
    "success": true,
    "data": [
        {
            "time": "2025-08-29 09:00:00",
            "price": 2919.000000,
            "change": 0,
            "changeRate": 0.000000,
            "avgPrice": 2919.0,
            "volume": 0,
            "amount": 0.000000,
            "volumeLast": 1183600,
            "amountLast": 3436595950.00
        },
        {
            "time": "2025-08-29 09:01:00",
            "price": 2900.000000,
            "change": -19.000000,
            "changeRate": -0.65,
            "avgPrice": 2903.5,
            "volume": 1183600,
            "amount": 3436595950.00,
            "volumeLast": 1183600,
            "amountLast": 3436595950.00
        },
        {
            "time": "2025-08-29 09:02:00",
            "price": 2897.500000,
            "change": -21.500000,
            "changeRate": -0.74,
            "avgPrice": 2902.7,
            "volume": 198600,
            "amount": 575526400.00,
            "volumeLast": 1382200,
            "amountLast": 4012122350.00
        },
        // ...省略数据
        {
            "time": "2025-08-29 10:36:00",
            "price": 2880.500000,
            "change": -38.500000,
            "changeRate": -1.32,
            "avgPrice": 2889.5,
            "volume": 22900,
            "amount": 65951800.00,
            "volumeLast": 7051400,
            "amountLast": 20375254150.00
        },
        {
            "time": "2025-08-29 10:37:00",
            "price": 2880.000000,
            "change": -39.000000,
            "changeRate": -1.34,
            "avgPrice": 2889.5,
            "volume": 38400,
            "amount": 110599900.00,
            "volumeLast": 7089800,
            "amountLast": 20485854050.00
        },
        {
            "time": "2025-08-29 10:38:00",
            "price": 2880.000000,
            "change": -39.000000,
            "changeRate": -1.34,
            "avgPrice": 2889.5,
            "volume": 0,
            "amount": 0.000000,
            "volumeLast": 7089800,
            "amountLast": 20485854050.00
        }
    ],
    "msg": "操作成功"
}
```

# OTC股票 获取分时图数据。

请求参数说明：
- trendType：1：一日分时、5：五日分时
- symbol：OTC股票代码
- sessionId: 交易时段, -1 (盘前 04:00-09:30) ; 1 (盘中 09:30-16:00) ;-2 (盘后 16:00-20:00) ; 2 (所有时段 04:00-20:00)

``` python
import requests
import json

url = "https://mdcc.szfiu.com/api/stock/us/otc/v1/trend"

payload = json.dumps({
   "sessionId": 1,
   "symbol": "DIDIY",
   "trendtype": "1"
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

响应结果： (使用美东时间)
``` json
{
	"code": 200,
	"data": [
		{
			"amount": 1542545.003200,
			"amountTotal": 4514693.9082,
			"avgPrice": 5.944595,
			"change": 0.320000,
			"changeRate": 0.0570,
			"prevClose": 5.610000,
			"price": 5.930000,
			"time": "2025-08-28 09:31:00",
			"volume": 259487,
			"volumeTotal": 761552
		},
		{
			"amount": 2838606.360000,
			"amountTotal": 7353300.2682,
			"avgPrice": 5.941793,
			"change": 0.340000,
			"changeRate": 0.0606,
			"prevClose": 5.610000,
			"price": 5.950000,
			"time": "2025-08-28 09:32:00",
			"volume": 477858,
			"volumeTotal": 1239410
		},
		{
			"amount": 1860397.430000,
			"amountTotal": 9213697.6982,
			"avgPrice": 5.941910,
			"change": 0.280000,
			"changeRate": 0.0499,
			"prevClose": 5.610000,
			"price": 5.890000,
			"time": "2025-08-28 09:33:00",
			"volume": 313083,
			"volumeTotal": 1552493
		},
        // ...省略数据
		{
			"amount": 354152.230000,
			"amountTotal": 124360378.4854,
			"avgPrice": 5.839733,
			"change": 0.215000,
			"changeRate": 0.0383,
			"prevClose": 5.610000,
			"price": 5.825000,
			"time": "2025-08-28 15:58:00",
			"volume": 60614,
			"volumeTotal": 21288671
		},
		{
			"amount": 262354.520000,
			"amountTotal": 124622733.0054,
			"avgPrice": 5.839693,
			"change": 0.210000,
			"changeRate": 0.0374,
			"prevClose": 5.610000,
			"price": 5.820000,
			"time": "2025-08-28 15:59:00",
			"volume": 45070,
			"volumeTotal": 21333741
		},
		{
			"amount": 338254.390000,
			"amountTotal": 124960987.3954,
			"avgPrice": 5.839626,
			"change": 0.210000,
			"changeRate": 0.0374,
			"prevClose": 5.610000,
			"price": 5.820000,
			"time": "2025-08-28 16:00:00",
			"volume": 58161,
			"volumeTotal": 21391902
		}
	],
	"msg": "操作成功",
	"success": true
}
```
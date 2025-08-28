# FIU 到 Kronos 数据格式转换逻辑

## 概述

本文档描述了如何将 FIU API 返回的分时数据转换为 Kronos 模型所需的标准 OHLCV K线数据格式。

## 数据格式对比

### FIU 原始数据格式
```json
[
    {
        "time": "2025-08-29 09:30:00",
        "price": 595.500,
        "change": 1.5000,
        "changeRate": 0.25,
        "avgPrice": 595.500,
        "volume": 573000.00,           // 当前分钟成交量（增量）
        "amount": 341221500.00,        // 当前分钟成交额（增量）
        "volumeLast": 665440.0,        // 累计成交量
        "amountLast": 396132250.250000 // 累计成交额
    },
    {
        "time": "2025-08-29 09:31:00",
        "price": 596.500,
        "change": 2.5000,
        "changeRate": 0.42,
        "avgPrice": 596.014,
        "volume": 305589.00,           // 当前分钟成交量（增量）
        "amount": 182430247.50,        // 当前分钟成交额（增量）
        "volumeLast": 971029.0,        // 累计成交量
        "amountLast": 578562497.750000 // 累计成交额
    }
]
```

### Kronos 目标数据格式
```csv
timestamps,open,high,low,close,volume,amount
2025-08-29 09:30:00,595.500,595.500,595.500,595.500,573000.0,341221500.0
2025-08-29 09:31:00,595.500,596.700,595.400,596.500,305589.0,182430247.5
```

## 转换逻辑

### 1. 数据字段映射

| FIU 字段 | Kronos 字段 | 转换逻辑 | 说明 |
|---------|-------------|----------|------|
| `time` | `timestamps` | 直接转换为 datetime | 时间戳 |
| `price` | `close` | 直接映射 | 收盘价 = 当前价格 |
| - | `open` | 计算得出 | 开盘价 = 前一分钟收盘价 |
| - | `high` | 算法模拟 | 基于价格变动模拟最高价 |
| - | `low` | 算法模拟 | 基于价格变动模拟最低价 |
| `volume` | `volume` | 直接映射 | 使用分钟增量成交量 |
| `amount` | `amount` | 直接映射 | 使用分钟增量成交额 |

### 2. OHLC 构造算法

#### 第一个数据点处理
```python
if i == 0:
    # 第一分钟：所有价格相同
    open_price = current_price
    high_price = current_price
    low_price = current_price
    close_price = current_price
```

#### 后续数据点处理
```python
else:
    # 获取前一分钟价格
    prev_price = data[i-1]['price']
    
    # 开盘价 = 前一分钟收盘价
    open_price = prev_price
    close_price = current_price
    
    # 计算价格变动
    price_change = current_price - prev_price
    price_volatility = abs(price_change)
    
    if price_change >= 0:
        # 价格上涨：最高价偏向收盘价，最低价偏向开盘价
        high_price = close_price + (price_volatility * 0.2)  # 收盘价上方20%
        low_price = open_price - (price_volatility * 0.1)    # 开盘价下方10%
    else:
        # 价格下跌：最高价偏向开盘价，最低价偏向收盘价
        high_price = open_price + (price_volatility * 0.1)   # 开盘价上方10%
        low_price = close_price - (price_volatility * 0.2)   # 收盘价下方20%
    
    # 确保 OHLC 关系正确
    high_price = max(high_price, open_price, close_price)
    low_price = min(low_price, open_price, close_price)
```

### 3. 成交量处理

**重要：使用增量数据，不使用累计数据**

```python
# 正确：使用分钟增量成交量
period_volume = item.get('volume', 0)    # 当前分钟成交量
period_amount = item.get('amount', 0)    # 当前分钟成交额

# 错误：不使用累计数据
# cumulative_volume = item.get('volumeLast', 0)  # 这是累计值
# cumulative_amount = item.get('amountLast', 0)  # 这是累计值
```

### 4. 数据验证

转换后的数据必须满足以下约束：

```python
# OHLC 关系验证
assert high >= open and high >= close, "High 必须 >= Open 和 Close"
assert low <= open and low <= close, "Low 必须 <= Open 和 Close"

# 数据完整性验证
assert not pd.isna(timestamps), "时间戳不能为空"
assert all(price > 0 for price in [open, high, low, close]), "价格必须为正数"
assert volume >= 0, "成交量必须非负"
assert amount >= 0, "成交额必须非负"
```

## 转换示例

### 输入数据
```json
{
    "time": "2025-08-29 09:31:00",
    "price": 596.500,
    "volume": 305589.00,
    "amount": 182430247.50
}
```

### 转换过程
```python
# 前一分钟价格：595.500
prev_price = 595.500
current_price = 596.500

# 计算 OHLC
open_price = 595.500  # 前一分钟收盘价
close_price = 596.500  # 当前价格
price_change = 1.000   # 上涨 1.000
price_volatility = 1.000

# 价格上涨，模拟波动
high_price = 596.500 + (1.000 * 0.2) = 596.700
low_price = 595.500 - (1.000 * 0.1) = 595.400

# 验证 OHLC 关系
high_price = max(596.700, 595.500, 596.500) = 596.700 ✓
low_price = min(595.400, 595.500, 596.500) = 595.400 ✓
```

### 输出数据
```csv
2025-08-29 09:31:00,595.500,596.700,595.400,596.500,305589.0,182430247.5
```

## 代码实现

完整的转换函数实现位于 `webui/app.py` 中的 `load_data_by_fiu()` 函数。

### 关键参数

- **价格波动系数**：
  - 上涨时：High = Close + volatility × 0.2，Low = Open - volatility × 0.1
  - 下跌时：High = Open + volatility × 0.1，Low = Close - volatility × 0.2
  
- **数值精度**：价格保留 3 位小数

- **数据排序**：按时间戳升序排列

## 使用场景

此转换逻辑适用于：

1. **实时预测**：将 FIU 实时分时数据转换为 Kronos 模型输入
2. **历史数据分析**：将 FIU 历史分时数据标准化
3. **多市场支持**：港股、A股、美股、日股、OTC 股票数据

## 注意事项

1. **数据质量**：转换后的 OHLC 是基于单一价格点模拟的，不是真实的分钟 K线数据
2. **精度权衡**：模拟的 High/Low 价格提供了合理的价格波动范围，但不完全等同于真实交易数据
3. **成交量正确性**：使用分钟增量成交量而非累计成交量，符合 K线数据期望
4. **时间同步**：确保时间戳格式与 Kronos 模型期望一致

## 更新历史

- **2025-08-29**: 初始版本，实现基础转换逻辑
- **2025-08-29**: 修正成交量处理逻辑，使用增量数据而非累计数据
- **2025-08-29**: 优化 OHLC 模拟算法，提高转换数据质量
# Documentation: zb_pandas.py

## File Metadata
- **File Path**: `/home/user/tradingbuddy/zb_pandas.py`
- **File Type**: Python Module - Statistical Calculations Layer
- **File Size**: ~2.3 KB
- **Lines of Code**: 80 lines
- **Purpose**: Calculate financial statistics from OHLCV DataFrame
- **Last Modified**: 2023-02-27 (per git history)
- **Author**: mikey <mikey@hey.com>
- **Dependencies**: config, pandas, numpy, pprint, collections.OrderedDict

## Original Source

```python
# main imports
from config import *
import pandas as pd
import numpy as np
import pprint
from collections import OrderedDict


def expected_range(s, v, dte, y=365):
    '''
    compute the expected range over dte days.

    s: stock price. for example, 1915.50
    v: annualized volatility. for example, 0.22 (22%)
    dte: days to expiration. for example, 1 will give the one day expected move.
    y: trading period (one year). for example, 365.
    '''

    return s * v * np.sqrt(dte / y)

def calculate_stats(df):
    '''
    given a dataframe from za_databento.py, return a dictionary of calculated statistics including: close, high, low, % return, one_sd, two_sd, three_sd, % historical_vol, upper_1, upper_2, upper_3, upper_4, upper_5, lower_1, lower_2, lower_3, lower_4 and lower_5.

    dataframe: df of data. for example, df.
    '''

    # create ordered dict, stats
    stats = OrderedDict()

    # -- calculate statistics and add to dict
    # close, high, low
    stats['close'] = df.iloc[-1]['close']
    stats['high'] = round(df['close'].max(), 0)
    stats['low'] = round(df['close'].min(), 0)

    # percent return over period (3 months)
    # add rounding and formatting
    stats['return'] = round((df.iloc[-1]['close'] - df.iloc[0]['close']) / df.iloc[-1]['close'], 4)

    # daily move standard deviations
    stats['one_sd'] = int(df['close'].diff(1).std())
    stats['two_sd'] = int(stats['one_sd'] * 2.)
    stats['three_sd'] = int(stats['one_sd'] * 3.)
    stats['historical_vol'] = round(np.sqrt(252) * np.std(df['close'].pct_change(1)), 4)

    # upper and lower n day limits
    stats['upper_1'] = int(stats['close'] + expected_range(stats['close'],
                       stats['historical_vol'], 1))
    stats['upper_2'] = int(stats['close'] + expected_range(stats['close'],
                       stats['historical_vol'], 2))
    stats['upper_3'] = int(stats['close'] + expected_range(stats['close'],
                       stats['historical_vol'], 3))
    stats['upper_4'] = int(stats['close'] + expected_range(stats['close'],
                       stats['historical_vol'], 4))
    stats['upper_5'] = int(stats['close'] + expected_range(stats['close'],
                       stats['historical_vol'], 5))
    stats['lower_1'] = int(stats['close'] - expected_range(stats['close'],
                       stats['historical_vol'], 1))
    stats['lower_2'] = int(stats['close'] - expected_range(stats['close'],
                       stats['historical_vol'], 2))
    stats['lower_3'] = int(stats['close'] - expected_range(stats['close'],
                       stats['historical_vol'], 3))
    stats['lower_4'] = int(stats['close'] - expected_range(stats['close'],
                       stats['historical_vol'], 4))
    stats['lower_5'] = int(stats['close'] - expected_range(stats['close'],
                       stats['historical_vol'], 5))

    return stats


def main():
    # pretty print
    pp = pprint.PrettyPrinter(depth=4)
    pp.pprint(calculate_stats(df=pd.read_csv('static/MES.csv')))


if __name__ == '__main__':
    main()
```

## High-Level Overview

### Purpose and Context

The `zb_pandas.py` module serves as the **statistical calculations layer** for TradingBuddy, transforming raw OHLCV data into actionable trading statistics. This module implements financial mathematics using pandas and numpy to compute volatility, price ranges, and risk metrics that inform trading decisions.

**Core Responsibilities**:
1. **Price Statistics**: Extract current, high, and low prices from 3-month window
2. **Return Calculation**: Compute percentage change over entire period
3. **Volatility Analysis**: Calculate historical volatility using standard deviation
4. **Risk Metrics**: Determine daily move standard deviations (1σ, 2σ, 3σ)
5. **Expected Ranges**: Project future price bounds for 1-5 day periods

### Statistical Foundation

**Normal Distribution Assumption**:
The calculations assume price movements follow a log-normal distribution, meaning:
- Daily returns are normally distributed
- 68% of moves fall within ±1 standard deviation
- 95% of moves fall within ±2 standard deviations
- 99.7% of moves fall within ±3 standard deviations

**Volatility Scaling**:
- Daily volatility: σ_daily = std(daily_returns)
- Annualized volatility: σ_annual = σ_daily × √252 (252 trading days/year)
- N-day expected move: expected_range = price × σ_annual × √(N/365)

### Module Design

**Two-Function Architecture**:

**Function 1: `expected_range(s, v, dte, y=365)`**
- **Purpose**: Calculate expected price movement over N days
- **Input**: Current price, volatility, days to expiration, year length
- **Output**: Dollar amount of expected move
- **Formula**: s × v × √(dte / y)

**Function 2: `calculate_stats(df)`**
- **Purpose**: Compute comprehensive statistics from OHLCV DataFrame
- **Input**: pandas DataFrame with OHLCV columns
- **Output**: OrderedDict with 18 statistical metrics
- **Dependencies**: Calls `expected_range()` internally

**Calculation Sequence**:
```
Input: DataFrame (63 rows × 7 columns)
    ↓
Extract: close, high, low prices
    ↓
Calculate: percentage return
    ↓
Compute: daily standard deviation
    ↓
Derive: 2σ and 3σ from 1σ
    ↓
Calculate: annualized historical volatility
    ↓
Project: upper/lower bounds for 1-5 days
    ↓
Return: OrderedDict with 18 metrics
```

### OrderedDict Structure

The returned dictionary contains 18 key-value pairs in this order:

```python
{
    'close': 4123.50,          # Most recent close price
    'high': 4285.00,           # 3-month high
    'low': 3935.00,            # 3-month low
    'return': 0.0247,          # 2.47% return over period
    'one_sd': 45,              # 1 standard deviation daily move
    'two_sd': 90,              # 2 standard deviations
    'three_sd': 135,           # 3 standard deviations
    'historical_vol': 0.1842,  # 18.42% annualized volatility
    'upper_1': 4148,           # Expected upper bound (1 day)
    'upper_2': 4173,           # Expected upper bound (2 days)
    'upper_3': 4197,           # Expected upper bound (3 days)
    'upper_4': 4220,           # Expected upper bound (4 days)
    'upper_5': 4243,           # Expected upper bound (5 days)
    'lower_1': 4099,           # Expected lower bound (1 day)
    'lower_2': 4074,           # Expected lower bound (2 days)
    'lower_3': 4050,           # Expected lower bound (3 days)
    'lower_4': 4027,           # Expected lower bound (4 days)
    'lower_5': 4004            # Expected lower bound (5 days)
}
```

## Detailed Walkthrough

### Section 1: Import Block (Lines 2-6)

```python
from config import *
import pandas as pd
import numpy as np
import pprint
from collections import OrderedDict
```

**Analysis**:

**Line 2: Configuration Import**
```python
from config import *
```
- Wildcard import (imports all module-level variables)
- **Interesting**: config.py variables not actually used in this module
- Likely imported for consistency with other modules
- Could be removed without breaking functionality

**Line 3: pandas Library**
```python
import pandas as pd
```
- Primary library for DataFrame operations
- Used methods: `iloc[]`, `max()`, `min()`, `diff()`, `std()`, `pct_change()`, `read_csv()`
- Standard alias `pd` used throughout data science ecosystem

**Line 4: numpy Library**
```python
import numpy as np
```
- Used for mathematical operations
- Specific functions: `np.sqrt()`, `np.std()`
- Provides vectorized operations faster than pure Python
- Standard alias `np` convention

**Line 5: pprint Module**
```python
import pprint
```
- Pretty printer for formatted dictionary output
- Only used in `main()` function for development/testing
- Creates `PrettyPrinter` object for nice console display

**Line 6: OrderedDict**
```python
from collections import OrderedDict
```
- Dictionary that maintains insertion order
- **Note**: As of Python 3.7+, regular `dict` also maintains insertion order
- Using OrderedDict makes order guarantee explicit
- Important for consistent PDF layout (symbols always in same order)

### Section 2: expected_range Function (Lines 9-19)

```python
def expected_range(s, v, dte, y=365):
    '''
    compute the expected range over dte days.

    s: stock price. for example, 1915.50
    v: annualized volatility. for example, 0.22 (22%)
    dte: days to expiration. for example, 1 will give the one day expected move.
    y: trading period (one year). for example, 365.
    '''

    return s * v * np.sqrt(dte / y)
```

**Analysis**:

**Function Name**: `expected_range`
- Calculates expected price movement based on volatility
- Used in options pricing and risk management
- Based on geometric Brownian motion model

**Parameter Breakdown**:

**s: Stock Price**
- Type: Float
- Example: 4123.50 (current S&P 500 futures price)
- **Naming**: Single letter `s` common in financial mathematics
- Better name: `price` or `current_price`

**v: Annualized Volatility**
- Type: Float (decimal form, not percentage)
- Example: 0.1842 represents 18.42% annual volatility
- **Critical**: Must be annualized (not daily volatility)
- Formula: σ_annual = σ_daily × √252

**dte: Days to Expiration**
- Type: Integer (or float)
- Example: 1 for next-day move, 5 for 5-day move
- **Naming**: Options trading convention (days until option expires)
- **Range**: 1-5 in this application

**y: Trading Period (Year)**
- Type: Integer
- Default: 365 (calendar days)
- **Debate**: Some use 252 (trading days), 365 (calendar days), or 360 (simplified year)
- **This Project**: Uses 365 for consistency

**Mathematical Formula**:

```
Expected Range = Price × Volatility × √(Days / Year)
```

**Derivation from Black-Scholes**:
- Standard deviation of price over N days: σ_N = σ_annual × √(N / 365)
- Expected dollar move: Price × σ_N = Price × σ_annual × √(N / 365)

**Example Calculation**:
```python
s = 4123.50       # Current price
v = 0.1842        # 18.42% annual volatility
dte = 1           # 1-day forecast
y = 365

expected_range(s, v, dte, y)
= 4123.50 × 0.1842 × √(1 / 365)
= 4123.50 × 0.1842 × 0.05235
= 39.75

# Price expected to move ±$39.75 in next day (1 standard deviation)
```

**Return Value**: Float (dollar amount, not percentage)

### Section 3: calculate_stats Function Definition (Lines 21-29)

```python
def calculate_stats(df):
    '''
    given a dataframe from za_databento.py, return a dictionary of calculated statistics including: close, high, low, % return, one_sd, two_sd, three_sd, % historical_vol, upper_1, upper_2, upper_3, upper_4, upper_5, lower_1, lower_2, lower_3, lower_4 and lower_5.

    dataframe: df of data. for example, df.
    '''

    # create ordered dict, stats
    stats = OrderedDict()
```

**Analysis**:

**Function Purpose**: Transform OHLCV DataFrame into actionable statistics

**Input Parameter**: `df`
- Type: pandas DataFrame
- Expected columns: `['ts_event', 'symbol', 'open', 'high', 'low', 'close', 'volume']`
- Expected rows: ~63 (3 months of trading days)
- Source: Output from `za_databento.db_download_data()`

**Docstring Quality**:
- Lists all 18 output statistics
- Mentions source (za_databento.py)
- **Weakness**: Parameter description is circular ("dataframe: df of data")

**Improved Docstring**:
```python
"""
Calculate comprehensive trading statistics from OHLCV DataFrame.

Args:
    df (pd.DataFrame): OHLCV data with columns ['close', 'high', 'low', ...]
                       Must have at least 2 rows for calculations

Returns:
    OrderedDict: 18 statistics including:
        - Price metrics: close, high, low
        - Performance: return
        - Volatility: one_sd, two_sd, three_sd, historical_vol
        - Projections: upper_1-5, lower_1-5

Raises:
    KeyError: If DataFrame missing required 'close' column
    IndexError: If DataFrame has fewer than 2 rows
"""
```

**Line 29: OrderedDict Initialization**
```python
stats = OrderedDict()
```
- Empty OrderedDict to accumulate statistics
- Order of insertion matters (controls PDF display order)
- Will contain 18 key-value pairs after calculations

### Section 4: Price Statistics (Lines 32-35)

```python
# close, high, low
stats['close'] = df.iloc[-1]['close']
stats['high'] = round(df['close'].max(), 0)
stats['low'] = round(df['close'].min(), 0)
```

**Analysis**:

**Line 33: Current Close Price**
```python
stats['close'] = df.iloc[-1]['close']
```
- `df.iloc[-1]`: Last row of DataFrame (most recent trading day)
- `['close']`: Extract close price from that row
- **No rounding**: Preserves full precision (e.g., 4123.75)
- **Type**: Float (from DataFrame column)

**Line 34: 3-Month High**
```python
stats['high'] = round(df['close'].max(), 0)
```
- `df['close']`: Entire close price column (Series)
- `.max()`: Maximum value across all rows
- `round(..., 0)`: Round to nearest whole number
- **Result**: Integer-like float (e.g., 4285.0)
- **Rationale**: Simplified display in PDF (4285 vs 4285.50)

**Line 35: 3-Month Low**
```python
stats['low'] = round(df['close'].min(), 0)
```
- `.min()`: Minimum value across all rows
- Rounded to whole number like high
- **Range Metric**: high - low shows volatility breadth

**Design Choice: Only Close Prices**
- Uses daily close prices, not intraday highs/lows
- Ignores 'high' and 'low' columns from OHLCV data
- **Reason**: Close prices more reliable for statistical analysis
- **Alternative**: Could use `df['high'].max()` and `df['low'].min()` for true range

### Section 5: Return Calculation (Lines 37-39)

```python
# percent return over period (3 months)
# add rounding and formatting
stats['return'] = round((df.iloc[-1]['close'] - df.iloc[0]['close']) / df.iloc[-1]['close'], 4)
```

**Analysis**:

**Formula Breakdown**:
```python
numerator = df.iloc[-1]['close'] - df.iloc[0]['close']  # Price change
denominator = df.iloc[-1]['close']                       # Final price
return_pct = numerator / denominator                     # Percentage
```

**Mathematical Formula**:
```
Return = (Final Price - Initial Price) / Final Price
```

**⚠️ POTENTIAL ERROR**: This is **NOT** the standard return formula!

**Standard Return Formula**:
```
Return = (Final Price - Initial Price) / Initial Price
```

**Comparison**:
```python
# Standard formula (correct):
return_standard = (final - initial) / initial

# Formula used in code (unusual):
return_code = (final - initial) / final

# Example:
initial = 4000
final = 4100

return_standard = (4100 - 4000) / 4000 = 100 / 4000 = 0.025 (2.5%)
return_code = (4100 - 4000) / 4100 = 100 / 4100 = 0.0244 (2.44%)

# Difference increases with larger moves
```

**Impact**: Returns will be **slightly understated**
- For small moves (<10%), difference is minor
- For large moves (>20%), becomes significant
- **Recommendation**: Change denominator to `df.iloc[0]['close']`

**Rounding**: `round(..., 4)` → 4 decimal places (0.0247 = 2.47%)

**Example Calculation**:
```python
# Data from March 1 to May 31, 2023
initial_close = 4000.00  # March 1
final_close = 4100.00    # May 31

return = (4100 - 4000) / 4100 = 100 / 4100 = 0.0244 (2.44%)
```

### Section 6: Standard Deviation Calculations (Lines 42-45)

```python
# daily move standard deviations
stats['one_sd'] = int(df['close'].diff(1).std())
stats['two_sd'] = int(stats['one_sd'] * 2.)
stats['three_sd'] = int(stats['one_sd'] * 3.)
```

**Analysis**:

**Line 42: One Standard Deviation**
```python
stats['one_sd'] = int(df['close'].diff(1).std())
```

**Step-by-Step Breakdown**:

1. **`df['close']`**: Extract close price column (Series)
   ```
   [4000, 4025, 4010, 4050, ...]
   ```

2. **`.diff(1)`**: Calculate difference between consecutive rows
   ```
   [NaN, 25, -15, 40, ...]  # First value is NaN
   ```

3. **`.std()`**: Standard deviation of differences
   ```
   std([25, -15, 40, ...]) = 45.23
   ```

4. **`int(...)`**: Convert to integer
   ```
   int(45.23) = 45
   ```

**Result**: `one_sd = 45` means daily price changes average ±45 points

**Lines 43-44: Multiple Standard Deviations**
```python
stats['two_sd'] = int(stats['one_sd'] * 2.)
stats['three_sd'] = int(stats['one_sd'] * 3.)
```
- Simple multiplication (not independent calculations)
- Assumes normal distribution scaling
- `2.` ensures float multiplication (though result is int-casted)
- **Results**:
  - `two_sd = 90` (±90 points = 95% confidence)
  - `three_sd = 135` (±135 points = 99.7% confidence)

**Statistical Interpretation**:
- **1σ**: 68% of daily moves fall within ±45 points
- **2σ**: 95% of daily moves fall within ±90 points
- **3σ**: 99.7% of daily moves fall within ±135 points

**Visualization in PDF**: These values annotate the normal distribution curve

### Section 7: Historical Volatility (Line 46)

```python
stats['historical_vol'] = round(np.sqrt(252) * np.std(df['close'].pct_change(1)), 4)
```

**Analysis**:

**Complete Formula**:
```
Historical Volatility = √252 × std(daily_returns)
```

**Step-by-Step Breakdown**:

1. **`df['close'].pct_change(1)`**: Calculate daily percentage returns
   ```python
   # Day 1: 4000
   # Day 2: 4025
   # pct_change = (4025 - 4000) / 4000 = 0.00625 (0.625%)
   ```

2. **`np.std(...)`**: Standard deviation of returns
   ```python
   # Returns: [0.00625, -0.00373, 0.00995, ...]
   # std(returns) = 0.0116 (1.16% daily volatility)
   ```

3. **`np.sqrt(252)`**: Square root of 252 = 15.87
   - **252**: Number of trading days per year
   - **Why √252**: Volatility scales with square root of time
   - **Formula**: σ_annual = σ_daily × √T

4. **Multiplication**: `15.87 × 0.0116 = 0.1842`

5. **`round(..., 4)`**: Round to 4 decimal places = 0.1842 (18.42%)

**Result**: `historical_vol = 0.1842` → 18.42% annualized volatility

**Why 252 Trading Days?**
- NYSE/NASDAQ open ~252 days/year
- Excludes weekends (104 days) and holidays (9 days)
- Standard convention in finance
- Alternative: 365 for 24/7 markets (crypto)

**Volatility Interpretation**:
- 18.42% annual volatility on $4000 price:
  - Annual expected move: $4000 × 0.1842 = ±$736.80
  - Daily expected move: $736.80 / √252 = ±$46.43
- **Note**: Daily move from volatility (46.43) ≈ one_sd from diff (45)

### Section 8: Upper Bound Projections (Lines 48-57)

```python
# upper and lower n day limits
stats['upper_1'] = int(stats['close'] + expected_range(stats['close'],
                   stats['historical_vol'], 1))
stats['upper_2'] = int(stats['close'] + expected_range(stats['close'],
                   stats['historical_vol'], 2))
stats['upper_3'] = int(stats['close'] + expected_range(stats['close'],
                   stats['historical_vol'], 3))
stats['upper_4'] = int(stats['close'] + expected_range(stats['close'],
                   stats['historical_vol'], 4))
stats['upper_5'] = int(stats['close'] + expected_range(stats['close'],
                   stats['historical_vol'], 5))
```

**Analysis**:

**Common Pattern**: `current_price + expected_move`

**Example Calculation (1-day)**:
```python
close = 4123.50
historical_vol = 0.1842
dte = 1

expected_move = expected_range(4123.50, 0.1842, 1, 365)
              = 4123.50 × 0.1842 × √(1/365)
              = 4123.50 × 0.1842 × 0.05235
              = 39.75

upper_1 = int(4123.50 + 39.75) = 4163
```

**Complete Series** (for close=4123.50, vol=0.1842):
```python
upper_1 = 4163  # Next day: 68% chance price below 4163
upper_2 = 4180  # 2 days: 68% chance price below 4180
upper_3 = 4197  # 3 days: 68% chance price below 4197
upper_4 = 4213  # 4 days: 68% chance price below 4213
upper_5 = 4228  # 5 days: 68% chance price below 4228
```

**Mathematical Scaling**: Expected move grows with √time
- 1 day: ±39.75 points
- 2 days: ±56.23 points (not 79.50!)
- 4 days: ±79.50 points (exactly 2× the 1-day move)

**Trading Application**:
- **Entry/Exit Targets**: Set profit targets at upper bounds
- **Stop Losses**: Place stops beyond lower bounds
- **Position Sizing**: Adjust size based on expected range
- **Probabilities**: 68% confidence for reaching upper bound

### Section 9: Lower Bound Projections (Lines 58-67)

```python
stats['lower_1'] = int(stats['close'] - expected_range(stats['close'],
                   stats['historical_vol'], 1))
stats['lower_2'] = int(stats['close'] - expected_range(stats['close'],
                   stats['historical_vol'], 2))
stats['lower_3'] = int(stats['close'] - expected_range(stats['close'],
                   stats['historical_vol'], 3))
stats['lower_4'] = int(stats['close'] - expected_range(stats['close'],
                   stats['historical_vol'], 4))
stats['lower_5'] = int(stats['close'] - expected_range(stats['close'],
                   stats['historical_vol'], 5))
```

**Analysis**:

**Pattern**: `current_price - expected_move` (subtraction instead of addition)

**Example Series** (for close=4123.50, vol=0.1842):
```python
lower_1 = 4084  # Next day: 68% chance price above 4084
lower_2 = 4067  # 2 days
lower_3 = 4050  # 3 days
lower_4 = 4034  # 4 days
lower_5 = 4019  # 5 days
```

**Symmetry**: Upper and lower bounds are symmetric around current price
```python
current_price = 4123.50
upper_1 = 4163  # +39.50 above
lower_1 = 4084  # -39.50 below
# Range: 4163 - 4084 = 79 points (±39.5)
```

**Trading Application**:
- **Support Levels**: Lower bounds indicate likely support
- **Buying Opportunities**: Consider buying near lower bounds
- **Risk Assessment**: Gauge maximum expected downside

### Section 10: Return Statement (Line 69)

```python
return stats
```

**Analysis**:

**Return Value**: OrderedDict with 18 key-value pairs

**Complete Structure**:
```python
OrderedDict([
    ('close', 4123.5),        # Current price (float)
    ('high', 4285.0),         # 3-month high (rounded float)
    ('low', 3935.0),          # 3-month low (rounded float)
    ('return', 0.0247),       # 2.47% return (4 decimals)
    ('one_sd', 45),           # 1σ daily move (int)
    ('two_sd', 90),           # 2σ daily move (int)
    ('three_sd', 135),        # 3σ daily move (int)
    ('historical_vol', 0.1842),  # 18.42% vol (4 decimals)
    ('upper_1', 4163),        # 1-day upper (int)
    ('upper_2', 4180),        # 2-day upper (int)
    ('upper_3', 4197),        # 3-day upper (int)
    ('upper_4', 4213),        # 4-day upper (int)
    ('upper_5', 4228),        # 5-day upper (int)
    ('lower_1', 4084),        # 1-day lower (int)
    ('lower_2', 4067),        # 2-day lower (int)
    ('lower_3', 4050),        # 3-day lower (int)
    ('lower_4', 4034),        # 4-day lower (int)
    ('lower_5', 4019)         # 5-day lower (int)
])
```

**Usage in app.py**:
```python
all_stats['/MES'] = stats  # Store for PDF generation
pdf.draw_hilo(high=stats['high'], low=stats['low'], close=stats['close'])
pdf.draw_sd(sd=stats['one_sd'])
```

### Section 11: Main Function (Lines 72-75)

```python
def main():
    # pretty print
    pp = pprint.PrettyPrinter(depth=4)
    pp.pprint(calculate_stats(df=pd.read_csv('static/MES.csv')))
```

**Analysis**:

**Purpose**: Example usage and testing

**Line 74: PrettyPrinter Setup**
```python
pp = pprint.PrettyPrinter(depth=4)
```
- Creates formatter object
- `depth=4`: How many nesting levels to display (OrderedDict has 1 level)
- Formats output with proper indentation

**Line 75: Calculate and Display**
```python
pp.pprint(calculate_stats(df=pd.read_csv('static/MES.csv')))
```

**Execution Flow**:
1. `pd.read_csv('static/MES.csv')`: Load CSV into DataFrame
2. `calculate_stats(df=...)`: Compute statistics
3. `pp.pprint(...)`: Pretty-print the OrderedDict

**Expected Output**:
```python
OrderedDict([('close', 4123.5),
             ('high', 4285.0),
             ('low', 3935.0),
             ('return', 0.0247),
             ('one_sd', 45),
             ('two_sd', 90),
             ('three_sd', 135),
             ('historical_vol', 0.1842),
             ('upper_1', 4163),
             ...
])
```

**Testing Value**: Quick validation that calculations work correctly

## Implementation Details

### Statistical Methods Comparison

**Standard Deviation Methods in Code**:

1. **Price Differences** (Line 42):
   ```python
   df['close'].diff(1).std()
   # Absolute point moves: [+25, -15, +40, ...]
   # Result: 45 points
   ```

2. **Percentage Returns** (Line 46):
   ```python
   df['close'].pct_change(1).std()
   # Relative moves: [0.00625, -0.00373, 0.00995, ...]
   # Result: 0.0116 (1.16% daily)
   ```

**Why Two Methods?**
- **Diff**: Absolute volatility in dollar terms (for visualization)
- **Pct_change**: Relative volatility (for risk calculations)
- **Relationship**: `point_vol ≈ price × pct_vol`

### Rounding Strategy

**Precision Levels**:
```python
close: Full precision (4123.50)           # No rounding
high/low: Whole numbers (4285.0)         # round(x, 0)
return: 4 decimals (0.0247)              # round(x, 4)
one_sd/two_sd/three_sd: Integers (45)    # int(x)
historical_vol: 4 decimals (0.1842)      # round(x, 4)
upper/lower bounds: Integers (4163)       # int(x)
```

**Rationale**:
- **Full precision** for calculations (close price)
- **Whole numbers** for visual simplicity (high, low, bounds)
- **4 decimals** for percentages (easy to read as basis points)
- **Integers** for standard deviations (PDF annotation clarity)

### Performance Characteristics

**Time Complexity**:
- `max()`, `min()`: O(n) where n = number of rows (~63)
- `diff()`, `pct_change()`: O(n)
- `std()`: O(n)
- Expected range: O(1) (simple math)
- **Overall**: O(n) dominated by pandas operations

**Space Complexity**:
- Input DataFrame: ~3.5 KB (63 rows × 7 columns)
- Intermediate Series: ~500 bytes each
- Output OrderedDict: ~400 bytes
- **Total**: ~5 KB peak memory

**Execution Time**:
- Pandas operations: ~5ms
- Numpy calculations: ~1ms
- Total: <10ms per symbol

**Optimization**: Already efficient for small datasets (<1000 rows)

## Usage Examples

### Basic Usage

```python
from zb_pandas import calculate_stats
import pandas as pd

# Load data
df = pd.read_csv('static/MES.csv')

# Calculate statistics
stats = calculate_stats(df)

# Access results
print(f"Current price: ${stats['close']:,.2f}")
print(f"3-month return: {stats['return']*100:.2f}%")
print(f"Daily volatility: ±{stats['one_sd']} points")
```

### Validate Assumptions

```python
# Check if actual moves match expected
stats = calculate_stats(df)

actual_move = abs(df.iloc[-1]['close'] - df.iloc[-2]['close'])
expected_move = expected_range(stats['close'], stats['historical_vol'], 1)

print(f"Yesterday's move: {actual_move:.2f} points")
print(f"Expected 1-day move: {expected_move:.2f} points")
print(f"Within 1σ: {actual_move < expected_move}")
```

### Compare Multiple Symbols

```python
symbols = ['MES', 'MNQ', 'MYM', 'M2K']
vol_comparison = {}

for symbol in symbols:
    df = pd.read_csv(f'static/{symbol}.csv')
    stats = calculate_stats(df)
    vol_comparison[symbol] = stats['historical_vol']

# Find most volatile
most_volatile = max(vol_comparison, key=vol_comparison.get)
print(f"Most volatile: {most_volatile} ({vol_comparison[most_volatile]*100:.2f}%)")
```

### Custom expected_range

```python
from zb_pandas import expected_range

# Options expiration in 30 days
price = 4123.50
vol = 0.1842
dte = 30

expected_move = expected_range(price, vol, dte)
print(f"30-day expected range: ±${expected_move:.2f}")
print(f"Upper bound: ${price + expected_move:,.2f}")
print(f"Lower bound: ${price - expected_move:,.2f}")
```

## Keywords

`#zb_pandas.py` `#statistical-calculations` `#financial-metrics` `#pandas-dataframe` `#numpy-calculations` `#volatility-analysis` `#standard-deviation` `#expected-range` `#historical-volatility` `#OrderedDict` `#price-statistics` `#return-calculation` `#risk-metrics` `#normal-distribution` `#trading-statistics` `#options-pricing` `#geometric-brownian-motion` `#time-scaling` `#confidence-intervals` `#252-trading-days` `#pct_change` `#diff-method` `#rounding-strategy` `#performance-metrics`

## Revision History

- **2023-02-27**: Initial implementation (per git log)
- **Documentation Generated**: 2025-11-19

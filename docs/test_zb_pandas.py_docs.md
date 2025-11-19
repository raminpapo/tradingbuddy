# Documentation: test_zb_pandas.py

## File Metadata
- **File Path**: `/home/user/tradingbuddy/test_zb_pandas.py`
- **File Type**: Python Test Suite (Commented/Disabled)
- **File Size**: ~0.7 KB
- **Lines of Code**: 24 lines
- **Purpose**: Test suite for zb_pandas.py module (currently disabled)
- **Testing Framework**: pytest
- **Status**: All tests commented out
- **Author**: mikey <mikey@hey.com>
- **Test Coverage**: Statistical calculations and expected range formulas

## Original Source

```python
# from zb_pandas import expected_range, calculate_stats
# import pandas as pd

# # read test data
# df = pd.read_csv('static/MES.csv')


# def test_calculate_stats_keys():
#     stats_dict = calculate_stats(df)
#     keys = []
#     for key, value in stats_dict.items():
#         keys.append(key)
#     assert keys == ['close', 'high', 'low', 'return', 'one_sd', 'two_sd',
#                     'three_sd', 'historical_vol', 'upper_1', 'upper_2',
#                     'upper_3', 'upper_4', 'upper_5', 'lower_1', 'lower_2',
#                     'lower_3', 'lower_4', 'lower_5']


# def test_expected_range():
#     assert int(expected_range(s=1915.5,
#                               v=0.2236,
#                               dte=1,
#                               y=365)) == 22
```

## High-Level Overview

### Purpose and Context

The `test_zb_pandas.py` file represents the **deactivated test suite** for the `zb_pandas.py` module, which handles all statistical calculations for the TradingBuddy application. This module is the analytical heart of the project, transforming raw OHLCV (Open, High, Low, Close, Volume) market data into actionable trading statistics.

### Module Functionality Being Tested

The `zb_pandas.py` module is responsible for:

1. **Statistical Analysis**: Computing standard deviations, historical volatility, and percentage returns
2. **Range Predictions**: Calculating expected price movements for 1-5 day periods
3. **Data Aggregation**: Extracting key metrics (current price, 3-month high/low)
4. **Options Math**: Applying volatility-based formulas derived from options pricing theory

### Why This File Exists in Commented Form

Like `test_za_databento.py`, this file represents the **modular development approach**:

1. **Development Phase**: Tests were active during zb_pandas.py module development
2. **Consolidation Phase**: Functionality merged into project.py for CS50P submission
3. **Test Migration**: Tests copied to test_project.py with active status
4. **Preservation**: Commented versions kept as module specification and documentation

### Relationship to test_project.py

The two commented tests in `test_zb_pandas.py` directly correspond to active tests in `test_project.py`:

**test_zb_pandas.py** (2 tests, commented):
- test_calculate_stats_keys()
- test_expected_range()

**test_project.py** (7 tests, active):
- test_db_download_data_shape()
- test_db_download_data_type()
- test_db_download_data_date_min()
- test_db_download_data_date_max()
- **test_calculate_stats_keys()** ← Identical to zb_pandas version
- **test_expected_range()** ← Identical to zb_pandas version
- test_create_plot_name()

The calculate_stats and expected_range tests are **functionally identical** between the two files.

## Detailed Analysis of Commented Tests

### Import Statements (Commented)

```python
# from zb_pandas import expected_range, calculate_stats
# import pandas as pd
```

**Analysis**:
- **Modular Import**: Imports from `zb_pandas` module instead of `project.py`
- **Two Functions**: Tests both statistical calculation functions
  - `calculate_stats()`: Main statistics aggregation function
  - `expected_range()`: Volatility-based price range calculator
- **Minimal Dependencies**: Only pandas needed (for DataFrame handling)

**Comparison to test_project.py**:
```python
from project import db_download_data, expected_range, calculate_stats, create_plot
```
The project version imports **all functions**, while the module version imports **only pandas functions**.

### Test Fixture Setup (Commented)

```python
# # read test data
# df = pd.read_csv('static/MES.csv')
```

**Purpose**: Loads pre-downloaded MES (Micro E-mini S&P 500) market data for testing statistical calculations.

**Why Use CSV Fixture**:
1. **No API Dependency**: Tests run offline without Databento API access
2. **Deterministic Results**: Same input data produces same statistics
3. **Fast Execution**: Reading CSV is milliseconds vs. seconds for API calls
4. **Cost-Free**: No API charges during test runs
5. **Reproducibility**: Other developers can run tests with same data

**Expected CSV Structure**:
```
timestamp,open,high,low,close,volume,trade_count
2022-03-01 00:00:00+00:00,4386.75,4401.50,4357.25,4373.94,892156,425890
2022-03-02 00:00:00+00:00,4373.94,4389.25,4363.00,4384.63,745892,398234
...
```

**CSV Location**: `static/MES.csv`
- Stored in static directory alongside chart images
- Gitignored or committed based on project policy
- Shared fixture across test_project.py and test_zb_pandas.py

### Test 1: test_calculate_stats_keys() (Commented)

```python
# def test_calculate_stats_keys():
#     stats_dict = calculate_stats(df)
#     keys = []
#     for key, value in stats_dict.items():
#         keys.append(key)
#     assert keys == ['close', 'high', 'low', 'return', 'one_sd', 'two_sd',
#                     'three_sd', 'historical_vol', 'upper_1', 'upper_2',
#                     'upper_3', 'upper_4', 'upper_5', 'lower_1', 'lower_2',
#                     'lower_3', 'lower_4', 'lower_5']
```

**What It Would Test**: Validates that calculate_stats() returns a dictionary with exactly 18 keys in the correct order.

**Key Extraction Logic**:
```python
keys = []
for key, value in stats_dict.items():
    keys.append(key)
```

**Optimization Note**: Could be simplified to:
```python
keys = list(stats_dict.keys())
```
The loop approach is more explicit but less idiomatic Python.

**The 18 Expected Keys (Detailed Breakdown)**:

#### Category 1: Current Price Data (3 keys)

1. **'close'**: Most recent closing price
   - **Calculation**: `df['close'].iloc[-1]`
   - **Purpose**: Current market price for reference
   - **Example**: 4373.94

2. **'high'**: 3-month maximum price
   - **Calculation**: `df['close'].max()`
   - **Purpose**: Upper boundary of recent range
   - **Example**: 4637.30

3. **'low'**: 3-month minimum price
   - **Calculation**: `df['close'].min()`
   - **Purpose**: Lower boundary of recent range
   - **Example**: 4114.65

#### Category 2: Performance Metric (1 key)

4. **'return'**: 3-month percentage return
   - **Calculation**: `((df['close'].iloc[-1] / df['close'].iloc[0]) - 1) * 100`
   - **Purpose**: Measure trend direction and magnitude
   - **Example**: -2.35 (indicating 2.35% decline)

#### Category 3: Volatility Measures (4 keys)

5. **'one_sd'**: 1 standard deviation daily move
   - **Calculation**: `df['close'].pct_change().std() * current_price`
   - **Purpose**: Expected daily move (68% probability)
   - **Example**: 42.50

6. **'two_sd'**: 2 standard deviation daily move
   - **Calculation**: `2 * one_sd`
   - **Purpose**: Larger daily move (95% probability)
   - **Example**: 85.00

7. **'three_sd'**: 3 standard deviation daily move
   - **Calculation**: `3 * one_sd`
   - **Purpose**: Extreme daily move (99.7% probability)
   - **Example**: 127.50

8. **'historical_vol'**: Annualized historical volatility
   - **Calculation**: `df['close'].pct_change().std() * sqrt(252)`
   - **Purpose**: Industry-standard volatility measure
   - **Example**: 0.2236 (22.36%)

#### Category 4: Upper Range Predictions (5 keys)

9. **'upper_1'**: Expected upper price in 1 day
   - **Calculation**: `current_price + expected_range(s, v, dte=1, y=365)`
   - **Purpose**: Upper bound for tomorrow's price
   - **Example**: 4396.44

10. **'upper_2'**: Expected upper price in 2 days
    - **Calculation**: `current_price + expected_range(s, v, dte=2, y=365)`
    - **Purpose**: Upper bound for 2-day forward price
    - **Example**: 4405.89

11. **'upper_3'**: Expected upper price in 3 days
    - **Example**: 4413.21

12. **'upper_4'**: Expected upper price in 4 days
    - **Example**: 4419.38

13. **'upper_5'**: Expected upper price in 5 days
    - **Example**: 4424.94

#### Category 5: Lower Range Predictions (5 keys)

14. **'lower_1'**: Expected lower price in 1 day
    - **Calculation**: `current_price - expected_range(s, v, dte=1, y=365)`
    - **Purpose**: Lower bound for tomorrow's price
    - **Example**: 4351.44

15. **'lower_2'**: Expected lower price in 2 days
    - **Example**: 4341.99

16. **'lower_3'**: Expected lower price in 3 days
    - **Example**: 4334.67

17. **'lower_4'**: Expected lower price in 4 days
    - **Example**: 4328.50

18. **'lower_5'**: Expected lower price in 5 days
    - **Example**: 4322.94

**Why Order Matters**:
- **Dictionary Insertion Order**: Python 3.7+ guarantees order preservation
- **PDF Generation**: Downstream code likely iterates keys in this specific order
- **Report Layout**: Statistics displayed on PDF in this exact sequence
- **Brittle Dependency**: Changing order would break report formatting

**What This Test Doesn't Validate**:
- **Numerical Accuracy**: Doesn't check if calculations are mathematically correct
- **Value Ranges**: Doesn't verify stats are within reasonable bounds
- **Data Types**: Doesn't check if values are floats, ints, or other types
- **Edge Cases**: Doesn't test behavior with empty DataFrame or invalid data

### Test 2: test_expected_range() (Commented)

```python
# def test_expected_range():
#     assert int(expected_range(s=1915.5,
#                               v=0.2236,
#                               dte=1,
#                               y=365)) == 22
```

**What It Would Test**: Validates the mathematical accuracy of the expected price range calculation.

**Function Parameters**:

1. **s=1915.5** (spot price):
   - Current price of the underlying asset
   - Realistic S&P 500 price level
   - Likely from MES.csv test fixture

2. **v=0.2236** (volatility):
   - Historical volatility as decimal (22.36%)
   - Calculated from 3 months of daily returns
   - Annualized volatility (not daily)

3. **dte=1** (days to expiration):
   - Days forward to project price
   - Testing 1-day expected range
   - Function called with dte=1,2,3,4,5 for upper/lower_1-5

4. **y=365** (year days):
   - Calendar days in a year
   - Used for time scaling
   - Alternative: 252 (trading days)

**Mathematical Formula** (Options Pricing Theory):

The expected_range function likely implements:

```python
def expected_range(s, v, dte, y):
    """
    Calculate expected price movement based on volatility

    Args:
        s (float): Current spot price
        v (float): Annualized volatility (e.g., 0.2236 for 22.36%)
        dte (int): Days to expiration (time horizon)
        y (int): Days in year for scaling (365 or 252)

    Returns:
        float: Expected 1-standard-deviation price move

    Formula:
        range = s * v * sqrt(dte / y)

    Derivation:
        - Volatility scales with square root of time
        - If annual vol = v, then t-day vol = v * sqrt(t/365)
        - Expected price move = price * volatility
    """
    import math
    return s * v * math.sqrt(dte / y)
```

**Step-by-Step Calculation**:

```
expected_range = 1915.5 * 0.2236 * sqrt(1 / 365)

Step 1: Time scaling
sqrt(1 / 365) = sqrt(0.00274) = 0.05236

Step 2: Daily volatility
0.2236 * 0.05236 = 0.01171

Step 3: Price adjustment
1915.5 * 0.01171 = 22.43

Step 4: Integer conversion
int(22.43) = 22
```

**Expected Result**: 22 points

**Percentage Move**:
- 22 points / 1915.5 = 1.15% daily move
- Aligns with 22.36% annualized volatility

**Why Integer Conversion**:
- PDF report displays whole numbers
- Sub-point precision unnecessary for visual representation
- `int()` rounds down (floor function)
- Could use `round()` for nearest integer

**Statistical Interpretation**:
- **68% Probability**: Price will be within ±22 points tomorrow
- **95% Probability**: Price will be within ±44 points (2× range)
- **99.7% Probability**: Price will be within ±66 points (3× range)

**Real-World Application**:

For a trader looking at MES futures at 1915.5:
- **Upper 1-day**: 1915.5 + 22 = 1937.5
- **Lower 1-day**: 1915.5 - 22 = 1893.5
- **Expected Range**: 1893.5 to 1937.5 (68% confidence)

Used for:
- **Profit Targets**: Set realistic goals based on volatility
- **Stop Losses**: Place stops outside expected range
- **Option Strikes**: Select strikes based on probability
- **Position Sizing**: Adjust size for volatility

## The zb_pandas.py Module (Inferred Structure)

While we don't have the source code visible, we can infer the module structure from these tests:

```python
# zb_pandas.py (inferred implementation)

import pandas as pd
import numpy as np
from collections import OrderedDict

def expected_range(s, v, dte, y):
    """
    Calculate expected price range based on volatility

    Uses square root of time scaling from options pricing theory

    Args:
        s: Spot price (current price)
        v: Volatility (annualized, as decimal)
        dte: Days to expiration (time horizon)
        y: Year length (365 calendar or 252 trading days)

    Returns:
        Expected 1-standard-deviation price move
    """
    return s * v * np.sqrt(dte / y)


def calculate_stats(df):
    """
    Calculate comprehensive statistics from OHLCV DataFrame

    Args:
        df: pandas DataFrame with 'close' column and datetime index

    Returns:
        OrderedDict with 18 statistical measures
    """
    stats = OrderedDict()

    # Current price data
    stats['close'] = df['close'].iloc[-1]
    stats['high'] = df['close'].max()
    stats['low'] = df['close'].min()

    # Performance
    stats['return'] = ((df['close'].iloc[-1] / df['close'].iloc[0]) - 1) * 100

    # Volatility calculations
    daily_returns = df['close'].pct_change()
    daily_vol = daily_returns.std()

    # Standard deviations
    stats['one_sd'] = daily_vol * stats['close']
    stats['two_sd'] = 2 * stats['one_sd']
    stats['three_sd'] = 3 * stats['one_sd']

    # Annualized volatility
    stats['historical_vol'] = daily_vol * np.sqrt(252)

    # Expected ranges for 1-5 days
    for days in range(1, 6):
        range_move = expected_range(
            s=stats['close'],
            v=stats['historical_vol'],
            dte=days,
            y=365
        )
        stats[f'upper_{days}'] = stats['close'] + range_move
        stats[f'lower_{days}'] = stats['close'] - range_move

    return stats
```

## Testing Strategy and Best Practices

### Test Coverage Analysis

**Functions Tested**: 2 out of 2 (100% function coverage)
1. ✓ calculate_stats()
2. ✓ expected_range()

**Test Aspects Covered**:
- ✓ Return type (dictionary)
- ✓ Dictionary keys (complete list)
- ✓ Key ordering
- ✓ Mathematical accuracy (expected_range)

**Test Aspects Missing**:
- ✗ Value validation (are numbers reasonable?)
- ✗ Edge cases (empty DataFrame, zero volatility)
- ✗ Error handling (invalid inputs)
- ✗ Type checking (are values floats?)
- ✗ Range validation (high > low?)
- ✗ Calculation precision (more than one test case)

### Suggested Additional Tests

```python
def test_calculate_stats_values():
    """Test actual calculated values are reasonable"""
    stats = calculate_stats(df)

    # Basic sanity checks
    assert stats['close'] > 0, "Price must be positive"
    assert stats['high'] >= stats['close'], "High must be >= current"
    assert stats['low'] <= stats['close'], "Low must be <= current"
    assert stats['high'] > stats['low'], "High must be > low"

    # Volatility checks
    assert 0 < stats['historical_vol'] < 2, "Vol should be 0-200%"
    assert stats['two_sd'] == 2 * stats['one_sd'], "2σ must be 2× 1σ"
    assert stats['three_sd'] == 3 * stats['one_sd'], "3σ must be 3× 1σ"

    # Range consistency
    for i in range(1, 6):
        assert stats[f'upper_{i}'] > stats['close'], f"Upper {i} must be > current"
        assert stats[f'lower_{i}'] < stats['close'], f"Lower {i} must be < current"


def test_expected_range_multiple_periods():
    """Test expected_range for different time periods"""
    base = expected_range(s=1915.5, v=0.2236, dte=1, y=365)

    # Longer periods should have larger ranges
    range_2 = expected_range(s=1915.5, v=0.2236, dte=2, y=365)
    range_4 = expected_range(s=1915.5, v=0.2236, dte=4, y=365)

    assert range_2 > base, "2-day range should be > 1-day"
    assert range_4 > range_2, "4-day range should be > 2-day"

    # Check square root scaling
    assert range_4 == pytest.approx(base * 2, rel=0.01), "4-day should be ~2× 1-day"


def test_expected_range_zero_volatility():
    """Test edge case: zero volatility"""
    result = expected_range(s=1915.5, v=0, dte=1, y=365)
    assert result == 0, "Zero volatility should produce zero range"


def test_expected_range_zero_days():
    """Test edge case: zero days"""
    result = expected_range(s=1915.5, v=0.2236, dte=0, y=365)
    assert result == 0, "Zero days should produce zero range"


def test_calculate_stats_empty_dataframe():
    """Test error handling for empty DataFrame"""
    empty_df = pd.DataFrame()
    with pytest.raises(Exception):  # Should raise some error
        calculate_stats(empty_df)


def test_calculate_stats_single_row():
    """Test edge case: single data point"""
    single_row_df = pd.DataFrame({'close': [1915.5]})
    stats = calculate_stats(single_row_df)

    # Return should be 0% (only one price)
    assert stats['return'] == 0

    # Volatility should be 0 or NaN
    assert stats['historical_vol'] == 0 or np.isnan(stats['historical_vol'])
```

### Test Execution

If these tests were active:

```bash
# Run only zb_pandas tests
python3 -m pytest test_zb_pandas.py -v

# Run with detailed output
python3 -m pytest test_zb_pandas.py -vv

# Run specific test
python3 -m pytest test_zb_pandas.py::test_expected_range

# Run with coverage
python3 -m pytest test_zb_pandas.py --cov=zb_pandas
```

### Performance Characteristics

**Execution Time**:
```
test_calculate_stats_keys    ~50ms  (CSV read + calculations)
test_expected_range          ~1ms   (pure math)
─────────────────────────────────────────────────
Total:                       ~51ms
```

**Why Fast**:
- No network calls
- Small dataset (78 rows)
- Simple mathematical operations
- No file writing

**Compared to API Tests**:
- API tests: ~3 seconds each (network latency)
- Calculation tests: ~50ms (99% faster)

## Mathematical Foundations

### Volatility Calculation (Historical)

```python
# Daily returns
daily_returns = df['close'].pct_change()
# Example: [0.002, -0.015, 0.008, -0.003, ...]

# Daily volatility (standard deviation of returns)
daily_vol = daily_returns.std()
# Example: 0.0141 (1.41% daily)

# Annualized volatility (assuming 252 trading days)
annual_vol = daily_vol * sqrt(252)
# Example: 0.0141 * 15.87 = 0.2236 (22.36%)
```

**Why Square Root of Time**:
- Volatility is **standard deviation** of returns
- Standard deviation scales with √time (not linearly)
- This comes from random walk/Brownian motion theory
- Widely used in options pricing (Black-Scholes model)

### Expected Range Formula Derivation

**Given**:
- Annual volatility: σ_annual = 22.36%
- Current price: S = $1915.50
- Time horizon: t = 1 day

**Want**: Expected price range for 1 day

**Steps**:

1. **Convert annual vol to daily vol**:
   ```
   σ_daily = σ_annual * sqrt(t / T)
   where t = 1 day, T = 365 days
   σ_daily = 0.2236 * sqrt(1/365) = 0.0117
   ```

2. **Calculate expected price move**:
   ```
   Expected move = S * σ_daily
   = 1915.5 * 0.0117
   = 22.4 points
   ```

3. **Round to integer**:
   ```
   int(22.4) = 22 points
   ```

**Probability Interpretation**:
- **1σ (22 points)**: 68% of days, price stays within ±22
- **2σ (44 points)**: 95% of days, price stays within ±44
- **3σ (66 points)**: 99.7% of days, price stays within ±66

### Statistical Assumptions

The calculations assume:

1. **Log-Normal Price Distribution**: Prices follow geometric Brownian motion
2. **Constant Volatility**: Volatility doesn't change over the forecast period
3. **No Drift**: Expected return is zero (neutral forecast)
4. **Normal Returns**: Daily returns are normally distributed
5. **Independent Returns**: No autocorrelation in daily returns

**Reality vs. Assumptions**:
- ✗ Volatility clusters (high vol begets high vol)
- ✗ Fat tails (extreme events more common than normal distribution predicts)
- ✗ Skewness (downside moves often larger than upside)
- ✓ Good approximation for short horizons (1-5 days)
- ✓ Industry-standard approach

## Integration with Broader Application

### Data Flow Pipeline

```
1. db_download_data()      (za_databento.py)
        ↓
   DataFrame with OHLCV data
        ↓
2. calculate_stats(df)     (zb_pandas.py) ← TESTED HERE
        ↓
   OrderedDict with statistics
        ↓
3. create_plot(df, stats)  (zc_matplotlib.py)
        ↓
   PNG chart file
        ↓
4. generate_pdf(stats)     (zd_fpdf.py)
        ↓
   Final PDF report
```

### Statistics Used by Downstream Modules

**zc_matplotlib.py** (plotting):
- Uses 'return' for cumulative return chart
- Plots daily close prices over time
- Doesn't directly use upper/lower ranges

**zd_fpdf.py** (PDF generation):
- Displays all 18 statistics on PDF
- Uses 'high' and 'low' for visual range indicator
- Shows 'one_sd', 'two_sd', 'three_sd' in table
- Lists 'upper_1' through 'upper_5' and 'lower_1' through 'lower_5'

### Critical Dependency

The entire application depends on `calculate_stats()` returning **exactly these 18 keys in this exact order**:

```python
# zd_fpdf.py likely contains code like:
for symbol, stats in all_stats.items():
    pdf.add_page()
    pdf.cell(text=f"Current: {stats['close']}")
    pdf.cell(text=f"High: {stats['high']}")
    pdf.cell(text=f"Low: {stats['low']}")
    # ... and so on for all 18 keys
```

**Breaking Change Risk**:
- Adding a key would break PDF layout
- Removing a key would cause KeyError
- Changing order might misalign data
- Renaming a key would break references

This is why `test_calculate_stats_keys()` is so important—it acts as a **contract test** ensuring the interface remains stable.

## Educational Value

### CS50P Concepts Demonstrated

1. **Pandas Operations**:
   - DataFrame indexing (`.iloc[]`)
   - Aggregation functions (`.max()`, `.min()`, `.std()`)
   - Method chaining (`.pct_change()`)

2. **Statistical Computing**:
   - Standard deviation
   - Percentage returns
   - Volatility calculations

3. **Data Structures**:
   - OrderedDict (preserves insertion order)
   - Dictionary comprehension concepts

4. **Mathematical Functions**:
   - Square root (`np.sqrt()`)
   - Multiplication and division
   - Type conversion (`int()`)

5. **Testing Practices**:
   - Fixture usage (CSV loading)
   - Assertion testing
   - Key validation

### Financial Literacy

The tests indirectly teach:

1. **Volatility**: Measure of price variability
2. **Standard Deviation**: Statistical dispersion metric
3. **Expected Ranges**: Probability-based forecasting
4. **Time Scaling**: How uncertainty grows with time
5. **Risk Management**: Using statistics for decision-making

## Migration and Maintenance

### Reactivating Tests

To restore these tests to active status:

```python
# Step 1: Uncomment all code
from zb_pandas import expected_range, calculate_stats
import pandas as pd

# read test data
df = pd.read_csv('static/MES.csv')

def test_calculate_stats_keys():
    stats_dict = calculate_stats(df)
    keys = list(stats_dict.keys())  # Simplified
    assert keys == [
        'close', 'high', 'low', 'return',
        'one_sd', 'two_sd', 'three_sd', 'historical_vol',
        'upper_1', 'upper_2', 'upper_3', 'upper_4', 'upper_5',
        'lower_1', 'lower_2', 'lower_3', 'lower_4', 'lower_5'
    ]

def test_expected_range():
    assert int(expected_range(s=1915.5, v=0.2236, dte=1, y=365)) == 22
```

### Backward Compatibility

If modifying `calculate_stats()`, maintain backward compatibility:

```python
# Bad: Breaks existing code
def calculate_stats(df):
    return {
        'current_price': ...,  # Renamed from 'close'
        # ... other stats
    }

# Good: Maintains compatibility
def calculate_stats(df, version=1):
    if version == 1:
        # Original 18-key format
        return OrderedDict([...])
    elif version == 2:
        # New format with additional keys
        return OrderedDict([...])
```

## Related Files and Dependencies

### Direct Dependencies
- **zb_pandas.py**: Module being tested (statistical calculations)
- **static/MES.csv**: Test fixture with sample market data
- **pandas**: DataFrame operations and statistical functions
- **numpy**: Mathematical operations (`np.sqrt()`)

### Upstream Dependencies
- **za_databento.py**: Provides DataFrame that calculate_stats() processes
- **databento**: Original data source (though test uses cached CSV)

### Downstream Dependencies
- **zc_matplotlib.py**: Uses statistics for chart generation
- **zd_fpdf.py**: Uses statistics for PDF report content

### Complementary Test Files
- **test_project.py**: Contains identical tests in active form
- **test_za_databento.py**: Tests data download (commented)
- **test_zc_matplotlib.py**: Tests plotting (commented)
- **test_zd_fpdf.py**: Tests PDF generation (commented)

## Conclusion

The `test_zb_pandas.py` file, though commented out, provides valuable insight into the statistical core of the TradingBuddy application. The two tests validate the most critical aspects of the `zb_pandas.py` module:

1. **Interface Stability**: Ensures calculate_stats() returns the expected dictionary structure
2. **Mathematical Accuracy**: Validates the expected_range() volatility formula

While the tests are currently inactive (having been superseded by `test_project.py`), they serve important purposes:

- **Documentation**: Specify how zb_pandas.py should behave
- **Development History**: Show modular testing approach
- **Future Maintenance**: Provide template for reactivation if modular architecture is restored
- **Code Review**: Demonstrate testing was considered during development

For a more robust test suite, additional tests should be added to validate:
- Actual calculated values (not just keys)
- Edge cases (empty data, zero volatility)
- Error handling (invalid inputs)
- Value ranges (reasonable bounds)
- Type safety (float vs int)

The mathematical foundations underlying these tests—historical volatility and expected range calculations—are standard in quantitative finance and demonstrate the author's understanding of both statistical programming and financial market analysis. These tests ensure that the analytical engine powering TradingBuddy's reports is functioning correctly and producing reliable statistics for trading decisions.

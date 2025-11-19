# Keyword Index: zb_pandas.py

## A

### Annualized Volatility
**Description**: Standard deviation of returns scaled to one year using √252
**Context**: Calculated as np.sqrt(252) * np.std(daily_returns), stored as historical_vol
**Links**: [zb_pandas.py_docs.md#historical-volatility](zb_pandas.py_docs.md#historical-volatility)

## C

### calculate_stats()
**Description**: Main function computing 18 financial statistics from OHLCV DataFrame
**Context**: Returns OrderedDict with price metrics, volatility, and expected ranges
**Links**: [zb_pandas.py_docs.md#calculate-stats-function-definition](zb_pandas.py_docs.md#calculate-stats-function-definition)

### close price
**Description**: Most recent closing price from DataFrame
**Context**: Extracted as df.iloc[-1]['close'], used as base for projections
**Links**: [zb_pandas.py_docs.md#current-close-price](zb_pandas.py_docs.md#current-close-price)

### Confidence Intervals
**Description**: Statistical ranges with specified probability levels
**Context**: 1σ=68%, 2σ=95%, 3σ=99.7% based on normal distribution
**Links**: [zb_pandas.py_docs.md#statistical-interpretation](zb_pandas.py_docs.md#statistical-interpretation)

## D

### Daily Returns
**Description**: Percentage change in price from one day to next
**Context**: Calculated via df['close'].pct_change(1) for volatility computation
**Links**: [zb_pandas.py_docs.md#historical-volatility](zb_pandas.py_docs.md#historical-volatility)

### diff() method
**Description**: Pandas method calculating difference between consecutive rows
**Context**: df['close'].diff(1) gives absolute price changes for standard deviation
**Links**: [zb_pandas.py_docs.md#one-standard-deviation](zb_pandas.py_docs.md#one-standard-deviation)

## E

### expected_range()
**Description**: Function calculating expected price movement over N days
**Context**: Formula: price × volatility × √(days/365), used for upper/lower bounds
**Links**: [zb_pandas.py_docs.md#expected-range-function](zb_pandas.py_docs.md#expected-range-function)

## G

### Geometric Brownian Motion
**Description**: Statistical model assuming log-normal price distribution
**Context**: Mathematical foundation for volatility scaling and range projections
**Links**: [zb_pandas.py_docs.md#statistical-foundation](zb_pandas.py_docs.md#statistical-foundation)

## H

### high price
**Description**: Maximum closing price over 3-month period
**Context**: Calculated as round(df['close'].max(), 0)
**Links**: [zb_pandas.py_docs.md#3-month-high](zb_pandas.py_docs.md#3-month-high)

### historical_vol
**Description**: Annualized volatility as decimal (e.g., 0.1842 = 18.42%)
**Context**: Used in expected_range() for price projections
**Links**: [zb_pandas.py_docs.md#historical-volatility](zb_pandas.py_docs.md#historical-volatility)

## L

### low price
**Description**: Minimum closing price over 3-month period
**Context**: Calculated as round(df['close'].min(), 0)
**Links**: [zb_pandas.py_docs.md#3-month-low](zb_pandas.py_docs.md#3-month-low)

### lower bounds
**Description**: Expected minimum prices for 1-5 day periods (lower_1 through lower_5)
**Context**: Current price minus expected_range for each time period
**Links**: [zb_pandas.py_docs.md#lower-bound-projections](zb_pandas.py_docs.md#lower-bound-projections)

## N

### Normal Distribution
**Description**: Bell curve probability distribution assumed for price movements
**Context**: Justifies 68-95-99.7 rule for standard deviation confidence levels
**Links**: [zb_pandas.py_docs.md#statistical-foundation](zb_pandas.py_docs.md#statistical-foundation)

### numpy
**Description**: Numerical computing library for mathematical operations
**Context**: Used for np.sqrt() and np.std() functions
**Links**: [zb_pandas.py_docs.md#numpy-library](zb_pandas.py_docs.md#numpy-library)

## O

### one_sd
**Description**: One standard deviation of daily price changes in points
**Context**: Calculated as int(df['close'].diff(1).std())
**Links**: [zb_pandas.py_docs.md#one-standard-deviation](zb_pandas.py_docs.md#one-standard-deviation)

### OrderedDict
**Description**: Dictionary maintaining insertion order for consistent statistics
**Context**: Return type containing 18 key-value pairs in specific sequence
**Links**: [zb_pandas.py_docs.md#ordereddict-structure](zb_pandas.py_docs.md#ordereddict-structure)

## P

### pandas
**Description**: Data analysis library providing DataFrame operations
**Context**: Used for max(), min(), diff(), pct_change(), std() methods
**Links**: [zb_pandas.py_docs.md#pandas-library](zb_pandas.py_docs.md#pandas-library)

### pct_change() method
**Description**: Pandas method calculating percentage change between rows
**Context**: df['close'].pct_change(1) computes daily returns for volatility
**Links**: [zb_pandas.py_docs.md#percentage-returns](zb_pandas.py_docs.md#percentage-returns)

### pprint
**Description**: Pretty printer module for formatted dictionary display
**Context**: Used in main() to show calculated statistics nicely
**Links**: [zb_pandas.py_docs.md#prettyprinter-setup](zb_pandas.py_docs.md#prettyprinter-setup)

## R

### Return Calculation
**Description**: Percentage change in price over 3-month period
**Context**: Formula (final - initial) / final, rounded to 4 decimals
**Links**: [zb_pandas.py_docs.md#return-calculation](zb_pandas.py_docs.md#return-calculation)

### Rounding Strategy
**Description**: Different precision levels for different statistic types
**Context**: Whole numbers for bounds, 4 decimals for percentages, integers for SD
**Links**: [zb_pandas.py_docs.md#rounding-strategy](zb_pandas.py_docs.md#rounding-strategy)

## S

### Standard Deviation
**Description**: Measure of variability from the mean
**Context**: Calculated for both absolute changes (diff) and relative changes (pct_change)
**Links**: [zb_pandas.py_docs.md#standard-deviation-calculations](zb_pandas.py_docs.md#standard-deviation-calculations)

### Statistical Foundation
**Description**: Mathematical assumptions underlying calculations
**Context**: Log-normal distribution, volatility scaling, confidence intervals
**Links**: [zb_pandas.py_docs.md#statistical-foundation](zb_pandas.py_docs.md#statistical-foundation)

## T

### three_sd
**Description**: Three standard deviations (99.7% confidence interval)
**Context**: Calculated as one_sd × 3, represents extreme daily moves
**Links**: [zb_pandas.py_docs.md#multiple-standard-deviations](zb_pandas.py_docs.md#multiple-standard-deviations)

### Time Scaling
**Description**: Volatility adjustment for different time periods using square root
**Context**: √T factor in expected_range and √252 for annualization
**Links**: [zb_pandas.py_docs.md#volatility-scaling](zb_pandas.py_docs.md#volatility-scaling)

### Trading Days
**Description**: Number of market-open days per year (252)
**Context**: Used in annualization factor √252 for volatility calculation
**Links**: [zb_pandas.py_docs.md#why-252-trading-days](zb_pandas.py_docs.md#why-252-trading-days)

### two_sd
**Description**: Two standard deviations (95% confidence interval)
**Context**: Calculated as one_sd × 2, typical range for daily moves
**Links**: [zb_pandas.py_docs.md#multiple-standard-deviations](zb_pandas.py_docs.md#multiple-standard-deviations)

## U

### upper bounds
**Description**: Expected maximum prices for 1-5 day periods (upper_1 through upper_5)
**Context**: Current price plus expected_range for each time period
**Links**: [zb_pandas.py_docs.md#upper-bound-projections](zb_pandas.py_docs.md#upper-bound-projections)

## V

### Volatility Scaling
**Description**: Mathematical relationship between time period and volatility
**Context**: Volatility grows with square root of time, not linearly
**Links**: [zb_pandas.py_docs.md#mathematical-scaling](zb_pandas.py_docs.md#mathematical-scaling)

## Z

### zb_pandas.py
**Description**: Statistical calculations module in TradingBuddy pipeline
**Context**: Second module (zb), processes data from za_databento into metrics
**Links**: [zb_pandas.py_docs.md#file-metadata](zb_pandas.py_docs.md#file-metadata)

---

**Total Unique Keywords**: 35
**Categories**: Functions (2), Statistics (12), Methods (6), Libraries (3), Data Types (3), Concepts (9)

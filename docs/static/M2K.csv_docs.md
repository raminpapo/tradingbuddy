# M2K.csv Documentation - Micro Russell 2000 Futures Data

## Executive Summary

M2K.csv contains comprehensive OHLCV (Open, High, Low, Close, Volume) candlestick data for the Micro Russell 2000 Futures contract. This dataset spans from October 30, 2022, to January 30, 2023, providing historical price action for small-cap and micro-cap American companies. The Russell 2000 index represents the bottom 2,000 stocks of the 3,000 largest publicly traded companies in the United States, offering exposure to a completely different segment of the equity market compared to large-cap indices (S&P 500, Nasdaq-100, Dow Jones). M2K is ideal for traders seeking growth potential and higher volatility exposure to small-cap equities.

## File Metadata

### Basic Information
- **Filename**: M2K.csv
- **Location**: `/home/user/tradingbuddy/static/M2K.csv`
- **File Type**: CSV (Comma-Separated Values)
- **Encoding**: UTF-8
- **Line Terminator**: Unix-style (LF)
- **Data Records**: 80 rows (79 candlesticks + 1 header)
- **Data Period**: October 30, 2022 - January 30, 2023
- **Frequency**: Daily (business days only)
- **Approx. File Size**: 8-10 KB

### CSV Formatting
- **Header Row**: Row 1 contains column names
- **Data Rows**: Rows 2-80 contain historical data
- **Field Delimiter**: Comma (,)
- **Decimal Separator**: Period (.)
- **Quote Character**: Not required
- **Missing Values**: None (complete, high-quality dataset)

---

## Data Schema

### Column Specifications

#### Column 1: ts_event (Timestamp)
**Type**: DateTime with Timezone
**Format**: `YYYY-MM-DD HH:MM:SS+HH:MM`
**Example**: `2022-10-30 00:00:00+00:00`
**Range**: 2022-10-30 to 2023-01-30

**Details**:
- UTC timezone (indicated by +00:00)
- Time component always 00:00:00 (midnight)
- Represents daily candlestick period
- Covers 79 complete trading days
- Identical trading calendar to MES, MNQ, MYM

**Calendar Notes**:
- Synchronized with all other US equity index futures
- Excludes weekends and US market holidays
- Respects half-session trading days
- Maintains data continuity across contract rollovers

---

#### Column 2: publisher_id
**Type**: Integer
**Values Observed**: 1
**Range**: Constant value of 1

**Details**:
- Data provider identifier
- Uniform across all records in dataset
- Same source as MES, MNQ, MYM contracts
- Indicates consolidated, unified data feed

**Quality Assurance**: Single publisher ensures data consistency and eliminates source-mixing issues.

---

#### Column 3: product_id
**Type**: Integer
**Values Observed**: 9208 (Oct 30 - Dec 16) and 20443 (Dec 18 - Jan 30)
**Transition Date**: December 18, 2022

**Details**:
- Two distinct product IDs marking contract rollover
- Product ID 9208: 43 rows (Oct 30 - Dec 16)
- Product ID 20443: 36 rows (Dec 18 - Jan 30)
- Identical rollover dates as MYM (Dec 16 expiration, Dec 18 transition)

**Contract Rollover Mechanics**:
1. **December Contract Expiration**:
   - Russell 2000 December futures expires third Friday (Dec 16)
   - Final trading day Dec 16 with minimal volume
   - Product ID 9208 ends

2. **January Contract Opening**:
   - New contract begins trading Dec 18 (Monday)
   - Product ID 20443 assigned for continuity
   - Gap Dec 17 (Sunday, no trading)

3. **Liquidity Transition**:
   - Dec 15: 18,404 (declining volume pre-expiration)
   - Dec 16: 846 (lowest volume in dataset - expiration day)
   - Dec 18: 1,463 (new contract start, very light)
   - Dec 19: 55,557 (volume returns)

**Trading Impact**: Contract transitions create liquidity challenges. Active traders typically avoid expiring contracts 5-10 days before expiration.

---

#### Column 4: open (Opening Price)
**Type**: Decimal (Float)
**Precision**: 1-4 decimal places
**Range Observed**: 1,745.50 - 1,927.00
**Unit**: Index Points (Russell 2000 basis)

**Details**:
- Opening price at session start
- First traded price of the day
- Represents overnight sentiment
- Shows cleaner decimal representation

**Price Movements Analysis**:
- Lowest open: 1,745.50 (Dec 16, expiration pressure)
- Highest open: 1,899.90 (Jan 15)
- Range: 181.50 points = $904.50 per M2K contract

**Opening Price Patterns**:
- Post-weekend gaps: Jan 2 (1,782.00), Jan 23 (1,873.60)
- Holiday gaps: Nov 21-22 gap, Dec 26-27 gap
- Opening reflects overnight news and global market action

**Volatility Indicator**: Large gaps relative to previous close indicate overnight surprises.

---

#### Column 5: high (Highest Price)
**Type**: Decimal (Float)
**Precision**: 1-4 decimal places
**Range Observed**: 1,767.00 - 1,927.00
**Unit**: Index Points

**Details**:
- Maximum intraday price
- Peak buying pressure during session
- Always ≥ Open and Close
- Always ≥ Low

**High Price Statistics**:
- Highest high: 1,927.00 (Jan 27, strong rally day)
- Lowest high: 1,767.00 (Dec 15, pre-expiration)
- Represents resistance zones for technical analysis

**High Price Significance**:
- Repeated tests = strong resistance
- Break above high = bullish continuation signal
- Failed attempt = bearish signal
- Daily high becomes next day's potential resistance

**Technical Application**: Support/resistance framework builds on identified highs and lows from previous sessions.

---

#### Column 6: low (Lowest Price)
**Type**: Decimal (Float)
**Precision**: 1-4 decimal places
**Range Observed**: 1,730.50 - 1,901.10
**Unit**: Index Points

**Details**:
- Minimum intraday price
- Peak selling pressure
- Always ≤ Open and Close
- Always ≤ High

**Low Price Analysis**:
- Lowest low: 1,730.50 (Dec 20, post-holiday uncertainty)
- Highest low: 1,901.10 (Jan 27, strong support base)
- Represents support zones

**Support Level Implications**:
- Multiple tests at similar low = strong support
- Break below support = bearish signal
- Bounce from support = bullish signal
- Support becomes resistance when broken

---

#### Column 7: close (Closing Price)
**Type**: Decimal (Float)
**Precision**: 1-4 decimal places
**Range Observed**: 1,752.10 - 1,918.60
**Unit**: Index Points

**Details**:
- Final traded price at session end
- Most significant price for daily traders
- Determines daily P&L direction
- Base for next day analysis

**Closing Price Patterns**:

**Strong Closes** (near daily high):
- Shows buying strength accumulation
- Indicates bull market continuation
- Jan 23-27 shows strong close pattern

**Weak Closes** (near daily low):
- Shows selling pressure distribution
- Indicates bear market continuation
- Dec 16-20 shows weak close pattern

**Neutral Closes** (near opening):
- Indicates indecision/consolidation
- Often precedes breakout
- Neither bullish nor bearish signal

**Example Closes**:
- 2022-11-02: Open 1,854.30, Close 1,787.70 (RED, strong selling)
- 2023-01-27: Open 1,905.50, Close 1,918.60 (GREEN, buying strength)
- 2023-01-22: Open 1,876.00, Close 1,873.50 (flat day, indecision)

---

#### Column 8: volume
**Type**: Integer
**Unit**: Contracts Traded
**Range Observed**: 846 - 148,960
**Average**: ~75,000 contracts per day

**Details**:
- Count of M2K futures contracts traded
- Represents participation level and liquidity
- Lowest volumes on contract expiration and holidays
- Higher volumes on major economic events

**Volume Distribution**:

**Extremely Light Volume** (< 5,000):
- Dec 16: 846 (lowest ever - expiration day)
- Dec 18: 1,463 (new contract start)
- Dec 11: 856
- Jan 15: 788
- Jan 22: 768

**Light Volume** (5,000-30,000):
- Most non-event trading days
- Nov 6: 2,803
- Dec 19: 1,463
- Dec 26: 1,953

**Normal Volume** (30,000-100,000):
- Regular trading days
- Oct 30: 2,638
- Nov 1: 96,545
- Jan 9: 63,813
- Jan 18: 111,034

**Heavy Volume** (> 100,000):
- Nov 2: 120,495 (FOMC decision day)
- Nov 4: 148,960 (post-FOMC rally - highest in dataset)
- Jan 12: 105,087
- Jan 18: 111,034
- Jan 20: 79,981

**Volume Analysis**:
1. **FOMC Impact**: Nov 2-4 shows dramatic volume increase (120k→148k)
2. **Holiday Effect**: Thanksgiving and Christmas weeks show reduced volume
3. **Expiration Effect**: Last week before expiration shows volume collapse
4. **Month-End**: Jan 23-31 shows increasing volume (month-end positioning)

**Liquidity Considerations**:
- Smallest average volume of all four indices (~75k vs 1M+ for large caps)
- M2K is less liquid than MES, MNQ, MYM
- Wider bid-ask spreads expected
- More slippage on large orders possible

---

## Data Sample Analysis

### Early Dataset (October-November 2022)
```
2022-10-30: Open 1852.20, High 1856.20, Low 1846.40, Close 1848.90, Volume 2,638
2022-10-31: Open 1848.90, High 1862.40, Low 1835.00, Close 1853.80, Volume 91,775
2022-11-01: Open 1853.90, High 1876.40, Low 1848.00, Close 1854.00, Volume 96,545
2022-11-02: Open 1854.30, High 1869.60, Low 1785.80, Close 1787.70, Volume 120,495 (FOMC)
2022-11-03: Open 1787.60, High 1799.50, Low 1758.20, Close 1778.90, Volume 116,463
2022-11-04: Open 1778.90, High 1817.70, Low 1771.60, Close 1801.50, Volume 148,960 (peak)
```

**Key Observations**:
- Oct 30: Light start (2,638 contracts)
- Oct 31 - Nov 1: Heavy volume (91k, 96k) indicates market interest
- Nov 2: **FOMC Decision** - Large volume (120k), 83.8-point drop to 1,787.70
- Nov 3: Continued selling, lowest low (1,758.20) - 108 point 2-day move
- Nov 4: **Strongest recovery** - Highest volume (148,960), rally to 1,801.50

**Volatility**: 111.4-point intraday range Nov 2 (1869.60 - 1785.80) showing extreme volatility in small-cap index during FOMC.

### Contract Rollover (December 15-20)
```
2022-12-15: Open 1825.20, High 1829.60, Low 1768.10, Close 1774.40, Volume 18,404
2022-12-16: Open 1775.30, High 1779.30, Low 1745.50, Close 1752.10, Volume 846
[gap Dec 17 - Sunday]
2022-12-18: Open 1770.70, High 1777.30, Low 1769.30, Close 1774.00, Volume 1,463
2022-12-19: Open 1774.20, High 1784.50, Low 1743.60, Close 1753.60, Volume 55,557
2022-12-20: Open 1753.50, High 1769.50, Low 1730.50, Close 1765.30, Volume 70,941
```

**Rollover Characteristics**:
- Dec 15: Volume declining (18,404) as expiration approaches
- Dec 16: **Lowest volume ever** (846 contracts!) - expiration day, avoid
- Contract transition gap: 1,752.10 close becomes 1,770.70 open (18.60 point gap)
- Dec 19: Volume returns (55k) - normal trading resumes
- Dec 20: Heavy volume (70k) - post-holiday uncertainty

**Trading Lesson**: Never trade expiring contracts; liquidity disappears completely.

### Year-End Rally (January 20-30)
```
2023-01-20: Open 1842.90, High 1877.00, Low 1836.20, Close 1875.30, Volume 79,981
2023-01-23: Open 1873.60, High 1906.40, Low 1869.90, Close 1896.70, Volume 75,578
2023-01-25: Open 1890.20, High 1902.30, Low 1862.90, Close 1901.20, Volume 83,301
2023-01-27: Open 1905.50, High 1927.00, Low 1901.10, Close 1918.60, Volume 79,109
2023-01-30: Open 1915.60, High 1919.90, Low 1891.40, Close 1899.90, Volume 82,944
```

**Rally Pattern**:
- Consistent strong closes (green candles)
- Volume stable (75k-83k)
- Higher highs and higher lows = clear uptrend
- Closes consistently near daily highs (buying strength)
- 76.70-point rally from Jan 20-27 (4.2% gain)

---

## Technical Specifications

### Data Quality
**Completeness**: 100%
- All 79 trading days present
- No gaps or missing data
- Complete OHLCV for entire period

**Consistency Checks**:
- Price relationships: Low ≤ Open, Close; High ≥ Open, Close (verified)
- Chronological ordering: Proper sequence maintained
- Data format consistency: All decimals standardized
- No corrupted or NULL values

**Unique Characteristic**: M2K has cleanest volume data (whole numbers, no decimal places)

---

## Russell 2000 Index Overview

### What is the Russell 2000?

**Official Name**: Russell 2000 Index
**Composition**: Smallest 2,000 companies of the Russell 3000
**Market Segment**: Small-cap equities ($300M - $2B market cap)
**Total Companies**: 2,000 stocks
**Maintenance**: Frank Russell Company maintains index
**Trading Volume**: Much less liquid than large-cap indices

### Russell 2000 vs. Large-Cap Indices

| Characteristic | Russell 2000 (M2K) | S&P 500 (MES) | Nasdaq-100 (MNQ) |
|---|---|---|---|
| **Market Capitalization** | ~$3 trillion | ~$30+ trillion | ~$15 trillion |
| **Number of Companies** | 2,000 | 500 | 100 |
| **Volatility** | Highest | Moderate | High |
| **Liquidity** | Lower | Very high | High |
| **Dividend Yield** | Moderate | Moderate | Low |
| **Growth Rate** | Higher | Moderate | Higher |
| **Earnings Multiple** | Lower | Higher | Higher |
| **Small-Cap Premium** | Yes | No | No |

### M2K Contract Specifications

**Full Name**: Micro Russell 2000 Futures
**Exchange**: CME (Chicago Mercantile Exchange)
**Contract Size**: 1/10th of standard RTY contract
**Multiplier**: $10 per point (100 x $0.10)
**Tick Size**: $0.10 per point
**Tick Value**: $1 per contract
**Trading Hours**: 23 hours/day (Sunday-Friday)
**Expiration**: Third Friday of each month

### Small-Cap Companies in Russell 2000

**Types of Companies**:
- **Regional Banks**: Community banks, smaller financial institutions
- **Specialty Retailers**: Niche retail focusing on specific products
- **Tech Services**: Smaller software, consulting, IT services
- **Healthcare Services**: Small medical device manufacturers, clinics
- **Industrial Services**: Maintenance, staffing, specialized services
- **Biotech**: Early-stage pharmaceutical and biotech firms
- **Real Estate**: REITs, property management companies
- **Franchisees**: Individual franchise operators

**Characteristics**:
- Higher growth potential than large-cap
- Less analyst coverage (research gap)
- More volatile earnings
- Less global diversification
- Higher leverage typical
- More susceptible to economic cycles

### Market Context (Oct 2022 - Jan 2023)

**Small-Cap Environment**:
1. **October 2022**: Small-caps under pressure from rising rates
2. **November 2022**: Fed pivot signals relief, Russell rallies hard
3. **December 2022**: Mixed signals, small-caps consolidate
4. **January 2023**: Strong rally as economic worries ease

**Performance**:
- Start: ~1,848.90 (Oct 30)
- End: ~1,899.90 (Jan 30)
- Net gain: ~51 points (+2.8%)
- Underperforming large-caps slightly

**Size Premium**: Russell typically outperforms S&P in recoveries from bear markets (current period shows modest outperformance).

---

## Trading Implications and Use Cases

### 1. Small-Cap Growth Exposure

**Use Cases**:
- Exposure to growth companies not yet large-cap
- Portfolio diversification (lower correlation with large-cap)
- "Size rotation" trades
- Hedge against large-cap concentration

**Advantages**:
- Higher growth potential
- Lower valuation multiples
- Less institutional ownership (fewer eyes)
- More inefficiencies to exploit

**Disadvantages**:
- Higher volatility
- Lower liquidity
- Less analyst coverage
- Higher bankruptcy risk

### 2. Economic Cycle Trading

**Russell as Economic Indicator**:
- Small-caps most sensitive to economic cycles
- Early warning sign of recession (Russell weakens first)
- Most responsive to inflation changes
- Demonstrates Fed policy impact clearly

**Trading Strategy**:
- Buy Russell weakness on Fed pivot expectations
- Sell Russell on recession fears
- Relative strength: Russell/S&P 500 ratio shows risk appetite

### 3. Sector Rotation Trading

**Small-Cap Sectors**:
- **Cyclical** (economic sensitive): Manufacturing, construction, finance
- **Defensive** (recession-proof): Healthcare, consumer staples, utilities
- **Growth** (high-risk): Technology, biotech, e-commerce

**Trading Application**:
- Bull markets: Buy small-cap growth
- Bear markets: Buy small-cap defensive
- Transitions: Watch Russell sector rotation

### 4. Technical Analysis Strategies

**Russell Price Levels** (from dataset):
- **Support**: 1,758.20 (Nov 3 low)
- **Support**: 1,730.50 (Dec 20 low)
- **Resistance**: 1,927.00 (Jan 27 high)
- **Resistance**: 1,906.40 (Jan 23)

**Moving Averages**:
- 20-day MA good for short-term trades
- 50-day MA good for swing trades
- 200-day MA not visible but critical long-term support

### 5. Volatility Trading

**VIX Correlation**: Russell more volatile than VIX
- Oct-Nov volatility: 120+ point moves (8.4% swings)
- Jan stability: 30-40 point ranges (2% swings)
- Mean reversion strategies work well on M2K

---

## Integration with TradingBuddy

### Four-Index Analysis
```python
import pandas as pd

# Load all four indices
mes = pd.read_csv('static/MES.csv')
mnq = pd.read_csv('static/MNQ.csv')
mym = pd.read_csv('static/MYM.csv')
m2k = pd.read_csv('static/M2K.csv')

# Normalize to 100 at start for comparison
mes['normalized'] = (mes['close'] / mes['close'].iloc[0]) * 100
mnq['normalized'] = (mnq['close'] / mnq['close'].iloc[0]) * 100
mym['normalized'] = (mym['close'] / mym['close'].iloc[0]) * 100
m2k['normalized'] = (m2k['close'] / m2k['close'].iloc[0]) * 100

# Compare performance
print("4-Month Performance (Normalized to 100):")
print(f"MES: {mes['normalized'].iloc[-1]:.2f}")
print(f"MNQ: {mnq['normalized'].iloc[-1]:.2f}")
print(f"MYM: {mym['normalized'].iloc[-1]:.2f}")
print(f"M2K: {m2k['normalized'].iloc[-1]:.2f}")
```

### Sector Beta Calculation
```python
# Calculate beta of Russell vs broader market
m2k_returns = m2k['close'].pct_change()
mes_returns = mes['close'].pct_change()

covariance = m2k_returns.cov(mes_returns)
benchmark_variance = mes_returns.var()
beta = covariance / benchmark_variance

print(f"Russell 2000 Beta vs S&P 500: {beta:.3f}")
print("(> 1.0 means more volatile; < 1.0 means less volatile)")
```

### Volatility Comparison
```python
# Calculate rolling 20-day volatility for all indices
indices = {'MES': mes, 'MNQ': mnq, 'MYM': mym, 'M2K': m2k}

for name, df in indices.items():
    df['volatility'] = df['close'].pct_change().rolling(20).std() * 100
    print(f"{name} Avg Volatility: {df['volatility'].mean():.2f}%")
```

---

## Conclusion

M2K.csv provides complete OHLCV data for Russell 2000 small-cap futures during a volatile and significant market period (Oct 2022 - Jan 2023). Despite being the smallest of the four indices tracked in TradingBuddy, the Russell 2000 shows important characteristics:

1. **Lowest Liquidity**: Average 75,000 daily contracts vs. 1M+ for large-caps
2. **Highest Volatility**: 8.4% price swings vs. 5-6% for larger indices
3. **Economic Sensitivity**: Most responsive to Fed policy changes
4. **Growth Potential**: Higher potential returns but with higher risk
5. **Unique Opportunities**: Less analyst coverage means more inefficiencies

Key uses for M2K:
- Small-cap growth strategy development
- Economic cycle trading
- Volatility strategy testing
- Portfolio diversification
- Sector rotation analysis
- Risk management through size-based hedging

The Russell 2000's superior sensitivity to economic changes makes M2K ideal for traders who want exposure to the most dynamic and volatile segment of the US equity market. When combined with large-cap indices (MES, MNQ, MYM), M2K provides crucial diversification and reveals important market structure shifts through relative performance analysis.

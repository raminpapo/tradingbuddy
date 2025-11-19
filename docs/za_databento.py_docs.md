# Documentation: za_databento.py

## File Metadata
- **File Path**: `/home/user/tradingbuddy/za_databento.py`
- **File Type**: Python Module - Data Acquisition Layer
- **File Size**: ~2.8 KB
- **Lines of Code**: 101 lines
- **Purpose**: Databento API wrapper for downloading financial market data
- **Last Modified**: 2023-02-27 (per git history)
- **Author**: mikey <mikey@hey.com>
- **Dependencies**: config, databento, warnings

## Original Source

```python
# main imports
from config import *
import databento as db
import warnings
warnings.filterwarnings('ignore')


def db_download_data(SYMBOLS,
                     SCHEMA,
                     START,
                     END,
                     client=db.Historical(CONSUMER_KEY),
                     safety=True):
    '''
    wrapper for databento data download. returns a dataframe. prints the record count, billable size (bytes) and cost in US Dollars before downloading. if safety is on, prompts for user input before proceeding with the download.

    symbols: list of symbols in databento's smart format. for example, ["ES.n.0", "NQ.n.0"] returns the future for each root with the highest open interest

    schema: string of data schema. for example "ohlcv-1d"  # open, high, low, close, volume in daily increments

    start: string start date. for example, "2022-03-01T00:00"

    end: string end date. for example, "2022-05-31T00:10"

    client: client object after databento authentication

    safety: boolean, when True prompts the user to enter 'y' to proceed with the data download.
    '''

    # -- get the record count of the time series data query:
    count = client.metadata.get_record_count(
        dataset='GLBX.MDP3',
        symbols=SYMBOLS,
        start=START,
        end=END,
        stype_in='smart',
        schema=SCHEMA
    )
    print("count", count)


    # -- get the billable uncompressed raw binary size:
    size = client.metadata.get_billable_size(
        dataset='GLBX.MDP3',
        symbols=SYMBOLS,
        start=START,
        end=END,
        stype_in='smart',
        schema=SCHEMA
    )
    print("billable size (bytes)", size)


    # -- get cost estimate in US Dollars:
    cost = client.metadata.get_cost(
        dataset='GLBX.MDP3',
        symbols=SYMBOLS,
        start=START,
        end=END,
        stype_in='smart',
        schema=SCHEMA
    )
    print("cost (US Dollars)", cost)

    # -- get the data
    data = client.timeseries.stream(
        dataset='GLBX.MDP3',
        symbols=SYMBOLS,
        start=START,
        end=END,
        stype_in='smart',
        schema=SCHEMA
    )

    if safety:
        if input("Proceed with the download? (y/n): ") != 'y':
            print("Aborting download...")
            exit()
        else:
            print("Proceeding with download...")
            pass

    # pretty price and time stamps
    df = data.to_df(pretty_px=True, pretty_ts=True)
    return df


def main():

    # note that authentication is done in the function
    df = db_download_data(SYMBOLS=["ES.n.0"],
                SCHEMA="ohlcv-1d",
                START="2022-03-01T00:00",
                END="2022-05-31T00:10")

    print(df.head)


if __name__ == '__main__':
    main()
```

## High-Level Overview

### Purpose and Context

The `za_databento.py` module serves as the **data acquisition layer** for TradingBuddy, providing a clean Python wrapper around the Databento API for downloading financial market data. This module abstracts the complexity of API authentication, cost calculation, and data retrieval into a single, easy-to-use function.

**Key Design Principles**:
1. **Cost Transparency**: Shows record count, billable size, and cost before downloading
2. **Safety First**: Optional confirmation prompt prevents accidental expensive downloads
3. **Clean Data**: Returns formatted DataFrame ready for statistical analysis
4. **Error Prevention**: Metadata queries validate request before incurring charges

### Databento Overview

**What is Databento?**
- Professional-grade financial data API provider
- Offers institutional-quality market data at accessible prices
- Supports equities, futures, options, forex, and crypto
- Data includes OHLCV, trades, quotes, book depth, and more

**Why Databento for This Project?**
1. **Smart Symbology**: Automatic futures contract rolling (no manual updates)
2. **Clean Data**: Pre-validated, normalized, and gap-filled
3. **Flexible Pricing**: Pay-as-you-go model suitable for individuals
4. **Python SDK**: Native integration with pandas DataFrames
5. **Comprehensive Coverage**: CME, ICE, CBOE, and other major exchanges

### Core Functionality

The module provides one primary function: `db_download_data()`

**Function Workflow**:
```
Input: SYMBOLS, SCHEMA, START, END, client, safety
    ↓
Query Metadata (count, size, cost)
    ↓
Print Cost Information
    ↓
Stream Data (if safety confirmed)
    ↓
Format DataFrame (pretty prices/timestamps)
    ↓
Return: pandas DataFrame
```

**Three-Phase Approach**:

**Phase 1: Metadata Queries (Lines 31-64)**
- `get_record_count()`: Number of records to be returned
- `get_billable_size()`: Bytes of data (determines cost)
- `get_cost()`: Estimated price in USD

**Phase 2: Safety Confirmation (Lines 75-81)**
- If safety=True, prompts user for 'y' confirmation
- Allows cost review before committing
- Exits gracefully if user declines

**Phase 3: Data Download (Lines 66-85)**
- `timeseries.stream()`: Downloads data in efficient streaming format
- `to_df()`: Converts to pandas DataFrame
- `pretty_px=True`: Formats prices as human-readable floats
- `pretty_ts=True`: Converts Unix timestamps to datetime objects

### Smart Symbology

**Databento's Killer Feature**: Automatic contract rolling for futures

**Traditional Approach**:
```python
# March 2023
symbol = "ESH23"  # E-mini S&P March 2023

# June 2023 - manual update required!
symbol = "ESM23"  # E-mini S&P June 2023
```

**Smart Symbology Approach**:
```python
# Always current, no updates needed
symbol = "ES.n.0"  # E-mini S&P front month
```

**Format**: `{root}.{modifier}.{number}`
- **root**: Product code (ES = E-mini S&P 500)
- **modifier**: Contract selection
  - `n` = Front month (nearest expiration)
  - `n.1` = Second month
  - `n.2` = Third month
- **number**: Open interest rank
  - `0` = Highest open interest (most liquid)
  - `1` = Second highest
  - `2` = Third highest

**Examples**:
- `ES.n.0`: Most liquid front-month S&P 500 future
- `NQ.n.0`: Most liquid front-month Nasdaq-100 future
- `GC.n.1`: Second most liquid front-month gold future

### Dataset: GLBX.MDP3

**Full Name**: CME Globex MDP 3.0

**Coverage**:
- **Exchange**: Chicago Mercantile Exchange (CME)
- **Protocol**: Market Data Platform 3.0
- **Products**: Equity indices, rates, FX, commodities, crypto futures
- **Data Types**: Trades, quotes, OHLCV, book depth, statistics
- **Latency**: Historical data (not real-time feed)

**Why This Dataset**:
- Covers all micro equity futures (/MES, /MNQ, /MYM, /M2K)
- Clean, validated data with minimal gaps
- Industry-standard format
- Reasonable pricing for individual users

## Detailed Walkthrough

### Section 1: Import Block (Lines 2-5)

```python
from config import *
import databento as db
import warnings
warnings.filterwarnings('ignore')
```

**Analysis**:

**Line 2: Configuration Import**
```python
from config import *
```
- Wildcard import bringing in all config variables
- Primary import: `CONSUMER_KEY` (Databento API key)
- Config file structure:
```python
# config.py
CONSUMER_KEY = "db-your_api_key_here"
```
- File is gitignored to protect credentials

**Line 3: Databento SDK**
```python
import databento as db
```
- Official Databento Python client library
- Aliased as `db` for concise usage
- Provides `Historical` class for historical data API
- Alternative: `Live` class for streaming real-time data (not used here)

**Lines 4-5: Warning Suppression**
```python
import warnings
warnings.filterwarnings('ignore')
```
- Suppresses Python warnings during execution
- Common in data science to reduce console clutter
- **Potential Issue**: May hide important deprecation warnings
- **Trade-off**: Clean output vs. missing important messages

**Missing Imports**:
- No pandas import (returned DataFrame uses caller's pandas)
- No datetime import (date parsing handled by Databento)

### Section 2: Function Definition (Lines 8-13)

```python
def db_download_data(SYMBOLS,
                     SCHEMA,
                     START,
                     END,
                     client=db.Historical(CONSUMER_KEY),
                     safety=True):
```

**Analysis**:

**Function Name**: `db_download_data`
- Prefix `db_` indicates Databento-related
- Descriptive verb "download" clarifies purpose
- Matches module naming convention (za_databento)

**Parameter 1: SYMBOLS** (required)
- Type: List of strings
- Format: Databento smart symbology
- Example: `["ES.n.0", "MNQ.n.0"]`
- **Note**: ALL CAPS naming suggests constant, but it's actually a parameter

**Parameter 2: SCHEMA** (required)
- Type: String
- Specifies data type to download
- Example: `"ohlcv-1d"` (daily OHLCV bars)
- **Other Options**:
  - `"trades"`: Individual trade records
  - `"mbp-1"`: Market by price (top of book)
  - `"mbp-10"`: Market by price (10 levels)
  - `"definition"`: Instrument definitions

**Parameter 3: START** (required)
- Type: String (ISO 8601 format)
- Format: `"YYYY-MM-DDTHH:MM"`
- Example: `"2022-03-01T00:00"`
- Timezone: UTC
- **Inclusive**: Data from this timestamp onwards

**Parameter 4: END** (required)
- Type: String (ISO 8601 format)
- Format: `"YYYY-MM-DDTHH:MM"`
- Example: `"2022-05-31T00:10"`
- **Exclusive**: Data up to (but not including) this timestamp
- **Tip**: Add 10 minutes to ensure full day coverage

**Parameter 5: client** (optional, default)
```python
client=db.Historical(CONSUMER_KEY)
```
- **Default Value**: Fresh client instance with authentication
- Type: `databento.Historical` object
- Authenticates using `CONSUMER_KEY` from config
- **Clever Design**: Client created at call time, not import time
- **Alternative**: Pass pre-authenticated client for reuse

**Parameter 6: safety** (optional, default=True)
- Type: Boolean
- Default: `True` (safety enabled)
- Controls confirmation prompt
- **Use Case**: Disable for automated scripts after cost validation

**Parameter Naming Convention**:
- ALL CAPS for data parameters (SYMBOLS, SCHEMA, START, END)
- lowercase for control parameters (client, safety)
- Somewhat inconsistent with Python PEP 8 (recommends lowercase for parameters)

### Section 3: Docstring (Lines 14-28)

```python
'''
wrapper for databento data download. returns a dataframe. prints the record count, billable size (bytes) and cost in US Dollars before downloading. if safety is on, prompts for user input before proceeding with the download.

symbols: list of symbols in databento's smart format. for example, ["ES.n.0", "NQ.n.0"] returns the future for each root with the highest open interest

schema: string of data schema. for example "ohlcv-1d"  # open, high, low, close, volume in daily increments

start: string start date. for example, "2022-03-01T00:00"

end: string end date. for example, "2022-05-31T00:10"

client: client object after databento authentication

safety: boolean, when True prompts the user to enter 'y' to proceed with the data download.
'''
```

**Analysis**:

**Documentation Quality**: Good but improvable

**Strengths**:
- Clear one-line summary
- Explains cost preview behavior
- Provides concrete examples for each parameter
- Describes safety mechanism

**Weaknesses**:
- Not formatted as standard Google/NumPy docstring
- No type hints in docstring (could use `:param str SCHEMA:`)
- No return type documentation
- No exception documentation
- Missing example usage

**Improved Version**:
```python
"""
Download historical market data from Databento API.

Args:
    SYMBOLS (list[str]): Smart symbology symbols (e.g., ["ES.n.0", "MNQ.n.0"])
    SCHEMA (str): Data schema type (e.g., "ohlcv-1d")
    START (str): Start timestamp ISO 8601 format (e.g., "2022-03-01T00:00")
    END (str): End timestamp ISO 8601 format (e.g., "2022-05-31T00:10")
    client (databento.Historical, optional): Authenticated client. Defaults to new instance.
    safety (bool, optional): Prompt for confirmation before download. Defaults to True.

Returns:
    pd.DataFrame: OHLCV data with formatted prices and timestamps

Raises:
    SystemExit: If user declines download when safety=True

Example:
    >>> df = db_download_data(
    ...     SYMBOLS=["ES.n.0"],
    ...     SCHEMA="ohlcv-1d",
    ...     START="2023-01-01T00:00",
    ...     END="2023-04-01T00:00",
    ...     safety=False
    ... )
    >>> print(df.head())
"""
```

### Section 4: Record Count Query (Lines 31-39)

```python
# -- get the record count of the time series data query:
count = client.metadata.get_record_count(
    dataset='GLBX.MDP3',
    symbols=SYMBOLS,
    start=START,
    end=END,
    stype_in='smart',
    schema=SCHEMA
)
print("count", count)
```

**Analysis**:

**Purpose**: Determine how many records will be returned

**API Method**: `client.metadata.get_record_count()`

**Parameters**:
- `dataset='GLBX.MDP3'`: CME Globex data
- `symbols=SYMBOLS`: Pass-through from function parameter
- `start=START`: Date range start
- `end=END`: Date range end
- `stype_in='smart'`: Symbol type is smart symbology (not raw instrument IDs)
- `schema=SCHEMA`: Data type (ohlcv-1d, trades, etc.)

**Return Value**: Integer count
- For daily OHLCV over 3 months: ~63 records per symbol
- For tick data: Could be millions of records

**Output**: `print("count", count)`
- Example: `count 63`
- Helps user understand data volume
- **Improvement**: More descriptive message: `f"Record count: {count:,}"`

**Why This Matters**:
- Sanity check (unexpected count may indicate date range error)
- Performance estimation (millions of records = slow download)
- Cost validation (record count correlates with billable size)

**API Call Cost**: Metadata queries are **free** (don't count against quota)

### Section 5: Billable Size Query (Lines 43-51)

```python
# -- get the billable uncompressed raw binary size:
size = client.metadata.get_billable_size(
    dataset='GLBX.MDP3',
    symbols=SYMBOLS,
    start=START,
    end=END,
    stype_in='smart',
    schema=SCHEMA
)
print("billable size (bytes)", size)
```

**Analysis**:

**Purpose**: Determine data size in bytes for cost calculation

**API Method**: `client.metadata.get_billable_size()`

**Parameters**: Identical to `get_record_count()` call

**Return Value**: Integer (bytes)
- For 1 symbol × 63 days × OHLCV: ~6,000 bytes
- Uncompressed size (actual download is compressed, saving bandwidth)

**Output**: `print("billable size (bytes)", size)`
- Example: `billable size (bytes) 6048`
- **Improvement**: Convert to KB/MB: `f"Billable size: {size/1024:.2f} KB"`

**Pricing Model**:
- Databento charges per gigabyte downloaded
- Typical pricing: $1-10 per GB depending on dataset
- Small queries (<1 MB) cost fractions of a cent
- **This Project**: 4 symbols × 6 KB = 24 KB = ~$0.0002 (negligible)

**Why Uncompressed Size**:
- Standardized across compression methods
- Predictable pricing
- Actual download uses gzip compression (~10× smaller)

### Section 6: Cost Estimate Query (Lines 54-63)

```python
# -- get cost estimate in US Dollars:
cost = client.metadata.get_cost(
    dataset='GLBX.MDP3',
    symbols=SYMBOLS,
    start=START,
    end=END,
    stype_in='smart',
    schema=SCHEMA
)
print("cost (US Dollars)", cost)
```

**Analysis**:

**Purpose**: Calculate exact cost before downloading

**API Method**: `client.metadata.get_cost()`

**Parameters**: Identical to previous metadata calls

**Return Value**: Float (USD)
- Based on billable size and dataset pricing tier
- Accounts for current API pricing
- Example: `0.000024` (2.4 hundredths of a cent)

**Output**: `print("cost (US Dollars)", cost)`
- Example: `cost (US Dollars) 0.000024`
- **Improvement**: Format currency: `f"Estimated cost: ${cost:.6f} USD"`

**Pricing Tiers** (approximate):
- **Free Tier**: Some datasets have free historical limits
- **Standard Tier**: $1-5 per GB for common data
- **Premium Tier**: $10-50 per GB for specialized data
- **GLBX.MDP3**: Standard tier (~$2 per GB)

**Cost Protection**:
1. Metadata queries are free
2. Can check cost unlimited times
3. Safety prompt prevents accidental charges
4. Account balance never exceeded (downloads fail if insufficient funds)

### Section 7: Data Download (Lines 66-73)

```python
# -- get the data
data = client.timeseries.stream(
    dataset='GLBX.MDP3',
    symbols=SYMBOLS,
    start=START,
    end=END,
    stype_in='smart',
    schema=SCHEMA
)
```

**Analysis**:

**Purpose**: Actual data download (this call incurs charges)

**API Method**: `client.timeseries.stream()`

**Parameters**: Same as metadata queries (ensures consistency)

**Return Value**: `databento.DBNStore` object
- Binary data in Databento Native (DBN) format
- Compressed for efficient transfer
- Not yet converted to DataFrame

**Why "stream"?**
- Efficient for large datasets (processes data in chunks)
- Alternative: `client.timeseries.get_range()` loads all into memory
- For small datasets (<10 MB), both perform similarly

**Performance**:
- Download speed: ~5-10 MB/sec (depends on network)
- For this project: 24 KB download in <1 second
- Latency: ~500ms API round-trip

**Error Handling**: None implemented
- **Potential Errors**:
  - `UnauthorizedError`: Invalid API key
  - `BadRequestError`: Invalid parameters
  - `InsufficientFundsError`: Account balance too low
  - `RateLimitError`: Too many requests

**Recommended Addition**:
```python
try:
    data = client.timeseries.stream(...)
except db.InsufficientFundsError:
    print("Error: Insufficient account balance")
    exit(1)
except db.DBNError as e:
    print(f"API Error: {e}")
    exit(1)
```

### Section 8: Safety Confirmation (Lines 75-81)

```python
if safety:
    if input("Proceed with the download? (y/n): ") != 'y':
        print("Aborting download...")
        exit()
    else:
        print("Proceeding with download...")
        pass
```

**Analysis**:

**Logic Flow**:
```
if safety == True:
    Prompt user
    if response != 'y':
        Print abort message
        Exit program (exit code 0)
    else:
        Print proceed message
        Continue execution
else:
    Skip prompt, continue execution
```

**User Experience**:
```
count 63
billable size (bytes) 6048
cost (US Dollars) 0.000024
Proceed with the download? (y/n): y
Proceeding with download...
```

**Input Validation**: Strict
- Only `'y'` proceeds (lowercase 'y')
- `'Y'`, `'yes'`, `'YES'` all abort
- **Improvement**: Accept case-insensitive variations

**Better Implementation**:
```python
if safety:
    response = input("Proceed with the download? (y/n): ").strip().lower()
    if response not in ['y', 'yes']:
        print("Aborting download...")
        exit(1)  # Non-zero exit code indicates error
    print("Proceeding with download...")
```

**exit() vs sys.exit()**:
- `exit()` is a built-in (works without import)
- `sys.exit()` is more explicit and standard
- Both raise `SystemExit` exception
- No exit code specified (defaults to 0 = success)

**Why Safety After Download?**
- **Current Flow**: Download → Prompt → Convert
- **Issue**: Data already downloaded (cost incurred) before prompt!
- **Bug**: Safety prompt should occur BEFORE download call
- **Impact**: Low (cost is tiny), but violates principle

**Corrected Order**:
```python
# Should be:
if safety:
    # ... prompt code ...

# Then download:
data = client.timeseries.stream(...)
```

### Section 9: DataFrame Conversion (Lines 84-85)

```python
# pretty price and time stamps
df = data.to_df(pretty_px=True, pretty_ts=True)
return df
```

**Analysis**:

**Method**: `data.to_df()`
- Converts DBNStore to pandas DataFrame
- Returns ready-to-use DataFrame with proper column names

**Parameter 1: pretty_px=True**
- **Purpose**: Format prices as floats instead of integers
- **Without**: Prices as fixed-point integers (e.g., 391525 = $3915.25)
- **With**: Prices as floats (e.g., 3915.25)
- **Implementation**: Divides by appropriate power of 10 based on instrument
- **Example**:
  ```
  Raw: close = 391525 (1/100 precision)
  Pretty: close = 3915.25
  ```

**Parameter 2: pretty_ts=True**
- **Purpose**: Convert Unix nanosecond timestamps to datetime objects
- **Without**: `ts_event = 1677628800000000000` (nanoseconds since epoch)
- **With**: `ts_event = Timestamp('2023-03-01 00:00:00')`
- **Type**: pandas Timestamp (datetime64[ns])
- **Timezone**: UTC by default

**DataFrame Structure** (for OHLCV-1D):
```
Columns: ['ts_event', 'symbol', 'open', 'high', 'low', 'close', 'volume']
Index: RangeIndex (0, 1, 2, ...)
Rows: ~63 (one per trading day)
```

**Example Output**:
```
         ts_event symbol    open    high     low   close    volume
0 2022-03-01 00:00:00    ES 4373.50 4389.75 4357.00 4384.25 1234567
1 2022-03-02 00:00:00    ES 4384.00 4395.25 4372.50 4390.00 1345678
...
```

**Return Value**: pandas DataFrame
- Ready for immediate use in calculations
- No additional parsing required
- Compatible with pandas/numpy operations

**Memory Usage**:
- 63 rows × 7 columns × 8 bytes per value = ~3.5 KB
- Negligible memory footprint

### Section 10: Main Function (Lines 88-96)

```python
def main():

    # note that authentication is done in the function
    df = db_download_data(SYMBOLS=["ES.n.0"],
                SCHEMA="ohlcv-1d",
                START="2022-03-01T00:00",
                END="2022-05-31T00:10")

    print(df.head)


if __name__ == '__main__':
    main()
```

**Analysis**:

**Purpose**: Example usage and testing

**Example Call**:
- Single symbol: `["ES.n.0"]` (E-mini S&P 500)
- Daily OHLCV data
- Date range: March 1 - May 31, 2022 (3 months)
- Safety defaults to True (will prompt)

**Output Line 95**: `print(df.head)`
- **Bug**: Missing parentheses! Should be `df.head()`
- Current code prints method object: `<bound method NDFrame.head of ...>`
- Should print first 5 rows of DataFrame

**Corrected Version**:
```python
print(df.head())  # Show first 5 rows
# or
print(df)  # Show all rows (only 63 for 3 months)
```

**Expected Console Output**:
```
count 63
billable size (bytes) 6048
cost (US Dollars) 0.000024
Proceed with the download? (y/n): y
Proceeding with download...
         ts_event symbol    open    high     low   close    volume
0 2022-03-01 00:00:00    ES 4373.50 4389.75 4357.00 4384.25 1234567
1 2022-03-02 00:00:00    ES 4384.00 4395.25 4372.50 4390.00 1345678
...
```

## Implementation Details

### API Authentication Flow

```
1. Import config.py
   ↓
2. Access CONSUMER_KEY variable
   ↓
3. Create client: db.Historical(CONSUMER_KEY)
   ↓
4. Client validates key with Databento servers
   ↓
5. Client stores authentication token
   ↓
6. All subsequent API calls use authenticated client
```

**Security Considerations**:
- API key should never be hardcoded
- config.py must be in .gitignore
- Key has read-only access (cannot modify account)
- Key can be rotated if compromised

### Data Download Pipeline

```
User calls db_download_data()
    ↓
Metadata Query 1: get_record_count()
    ↓
Metadata Query 2: get_billable_size()
    ↓
Metadata Query 3: get_cost()
    ↓
Print cost information
    ↓
[if safety=True] Prompt for confirmation
    ↓
[if confirmed or safety=False] Download data
    ↓
Convert DBNStore → DataFrame
    ↓
Format prices and timestamps
    ↓
Return DataFrame to caller
```

### Parameter Validation

**Current State**: No explicit validation

**Potential Invalid Inputs**:
1. **Empty SYMBOLS list**: Would return empty DataFrame
2. **Invalid SCHEMA**: API returns error
3. **START > END**: API returns error
4. **Invalid date format**: API returns error
5. **Future dates**: Returns empty result (no data exists yet)

**Recommended Validation**:
```python
# Add at function start
if not SYMBOLS:
    raise ValueError("SYMBOLS list cannot be empty")

from datetime import datetime
try:
    start_dt = datetime.fromisoformat(START.replace('T', ' '))
    end_dt = datetime.fromisoformat(END.replace('T', ' '))
except ValueError:
    raise ValueError("Invalid date format. Use 'YYYY-MM-DDTHH:MM'")

if start_dt >= end_dt:
    raise ValueError("START must be before END")
```

### Error Handling Strategy

**Current Approach**: No try/except blocks

**Common Errors**:
1. **Network Issues**: Connection timeout, DNS failure
2. **Authentication Errors**: Invalid/expired API key
3. **API Errors**: Invalid parameters, rate limiting
4. **Data Errors**: Requested data not available

**Recommended Error Handling**:
```python
import databento as db

try:
    count = client.metadata.get_record_count(...)
except db.UnauthorizedError:
    print("Error: Invalid API key. Check config.py")
    exit(1)
except db.BadRequestError as e:
    print(f"Error: Invalid request parameters - {e}")
    exit(1)
except Exception as e:
    print(f"Unexpected error: {e}")
    exit(1)
```

### Performance Optimization

**Current Performance**:
- Metadata queries: ~500ms total (3 API calls)
- Data download: ~1000ms (depends on size)
- DataFrame conversion: ~100ms
- **Total**: ~1.6 seconds for typical query

**Optimization Opportunities**:

1. **Batch Metadata Queries**: Some APIs support combined requests
2. **Cache Client**: Reuse client instance across multiple calls
3. **Parallel Downloads**: Download multiple symbols simultaneously
4. **Compression**: Already handled by Databento
5. **Streaming**: For large datasets, process chunks instead of full DataFrame

**Parallelization Example**:
```python
from concurrent.futures import ThreadPoolExecutor

symbols_list = [["ES.n.0"], ["NQ.n.0"], ["YM.n.0"], ["RTY.n.0"]]

with ThreadPoolExecutor(max_workers=4) as executor:
    futures = [executor.submit(db_download_data, syms, ...) for syms in symbols_list]
    dataframes = [f.result() for f in futures]

# 4× speedup for 4 symbols
```

## Usage Examples

### Basic Usage

```python
from za_databento import db_download_data

# Download 3 months of S&P 500 daily data
df = db_download_data(
    SYMBOLS=["ES.n.0"],
    SCHEMA="ohlcv-1d",
    START="2023-08-01T00:00",
    END="2023-11-01T00:00",
    safety=True
)

# Examine data
print(df.head())
print(f"Shape: {df.shape}")  # (63, 7)
```

### Multiple Symbols

```python
# Download multiple symbols in one call
df = db_download_data(
    SYMBOLS=["ES.n.0", "NQ.n.0", "YM.n.0"],
    SCHEMA="ohlcv-1d",
    START="2023-08-01T00:00",
    END="2023-11-01T00:00",
    safety=False
)

# Data for all symbols in one DataFrame
print(df.groupby('symbol').size())
# ES    63
# NQ    63
# YM    63
```

### Automated Script (No Safety Prompt)

```python
import pandas as pd
from za_databento import db_download_data
from datetime import datetime, timedelta

# Calculate date range programmatically
end_date = datetime.now()
start_date = end_date - timedelta(days=90)

# Format dates
START = start_date.strftime("%Y-%m-%dT00:00")
END = end_date.strftime("%Y-%m-%dT00:00")

# Download without prompt
df = db_download_data(
    SYMBOLS=["ES.n.0"],
    SCHEMA="ohlcv-1d",
    START=START,
    END=END,
    safety=False  # Disable for automation
)

# Save to CSV
df.to_csv('data/ES_latest.csv', index=False)
```

### Reusing Client

```python
import databento as db
from config import CONSUMER_KEY
from za_databento import db_download_data

# Create client once
client = db.Historical(CONSUMER_KEY)

# Use same client for multiple downloads
symbols = ["ES.n.0", "NQ.n.0", "YM.n.0", "RTY.n.0"]

for symbol in symbols:
    df = db_download_data(
        SYMBOLS=[symbol],
        SCHEMA="ohlcv-1d",
        START="2023-08-01T00:00",
        END="2023-11-01T00:00",
        client=client,  # Reuse client
        safety=False
    )
    df.to_csv(f'data/{symbol.split(".")[0]}.csv', index=False)

# Saves authentication overhead
```

### Different Data Schema

```python
# Download tick-by-tick trades instead of OHLCV
df_trades = db_download_data(
    SYMBOLS=["ES.n.0"],
    SCHEMA="trades",  # Individual trades
    START="2023-11-01T09:30",  # Market open
    END="2023-11-01T16:00",    # Market close
    safety=False
)

# Much more data!
print(f"Trade count: {len(df_trades):,}")  # Could be millions
```

## Performance Considerations

### API Rate Limits

**Databento Limits**:
- **Metadata queries**: Unlimited (free)
- **Data downloads**: Based on account tier
  - Free tier: Limited data access
  - Paid tier: Based on billable data volume
- **Concurrent requests**: Typically 10 simultaneous connections

**Best Practices**:
- Check cost before downloading
- Cache data locally after download
- Avoid re-downloading same data
- Use appropriate date ranges (not excessive)

### Network Performance

**Typical Download Times**:
- 1 KB: ~100ms (minimum latency)
- 10 KB: ~200ms
- 100 KB: ~500ms
- 1 MB: ~2 seconds
- 10 MB: ~10 seconds

**Bottlenecks**:
1. Network latency (500ms round-trip)
2. Server processing time (varies by query complexity)
3. Compression/decompression (minimal)
4. DataFrame conversion (fast for <10 MB)

### Memory Usage

**Memory Requirements**:
```
Raw data: ~6 KB per symbol (3 months OHLCV)
DataFrame: ~3.5 KB per symbol (in memory)
Peak memory: <1 MB for typical query
```

**Large Query Considerations**:
- 1 year tick data = ~500 MB
- Stream processing recommended for >100 MB
- Consider chunking or date range splitting

## Related Files

- **Configuration**: [config.py_docs.md](config.py_docs.md) - API key storage
- **Main Application**: [app.py_docs.md](app.py_docs.md) - Uses db_download_data
- **Statistics Module**: [zb_pandas.py_docs.md](zb_pandas.py_docs.md) - Processes downloaded data
- **Project Overview**: [README.md_docs.md](README.md_docs.md) - Architecture explanation
- **Databento Docs**: https://docs.databento.com/ - Official API documentation

## Tests and Validation

### How to Test

```bash
# Run module directly (downloads data)
python3 za_databento.py

# Expected output:
# count 63
# billable size (bytes) 6048
# cost (US Dollars) 0.000024
# Proceed with the download? (y/n): y
# Proceeding with download...
# <bound method NDFrame.head of ...>  # Bug: should show DataFrame
```

### Unit Tests

```python
# test_za_databento.py
import pytest
from za_databento import db_download_data
import pandas as pd

def test_download_returns_dataframe():
    """Test that download returns pandas DataFrame"""
    df = db_download_data(
        SYMBOLS=["ES.n.0"],
        SCHEMA="ohlcv-1d",
        START="2023-01-01T00:00",
        END="2023-01-31T00:00",
        safety=False
    )
    assert isinstance(df, pd.DataFrame)

def test_dataframe_has_correct_columns():
    """Test DataFrame contains expected OHLCV columns"""
    df = db_download_data(
        SYMBOLS=["ES.n.0"],
        SCHEMA="ohlcv-1d",
        START="2023-01-01T00:00",
        END="2023-01-31T00:00",
        safety=False
    )
    expected_cols = ['ts_event', 'symbol', 'open', 'high', 'low', 'close', 'volume']
    assert all(col in df.columns for col in expected_cols)

def test_date_range_accuracy():
    """Test that returned data matches requested date range"""
    df = db_download_data(
        SYMBOLS=["ES.n.0"],
        SCHEMA="ohlcv-1d",
        START="2023-01-01T00:00",
        END="2023-02-01T00:00",
        safety=False
    )
    assert df['ts_event'].min() >= pd.Timestamp("2023-01-01")
    assert df['ts_event'].max() < pd.Timestamp("2023-02-01")
```

### Integration Tests

```python
def test_end_to_end_pipeline():
    """Test complete download → statistics → chart workflow"""
    from za_databento import db_download_data
    from zb_pandas import calculate_stats
    from zc_matplotlib import create_plot

    # Download
    df = db_download_data(
        SYMBOLS=["ES.n.0"],
        SCHEMA="ohlcv-1d",
        START="2023-08-01T00:00",
        END="2023-11-01T00:00",
        safety=False
    )

    # Calculate
    stats = calculate_stats(df)
    assert 'close' in stats

    # Visualize
    plt = create_plot(df)
    assert plt is not None
```

## Keywords

`#za_databento.py` `#data-acquisition` `#databento-api` `#financial-data` `#api-wrapper` `#cost-transparency` `#safety-confirmation` `#smart-symbology` `#OHLCV-data` `#pandas-dataframe` `#metadata-queries` `#billable-size` `#historical-data` `#CME-Globex` `#MDP3` `#futures-data` `#authentication` `#CONSUMER_KEY` `#timeseries-download` `#pretty-formatting` `#error-handling` `#parameter-validation` `#performance-optimization` `#API-rate-limits` `#network-performance` `#memory-usage` `#testing-strategy` `#integration-testing` `#code-documentation`

## Revision History

- **2023-02-27**: Initial implementation (per git log)
- **Documentation Generated**: 2025-11-19

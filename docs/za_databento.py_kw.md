# Keyword Index: za_databento.py

## A

### API Authentication
**Description**: Process of validating credentials with Databento servers using CONSUMER_KEY
**Context**: Client initialized with db.Historical(CONSUMER_KEY), validates key and stores authentication token
**Links**: [za_databento.py_docs.md#api-authentication-flow](za_databento.py_docs.md#api-authentication-flow)

### API Key
**Description**: Secret credential for accessing Databento API services
**Context**: Stored as CONSUMER_KEY in config.py, used for client authentication
**Links**: [za_databento.py_docs.md#configuration-import](za_databento.py_docs.md#configuration-import)

### API Rate Limits
**Description**: Restrictions on number and frequency of API calls
**Context**: Metadata queries unlimited, data downloads based on account tier
**Links**: [za_databento.py_docs.md#api-rate-limits](za_databento.py_docs.md#api-rate-limits)

## B

### Billable Size
**Description**: Uncompressed data size in bytes used for cost calculation
**Context**: Retrieved via get_billable_size() metadata query, determines download cost
**Links**: [za_databento.py_docs.md#billable-size-query](za_databento.py_docs.md#billable-size-query)

## C

### client parameter
**Description**: Databento Historical API client object with authentication
**Context**: Default value db.Historical(CONSUMER_KEY) creates new authenticated client
**Links**: [za_databento.py_docs.md#parameter-5-client](za_databento.py_docs.md#parameter-5-client)

### CME Globex
**Description**: Chicago Mercantile Exchange electronic trading platform
**Context**: Data source (GLBX.MDP3 dataset) covering equity indices, rates, FX, commodities
**Links**: [za_databento.py_docs.md#dataset-glbxmdp3](za_databento.py_docs.md#dataset-glbxmdp3)

### config.py
**Description**: Configuration file storing API credentials and constants
**Context**: Imported with wildcard to access CONSUMER_KEY variable
**Links**: [za_databento.py_docs.md#configuration-import](za_databento.py_docs.md#configuration-import)

### CONSUMER_KEY
**Description**: Databento API authentication key from config file
**Context**: Used in db.Historical(CONSUMER_KEY) for client initialization
**Links**: [za_databento.py_docs.md#configuration-import](za_databento.py_docs.md#configuration-import)

### Cost Estimate
**Description**: Calculated price in USD for data download
**Context**: Retrieved via get_cost() metadata query before actual download
**Links**: [za_databento.py_docs.md#cost-estimate-query](za_databento.py_docs.md#cost-estimate-query)

### Cost Transparency
**Description**: Design principle showing record count, size, and cost before download
**Context**: Three metadata queries (count, size, cost) printed to console for user review
**Links**: [za_databento.py_docs.md#purpose-and-context](za_databento.py_docs.md#purpose-and-context)

## D

### Databento
**Description**: Professional-grade financial data API provider
**Context**: Primary data source offering institutional-quality market data with Python SDK
**Links**: [za_databento.py_docs.md#databento-overview](za_databento.py_docs.md#databento-overview)

### databento.Historical
**Description**: Databento SDK class for accessing historical market data
**Context**: Instantiated as db.Historical(CONSUMER_KEY) for API client
**Links**: [za_databento.py_docs.md#databento-sdk](za_databento.py_docs.md#databento-sdk)

### dataset parameter
**Description**: Databento dataset identifier for data source
**Context**: Set to 'GLBX.MDP3' (CME Globex MDP 3.0) for all queries
**Links**: [za_databento.py_docs.md#dataset-glbxmdp3](za_databento.py_docs.md#dataset-glbxmdp3)

### db_download_data()
**Description**: Main function wrapping Databento API for data downloads
**Context**: Takes symbols, schema, dates; returns formatted pandas DataFrame
**Links**: [za_databento.py_docs.md#function-definition](za_databento.py_docs.md#function-definition)

### DBNStore
**Description**: Databento Native binary data format object
**Context**: Returned by timeseries.stream(), converted to DataFrame via to_df()
**Links**: [za_databento.py_docs.md#data-download](za_databento.py_docs.md#data-download)

### Docstring
**Description**: Multi-line string documenting function purpose and parameters
**Context**: Explains db_download_data behavior, parameters, and examples
**Links**: [za_databento.py_docs.md#docstring](za_databento.py_docs.md#docstring)

### Download Pipeline
**Description**: Sequential process from metadata queries to DataFrame return
**Context**: Metadata → Safety check → Download → Format → Return
**Links**: [za_databento.py_docs.md#data-download-pipeline](za_databento.py_docs.md#data-download-pipeline)

## E

### END parameter
**Description**: End timestamp for data query in ISO 8601 format
**Context**: String format "YYYY-MM-DDTHH:MM", exclusive endpoint of date range
**Links**: [za_databento.py_docs.md#parameter-4-end](za_databento.py_docs.md#parameter-4-end)

### Error Handling
**Description**: Strategy for managing API failures and invalid inputs
**Context**: Currently minimal; could catch UnauthorizedError, BadRequestError, etc.
**Links**: [za_databento.py_docs.md#error-handling-strategy](za_databento.py_docs.md#error-handling-strategy)

### exit()
**Description**: Built-in function to terminate program execution
**Context**: Called when user declines download (safety prompt)
**Links**: [za_databento.py_docs.md#user-experience](za_databento.py_docs.md#user-experience)

## F

### Front Month
**Description**: Futures contract with nearest expiration date
**Context**: Smart symbology modifier 'n' selects front month (e.g., ES.n.0)
**Links**: [za_databento.py_docs.md#smart-symbology](za_databento.py_docs.md#smart-symbology)

## G

### get_billable_size()
**Description**: Metadata method returning uncompressed data size in bytes
**Context**: Free API call to preview download cost
**Links**: [za_databento.py_docs.md#billable-size-query](za_databento.py_docs.md#billable-size-query)

### get_cost()
**Description**: Metadata method returning estimated cost in USD
**Context**: Free API call calculating price based on billable size and dataset tier
**Links**: [za_databento.py_docs.md#cost-estimate-query](za_databento.py_docs.md#cost-estimate-query)

### get_record_count()
**Description**: Metadata method returning number of records to be downloaded
**Context**: Free API call for sanity checking data volume
**Links**: [za_databento.py_docs.md#record-count-query](za_databento.py_docs.md#record-count-query)

### GLBX.MDP3
**Description**: CME Globex Market Data Platform 3.0 dataset identifier
**Context**: Dataset covering futures, options, and cash products from CME Group
**Links**: [za_databento.py_docs.md#dataset-glbxmdp3](za_databento.py_docs.md#dataset-glbxmdp3)

## H

### Historical Data
**Description**: Past market data as opposed to real-time streaming
**Context**: Retrieved via db.Historical client class for backtesting and analysis
**Links**: [za_databento.py_docs.md#databento-overview](za_databento.py_docs.md#databento-overview)

## I

### input()
**Description**: Built-in Python function for user console input
**Context**: Used in safety prompt: "Proceed with the download? (y/n):"
**Links**: [za_databento.py_docs.md#user-experience](za_databento.py_docs.md#user-experience)

### ISO 8601
**Description**: International date/time format standard
**Context**: Required format for START and END parameters: "YYYY-MM-DDTHH:MM"
**Links**: [za_databento.py_docs.md#parameter-3-start](za_databento.py_docs.md#parameter-3-start)

## M

### main()
**Description**: Example function demonstrating module usage
**Context**: Downloads ES.n.0 data for March-May 2022, has bug in print statement
**Links**: [za_databento.py_docs.md#main-function](za_databento.py_docs.md#main-function)

### Metadata Queries
**Description**: Free API calls to preview data characteristics before download
**Context**: Three queries: record count, billable size, cost estimate
**Links**: [za_databento.py_docs.md#data-download-pipeline](za_databento.py_docs.md#data-download-pipeline)

## N

### Network Performance
**Description**: Download speed and latency characteristics
**Context**: Typical 500ms latency, 5-10 MB/sec transfer rate
**Links**: [za_databento.py_docs.md#network-performance](za_databento.py_docs.md#network-performance)

## O

### OHLCV
**Description**: Open, High, Low, Close, Volume - standard financial data format
**Context**: Schema "ohlcv-1d" retrieves daily bar data with these five values
**Links**: [za_databento.py_docs.md#parameter-2-schema](za_databento.py_docs.md#parameter-2-schema)

### Open Interest
**Description**: Number of outstanding futures contracts
**Context**: Smart symbology number '.0' selects highest open interest (most liquid)
**Links**: [za_databento.py_docs.md#smart-symbology](za_databento.py_docs.md#smart-symbology)

## P

### pandas DataFrame
**Description**: Two-dimensional labeled data structure returned by function
**Context**: Result of to_df() conversion with formatted prices and timestamps
**Links**: [za_databento.py_docs.md#dataframe-conversion](za_databento.py_docs.md#dataframe-conversion)

### Parameter Validation
**Description**: Checking input values for correctness before processing
**Context**: Currently absent; recommended to validate SYMBOLS, dates, schema
**Links**: [za_databento.py_docs.md#parameter-validation](za_databento.py_docs.md#parameter-validation)

### Performance Optimization
**Description**: Strategies for improving execution speed
**Context**: Parallelization, client reuse, caching, streaming for large datasets
**Links**: [za_databento.py_docs.md#performance-optimization](za_databento.py_docs.md#performance-optimization)

### Pricing Model
**Description**: Databento's pay-per-gigabyte cost structure
**Context**: $1-10 per GB depending on dataset; this project costs ~$0.0002
**Links**: [za_databento.py_docs.md#pricing-model](za_databento.py_docs.md#pricing-model)

### print()
**Description**: Built-in function for console output
**Context**: Displays count, billable size, cost, and confirmation messages
**Links**: [za_databento.py_docs.md#record-count-query](za_databento.py_docs.md#record-count-query)

### pretty_px parameter
**Description**: Boolean flag to format prices as floats instead of integers
**Context**: to_df(pretty_px=True) converts fixed-point integers to decimal prices
**Links**: [za_databento.py_docs.md#parameter-1-pretty_px](za_databento.py_docs.md#parameter-1-pretty_px)

### pretty_ts parameter
**Description**: Boolean flag to convert Unix timestamps to datetime objects
**Context**: to_df(pretty_ts=True) formats nanosecond timestamps as pandas Timestamps
**Links**: [za_databento.py_docs.md#parameter-2-pretty_ts](za_databento.py_docs.md#parameter-2-pretty_ts)

## R

### Record Count
**Description**: Number of data records to be returned by query
**Context**: For 3 months daily data: ~63 records per symbol
**Links**: [za_databento.py_docs.md#record-count-query](za_databento.py_docs.md#record-count-query)

### return df
**Description**: Statement returning formatted DataFrame to caller
**Context**: Final line of db_download_data after all processing complete
**Links**: [za_databento.py_docs.md#dataframe-conversion](za_databento.py_docs.md#dataframe-conversion)

## S

### safety parameter
**Description**: Boolean flag controlling confirmation prompt
**Context**: Default True requires 'y' input before download; False skips prompt
**Links**: [za_databento.py_docs.md#parameter-6-safety](za_databento.py_docs.md#parameter-6-safety)

### Safety Confirmation
**Description**: User prompt preventing accidental expensive downloads
**Context**: Shows cost info, asks "Proceed with the download? (y/n):"
**Links**: [za_databento.py_docs.md#safety-confirmation](za_databento.py_docs.md#safety-confirmation)

### SCHEMA parameter
**Description**: String specifying type of data to download
**Context**: "ohlcv-1d" for daily bars; alternatives include "trades", "mbp-1", etc.
**Links**: [za_databento.py_docs.md#parameter-2-schema](za_databento.py_docs.md#parameter-2-schema)

### Smart Symbology
**Description**: Databento notation for automatic futures contract rolling
**Context**: Format {root}.{modifier}.{number} e.g., "ES.n.0" for front-month S&P 500
**Links**: [za_databento.py_docs.md#smart-symbology](za_databento.py_docs.md#smart-symbology)

### START parameter
**Description**: Start timestamp for data query in ISO 8601 format
**Context**: String format "YYYY-MM-DDTHH:MM", inclusive start of date range
**Links**: [za_databento.py_docs.md#parameter-3-start](za_databento.py_docs.md#parameter-3-start)

### stream()
**Description**: API method for efficient data download
**Context**: timeseries.stream() downloads data in chunks, returns DBNStore
**Links**: [za_databento.py_docs.md#data-download](za_databento.py_docs.md#data-download)

### stype_in parameter
**Description**: Symbol type specification for API queries
**Context**: Set to 'smart' to indicate smart symbology format
**Links**: [za_databento.py_docs.md#record-count-query](za_databento.py_docs.md#record-count-query)

### SYMBOLS parameter
**Description**: List of symbols in Databento smart format
**Context**: e.g., ["ES.n.0", "NQ.n.0"] for S&P 500 and Nasdaq futures
**Links**: [za_databento.py_docs.md#parameter-1-symbols](za_databento.py_docs.md#parameter-1-symbols)

## T

### Testing Strategy
**Description**: Approach for validating function correctness
**Context**: Unit tests for DataFrame structure, integration tests for full pipeline
**Links**: [za_databento.py_docs.md#tests-and-validation](za_databento.py_docs.md#tests-and-validation)

### timeseries.stream()
**Description**: API method downloading historical time series data
**Context**: Returns DBNStore object to be converted to DataFrame
**Links**: [za_databento.py_docs.md#data-download](za_databento.py_docs.md#data-download)

### to_df()
**Description**: Method converting DBNStore to pandas DataFrame
**Context**: Accepts pretty_px and pretty_ts formatting parameters
**Links**: [za_databento.py_docs.md#dataframe-conversion](za_databento.py_docs.md#dataframe-conversion)

## U

### Uncompressed Size
**Description**: Data size before compression, used for standardized billing
**Context**: get_billable_size() returns uncompressed bytes regardless of transfer compression
**Links**: [za_databento.py_docs.md#why-uncompressed-size](za_databento.py_docs.md#why-uncompressed-size)

### UTC Timezone
**Description**: Coordinated Universal Time used for all timestamps
**Context**: START and END in UTC; returned ts_event also UTC
**Links**: [za_databento.py_docs.md#parameter-3-start](za_databento.py_docs.md#parameter-3-start)

## W

### warnings.filterwarnings()
**Description**: Python function to suppress warning messages
**Context**: Set to 'ignore' to reduce console noise during execution
**Links**: [za_databento.py_docs.md#warning-suppression](za_databento.py_docs.md#warning-suppression)

### Wrapper Function
**Description**: Function encapsulating complex API calls with simplified interface
**Context**: db_download_data wraps multiple Databento API methods
**Links**: [za_databento.py_docs.md#purpose-and-context](za_databento.py_docs.md#purpose-and-context)

## Z

### za_databento.py
**Description**: Module file for data acquisition layer
**Context**: First in processing pipeline (za prefix), handles Databento downloads
**Links**: [za_databento.py_docs.md#file-metadata](za_databento.py_docs.md#file-metadata)

---

**Total Unique Keywords**: 75
**Categories**: API Methods (8), Parameters (10), Data Formats (6), Configuration (5), Performance (6), Safety (4), Databento Concepts (12), Python Concepts (8), Data Structures (5), Other (11)

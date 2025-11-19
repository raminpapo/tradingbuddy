# TradingBuddy: Comprehensive Keyword & Terminology Index

*A complete alphabetical reference of over 280 terms, concepts, functions, classes, variables, and trading symbols used throughout the TradingBuddy project. This index serves as a lookup guide for developers, learners, and contributors.*

## Document Overview

This keyword index consolidates terminology from 26 source documentation files covering:

- **Project Architecture**: Modular design patterns, data pipeline flow
- **Core Modules**: za_databento (data), zb_pandas (analysis), zc_matplotlib (viz), zd_fpdf (PDF)
- **Libraries & Dependencies**: pandas, numpy, matplotlib, fpdf2, databento
- **Trading Concepts**: Volatility, standard deviations, futures contracts, indices
- **Data Structures**: DataFrames, OrderedDict, CSV files, financial data formats
- **Testing & Validation**: pytest, fixtures, test coverage, assertions
- **Configuration**: API keys, environment setup, requirements management

## Quick Navigation

[A](#a-section) | [B](#b-section) | [C](#c-section) | [D](#d-section) | [E](#e-section) | [F](#f-section) | [G](#g-section) | [H](#h-section) | [I](#i-section) | [J](#j-section) | [K](#k-section) | [L](#l-section) | [M](#m-section) | [N](#n-section) | [O](#o-section) | [P](#p-section) | [R](#r-section) | [S](#s-section) | [T](#t-section) | [U](#u-section) | [V](#v-section) | [W](#w-section) | [X](#x-section) | [Y](#y-section) | [Z](#z-section) | [Symbols](#symbols-section)

## Keyword Categories Overview

- **Class/Type**: 120 keywords
- **Concept/Term**: 81 keywords
- **Method/Function**: 47 keywords
- **Library/Module**: 17 keywords
- **Trading Symbol**: 7 keywords
- **Data Structure**: 6 keywords
- **Testing**: 2 keywords
- **Error/Exception**: 2 keywords

**Total Keywords**: 282

---


## Symbols {#symbols-section}

### /M2K

**Category**: Trading Symbol

**Definition**: Micro E-mini Russell 2000 futures symbol. Context: Fourth symbol processed, mapped to 'M2K.n.0' in Databento smart symbology

**Sources**: README.md_kw.md, app.py_kw.md

---

### /MES

**Category**: Trading Symbol

**Definition**: Micro E-mini S&P 500 futures symbol. Context: First symbol processed, mapped to 'ES.n.0' in Databento smart symbology

**Sources**: README.md_kw.md, app.py_kw.md

---

### /MNQ

**Category**: Trading Symbol

**Definition**: Micro E-mini Nasdaq-100 futures symbol. Context: Second symbol processed, mapped to 'MNQ.n.0' in Databento smart symbology

**Sources**: README.md_kw.md, app.py_kw.md

---

### /MYM

**Category**: Trading Symbol

**Definition**: Micro E-mini Dow Jones Industrial Average futures symbol. Context: Third symbol processed, mapped to 'MYM.n.0' in Databento smart symbology

**Sources**: README.md_kw.md, app.py_kw.md

---

### 3-Month Period

**Category**: Concept/Term

**Definition**: Time window for historical data analysis. Context: Balances statistical significance with API cost and recency

**Sources**: README.md_kw.md

---

### ==

**Category**: Concept/Term

**Definition**: Exact version specification operator in requirements.txt. Context: Ensures reproducible builds by pinning exact package versions

**Sources**: requirements.txt_kw.md

---

### @ file://

**Category**: Trading Symbol

**Definition**: Local file path specification in requirements.txt. Context: Indicates packages installed from local wheel files (macOS system Python)

**Sources**: requirements.txt_kw.md

---

### __init__()

**Category**: Method/Function

**Definition**: Constructor configuring PDF with landscape orientation and zero margins. Context: Calls super().__init__(), add_page(), set_margin(0)

**Sources**: zd_fpdf.py_kw.md

---


## A {#a-section}

### add_page()

**Category**: Method/Function

**Definition**: FPDF method creating new page in PDF document. Context: Called in __init__() to create initial page automatically

**Sources**: zd_fpdf.py_kw.md

---

### aiohttp

**Category**: Concept/Term

**Definition**: Asynchronous HTTP client/server framework for asyncio. Context: Dependency for databento package for async API operations

**Sources**: requirements.txt_kw.md

---

### all_stats

**Category**: Concept/Term

**Definition**: Dictionary storing calculated statistics for all symbols in the pipeline. Context: Initialized as empty dict, populated during symbol processing loop, accessed during PDF generation

**Sources**: app.py_kw.md

---

### altgraph

**Category**: Concept/Term

**Definition**: Graph manipulation library (macOS system package). Context: Dependency for macOS application bundling tools

**Sources**: requirements.txt_kw.md

---

### Annualized Volatility

**Category**: Class/Type

**Definition**: Standard deviation of returns scaled to one year using √252. Context: Calculated as np.sqrt(252) * np.std(daily_returns), stored as historical_vol

**Sources**: zb_pandas.py_kw.md

---

### API

**Category**: Class/Type

**Definition**: Application Programming Interface used to fetch financial data from Databento. Context: The project uses the Databento API to download OHLCV (Open, High, Low, Close, Volume) data for futures contracts

**Sources**: README.md_kw.md

---

### API Authentication

**Category**: Class/Type

**Definition**: Process of validating credentials with Databento servers using CONSUMER_KEY. Context: Client initialized with db.Historical(CONSUMER_KEY), validates key and stores authentication token

**Sources**: za_databento.py_kw.md

---

### API Key

**Category**: Class/Type

**Definition**: Secret credential for accessing Databento API services. Context: Stored as CONSUMER_KEY in config.py, used for client authentication

**Sources**: za_databento.py_kw.md

---

### API Rate Limits

**Category**: Class/Type

**Definition**: Restrictions on number and frequency of API calls. Context: Metadata queries unlimited, data downloads based on account tier

**Sources**: za_databento.py_kw.md

---

### app.pdf

**Category**: Concept/Term

**Definition**: Output filename for the generated PDF report from modular version. Context: Saved to static/app.pdf, distinguishes from project_app.pdf (monolithic version)

**Sources**: app.py_kw.md

---

### app.py

**Category**: Concept/Term

**Definition**: Main application file containing orchestration logic for the modular version of TradingBuddy. Context: Imports functions from za_databento, zb_pandas, zc_matplotlib, and zd_fpdf modules

**Sources**: README.md_kw.md, app.py_kw.md

---

### Arial Font

**Category**: Class/Type

**Definition**: Font family used throughout PDF report (Bold, Italic, Regular variants). Context: Applied to title (22pt Bold), date (12pt), subheader (18pt Italic), footer (6pt Italic), explainers (10pt Italic)

**Sources**: app.py_kw.md, zc_matplotlib.py_kw.md, zd_fpdf.py_kw.md

---

### Asset Classes

**Category**: Class/Type

**Definition**: Five major categories of financial instruments: equities, interest rates, cryptos, foreign exchange, and commodities. Context: TradingBuddy's roadmap includes expanding support to all five asset classes

**Sources**: README.md_kw.md

---

### attrs

**Category**: Concept/Term

**Definition**: Classes without boilerplate library. Context: Dependency for pytest testing framework

**Sources**: requirements.txt_kw.md

---

### auto_page_break

**Category**: Concept/Term

**Definition**: PDF setting to control automatic pagination when content exceeds page bounds. Context: Disabled via set_auto_page_break(auto=False) for precise single-page layout control

**Sources**: app.py_kw.md

---

### AWS

**Category**: Class/Type

**Definition**: Amazon Web Services - cloud platform mentioned as potential PDF hosting solution. Context: Future feature consideration for hosting generated PDF reports

**Sources**: README.md_kw.md

---

### axhline()

**Category**: Method/Function

**Definition**: Matplotlib method drawing horizontal line across plot. Context: Creates zero reference line at y=0 with dashed gray styling

**Sources**: zc_matplotlib.py_kw.md

---


## B {#b-section}

### bbox_inches

**Category**: Concept/Term

**Definition**: Matplotlib savefig parameter controlling bounding box around saved image. Context: Set to 'tight' to remove excess whitespace from generated charts

**Sources**: app.py_kw.md

---

### Billable Size

**Category**: Class/Type

**Definition**: Amount of data in bytes that incurs API charges from Databento. Context: Mentioned in commented download code, used to preview costs before downloading

**Sources**: README.md_kw.md, app.py_kw.md, za_databento.py_kw.md

---

### Brand Colors

**Category**: Class/Type

**Definition**: Standardized color palette for visual consistency. Context: Light blue RGB(83,167,219) for circles, gray RGB(112,112,112) for lines

**Sources**: zd_fpdf.py_kw.md

---


## C {#c-section}

### calculate_stats

**Category**: Concept/Term

**Definition**: Function from zb_pandas module that computes 18 statistical metrics from DataFrame. Context: Returns OrderedDict with close, high, low, return, standard deviations, and expected ranges

**Sources**: app.py_kw.md

---

### calculate_stats()

**Category**: Method/Function

**Definition**: Main function computing 18 financial statistics from OHLCV DataFrame. Context: Returns OrderedDict with price metrics, volatility, and expected ranges

**Sources**: zb_pandas.py_kw.md

---

### cell()

**Category**: Method/Function

**Definition**: FPDF method for adding single-line text with specific width and height. Context: Used for header ("Trading Buddy"), date, and subheader ("Equity Markets")

**Sources**: app.py_kw.md, zd_fpdf.py_kw.md

---

### certifi

**Category**: Concept/Term

**Definition**: Mozilla's CA bundle for SSL/TLS verification. Context: Ensures secure HTTPS connections to Databento API

**Sources**: requirements.txt_kw.md

---

### cffi

**Category**: Concept/Term

**Definition**: C Foreign Function Interface for Python. Context: Dependency for cryptography package (C bindings)

**Sources**: requirements.txt_kw.md

---

### circle()

**Category**: Method/Function

**Definition**: FPDF method drawing circular shape. Context: Called with style='F' for filled circles, used for symbols and markers

**Sources**: zd_fpdf.py_kw.md

---

### client parameter

**Category**: Concept/Term

**Definition**: Databento Historical API client object with authentication. Context: Default value db.Historical(CONSUMER_KEY) creates new authenticated client

**Sources**: za_databento.py_kw.md

---

### close price

**Category**: Concept/Term

**Definition**: Most recent closing price from 3-month data window. Context: Accessed as all_stats[symbol]['close'], displayed on high-low-close visual

**Sources**: app.py_kw.md, zb_pandas.py_kw.md

---

### close price marker

**Category**: Concept/Term

**Definition**: Small blue circle indicating current price on high-low line. Context: Positioned proportionally using mathematical mapping formula

**Sources**: zd_fpdf.py_kw.md

---

### CME Globex

**Category**: Class/Type

**Definition**: Chicago Mercantile Exchange electronic trading platform. Context: Data source (GLBX.MDP3 dataset) covering equity indices, rates, FX, commodities

**Sources**: za_databento.py_kw.md

---

### Color Management

**Category**: Class/Type

**Definition**: System for setting stroke, fill, and text colors. Context: set_draw_color(), set_fill_color(), set_text_color() methods

**Sources**: zd_fpdf.py_kw.md

---

### Color Palette

**Category**: Class/Type

**Definition**: Standardized colors for visual consistency. Context: Light blue #53a7db for data, medium gray #707070 for reference elements

**Sources**: zc_matplotlib.py_kw.md

---

### Confidence Intervals

**Category**: Class/Type

**Definition**: Statistical ranges with specified probability levels. Context: 1σ=68%, 2σ=95%, 3σ=99.7% based on normal distribution

**Sources**: zb_pandas.py_kw.md

---

### config.py

**Category**: Concept/Term

**Definition**: Configuration file containing API keys and constants (gitignored for security). Context: Imported by modules to access CONSUMER_KEY for Databento authentication

**Sources**: README.md_kw.md, app.py_kw.md, za_databento.py_kw.md

---

### CONSUMER_KEY

**Category**: Class/Type

**Definition**: Databento API authentication key from config file. Context: Used in db.Historical(CONSUMER_KEY) for client initialization

**Sources**: app.py_kw.md, za_databento.py_kw.md

---

### Coordinate System

**Category**: Class/Type

**Definition**: PDF positioning uses millimeters with origin at top-left corner. Context: X increases right, Y increases down; landscape A4 = 297mm × 210mm

**Sources**: app.py_kw.md, zd_fpdf.py_kw.md

---

### Cost Estimate

**Category**: Class/Type

**Definition**: Calculated price in USD for data download. Context: Retrieved via get_cost() metadata query before actual download

**Sources**: za_databento.py_kw.md

---

### Cost Transparency

**Category**: Class/Type

**Definition**: Design principle showing record count, size, and cost before download. Context: Three metadata queries (count, size, cost) printed to console for user review

**Sources**: za_databento.py_kw.md

---

### create_plot

**Category**: Concept/Term

**Definition**: Function from zc_matplotlib module generating cumulative return time series chart. Context: Returns pyplot object that is saved as PNG with transparent background

**Sources**: app.py_kw.md

---

### create_plot()

**Category**: Method/Function

**Definition**: Main function generating cumulative return time series chart. Context: Takes DataFrame, returns pyplot module with configured chart

**Sources**: zc_matplotlib.py_kw.md

---

### cryptography

**Category**: Concept/Term

**Definition**: Cryptographic recipes and primitives library. Context: SSL/TLS support for secure API connections

**Sources**: requirements.txt_kw.md

---

### CS50P

**Category**: Class/Type

**Definition**: CS50's Introduction to Programming with Python - the course for which this project was created. Context: Final project submission with specific requirement for single-file implementation

**Sources**: README.md_kw.md

---

### CSV

**Category**: Class/Type

**Definition**: Comma-Separated Values file format used to store downloaded market data. Context: Data saved to static/*.csv files for offline processing

**Sources**: README.md_kw.md

---

### CSV Files

**Category**: Class/Type

**Definition**: Comma-separated value files storing downloaded OHLCV data. Context: Read from static/{symbol}.csv, previously downloaded from Databento API

**Sources**: app.py_kw.md

---

### Cumulative Returns

**Category**: Class/Type

**Definition**: Running total of percentage change from initial price. Context: Calculated as ((close - first_close) / first_close) × 100

**Sources**: zc_matplotlib.py_kw.md

---

### CVE

**Category**: Class/Type

**Definition**: Common Vulnerabilities and Exposures identifiers. Context: Used to track security vulnerabilities in packages

**Sources**: requirements.txt_kw.md

---

### cycler

**Category**: Concept/Term

**Definition**: Cyclic iterator for matplotlib color/style cycles. Context: Matplotlib dependency for plot styling

**Sources**: requirements.txt_kw.md

---


## D {#d-section}

### Daily Move Standard Deviations

**Category**: Class/Type

**Definition**: Statistical measure of typical daily price movement (1σ, 2σ, 3σ). Context: One of the three key statistics calculated and displayed in PDF reports

**Sources**: README.md_kw.md

---

### Daily Returns

**Category**: Class/Type

**Definition**: Percentage change in price from one day to next. Context: Calculated via df['close'].pct_change(1) for volatility computation

**Sources**: zb_pandas.py_kw.md

---

### Databento

**Category**: Library/Module

**Definition**: Financial data API provider offering clean, institutional-quality market data. Context: Primary data source for the project, provides OHLCV data via Python wrapper

**Sources**: README.md_kw.md, za_databento.py_kw.md

---

### DataBento

**Category**: Library/Module

**Definition**: Financial data API provider for market data. Context: Library imported but primarily used in za_databento module

**Sources**: app.py_kw.md

---

### databento

**Category**: Library/Module

**Definition**: Official Python client for Databento financial data API. Context: Core dependency - downloads OHLCV futures market data

**Sources**: requirements.txt_kw.md

---

### databento.Historical

**Category**: Library/Module

**Definition**: Databento SDK class for accessing historical market data. Context: Instantiated as db.Historical(CONSUMER_KEY) for API client

**Sources**: za_databento.py_kw.md

---

### DataFrame

**Category**: Data Structure

**Definition**: Pandas two-dimensional labeled data structure. Context: Primary data structure for storing and manipulating OHLCV data

**Sources**: README.md_kw.md

---

### dataset parameter

**Category**: Concept/Term

**Definition**: Databento dataset identifier for data source. Context: Set to 'GLBX.MDP3' (CME Globex MDP 3.0) for all queries

**Sources**: za_databento.py_kw.md

---

### date.today()

**Category**: Method/Function

**Definition**: Python datetime function returning current date. Context: Formatted as "November 19, 2025" style for PDF header

**Sources**: app.py_kw.md

---

### DateFormatter

**Category**: Class/Type

**Definition**: Matplotlib class converting datetime to formatted strings. Context: DateFormatter("%b") displays abbreviated month names (Jan, Feb, Mar)

**Sources**: zc_matplotlib.py_kw.md

---

### db_download_data

**Category**: Concept/Term

**Definition**: Function from za_databento module for downloading OHLCV data. Context: Currently commented out; accepts symbols, schema, date range, safety parameters

**Sources**: app.py_kw.md

---

### db_download_data()

**Category**: Method/Function

**Definition**: Main function wrapping Databento API for data downloads. Context: Takes symbols, schema, dates; returns formatted pandas DataFrame

**Sources**: za_databento.py_kw.md

---

### DBNStore

**Category**: Class/Type

**Definition**: Databento Native binary data format object. Context: Returned by timeseries.stream(), converted to DataFrame via to_df()

**Sources**: za_databento.py_kw.md

---

### dbz-python

**Category**: Concept/Term

**Definition**: Databento's binary data format library. Context: Decodes DBZ compressed market data format

**Sources**: requirements.txt_kw.md

---

### defusedxml

**Category**: Concept/Term

**Definition**: Secure XML parsing library. Context: Dependency for various packages requiring XML support

**Sources**: requirements.txt_kw.md

---

### Dependency Graph

**Category**: Class/Type

**Definition**: Tree structure showing package dependencies and sub-dependencies. Context: Visual representation of how packages relate to each other

**Sources**: requirements.txt_kw.md

---

### diff() method

**Category**: Method/Function

**Definition**: Pandas method calculating difference between consecutive rows. Context: df['close'].diff(1) gives absolute price changes for standard deviation

**Sources**: zb_pandas.py_kw.md

---

### dimensions

**Category**: Concept/Term

**Definition**: Chart size in inches for precise PDF embedding. Context: figsize=(3.93701, 1.1811*1.2) equals 100mm × 36mm

**Sources**: zc_matplotlib.py_kw.md

---

### Disclaimer Text

**Category**: Class/Type

**Definition**: Legal footer text with statistical notes and risk warnings. Context: Three-part disclaimer: data period note, informational purposes, and futures risk warning

**Sources**: app.py_kw.md

---

### Docstring

**Category**: Class/Type

**Definition**: Multi-line string documenting function purpose and parameters. Context: Explains db_download_data behavior, parameters, and examples

**Sources**: za_databento.py_kw.md

---

### Download Pipeline

**Category**: Class/Type

**Definition**: Sequential process from metadata queries to DataFrame return. Context: Metadata → Safety check → Download → Format → Return

**Sources**: za_databento.py_kw.md

---

### draw_circle

**Category**: Concept/Term

**Definition**: Custom PDF method drawing filled circle with symbol label. Context: Creates blue circle at left margin for each symbol

**Sources**: app.py_kw.md

---

### draw_circle()

**Category**: Method/Function

**Definition**: Custom method drawing filled circle with optional text labels. Context: Creates symbol identification circles and close price markers

**Sources**: zd_fpdf.py_kw.md

---

### draw_hilo

**Category**: Concept/Term

**Definition**: Custom PDF method drawing high-low-close line with price markers. Context: Horizontal line showing current price relative to 3-month range

**Sources**: app.py_kw.md

---

### draw_hilo()

**Category**: Method/Function

**Definition**: Custom method drawing high-low-close price visualization. Context: Horizontal line with proportionally-positioned close marker and annotations

**Sources**: zd_fpdf.py_kw.md

---

### draw_sd

**Category**: Concept/Term

**Definition**: Custom PDF method plotting normal distribution with standard deviation annotations. Context: Embeds distribution.png and overlays 1σ, 2σ, 3σ values

**Sources**: app.py_kw.md

---

### draw_sd()

**Category**: Method/Function

**Definition**: Custom method displaying normal distribution with SD annotations. Context: Embeds distribution.png and overlays 6 text labels (-3σ to +3σ)

**Sources**: zd_fpdf.py_kw.md

---


## E {#e-section}

### End of Day (EOD)

**Category**: Method/Function

**Definition**: Closing price data recorded at market close each trading day. Context: TradingBuddy uses 3 months of EOD closing prices for analysis

**Sources**: README.md_kw.md

---

### END parameter

**Category**: Class/Type

**Definition**: End timestamp for data query in ISO 8601 format. Context: String format "YYYY-MM-DDTHH:MM", exclusive endpoint of date range

**Sources**: za_databento.py_kw.md

---

### Equities

**Category**: Class/Type

**Definition**: Stock index futures - currently the only implemented asset class. Context: /MES, /MNQ, /MYM, /M2K (micro futures for S&P 500, Nasdaq, Dow, Russell 2000)

**Sources**: README.md_kw.md

---

### Equity Markets

**Category**: Class/Type

**Definition**: Asset class designation in PDF subheader. Context: Current focus; future versions may include Interest Rates, Cryptos, FX, Commodities

**Sources**: app.py_kw.md

---

### Error Handling

**Category**: Error/Exception

**Definition**: Strategy for managing API failures and invalid inputs. Context: Currently minimal; could catch UnauthorizedError, BadRequestError, etc.

**Sources**: za_databento.py_kw.md

---

### exceptiongroup

**Category**: Error/Exception

**Definition**: Exception group handling (Python 3.11 backport). Context: Pytest dependency for exception handling

**Sources**: requirements.txt_kw.md

---

### exit()

**Category**: Method/Function

**Definition**: Built-in function to terminate program execution. Context: Called when user declines download (safety prompt)

**Sources**: za_databento.py_kw.md

---

### Expected Range

**Category**: Class/Type

**Definition**: Calculated probability-based price range for future periods (1-5 days). Context: Uses historical volatility to estimate likely price movements

**Sources**: README.md_kw.md

---

### expected_range

**Category**: Concept/Term

**Definition**: Function from zb_pandas calculating expected price movement over N days. Context: Used within calculate_stats for upper_1-5 and lower_1-5 calculations

**Sources**: app.py_kw.md

---

### expected_range()

**Category**: Method/Function

**Definition**: Function calculating expected price movement over N days. Context: Formula: price × volatility × √(days/365), used for upper/lower bounds

**Sources**: zb_pandas.py_kw.md

---

### Explainer Text

**Category**: Class/Type

**Definition**: Column headers explaining each visual element in PDF. Context: Three explanations positioned at (50, 28), (125, 28), (215, 28)

**Sources**: app.py_kw.md

---


## F {#f-section}

### figsize parameter

**Category**: Concept/Term

**Definition**: Tuple specifying figure width and height in inches. Context: (3.93701, 1.4173) converts to 100mm × 36mm for PDF layout

**Sources**: zc_matplotlib.py_kw.md

---

### fname

**Category**: Concept/Term

**Definition**: Variable storing CSV filename for current symbol. Context: Constructed as 'static/{}.csv'.format(symbol), e.g., static//MES.csv

**Sources**: app.py_kw.md

---

### fonttools

**Category**: Concept/Term

**Definition**: Font manipulation and rendering library. Context: Matplotlib dependency for custom font support

**Sources**: requirements.txt_kw.md

---

### Footer

**Category**: Class/Type

**Definition**: Bottom section of PDF containing disclaimers and legal text. Context: Positioned at -10mm from bottom edge, Arial Italic 6pt font

**Sources**: app.py_kw.md

---

### FPDF base class

**Category**: Library/Module

**Definition**: fpdf2 library class providing PDF generation functionality. Context: Parent class for custom PDF class with extended methods

**Sources**: zd_fpdf.py_kw.md

---

### fpdf2

**Category**: Library/Module

**Definition**: Python library for PDF generation with precise layout control. Context: Used to create custom PDF reports with shapes, text, and embedded images

**Sources**: README.md_kw.md, app.py_kw.md, requirements.txt_kw.md, zd_fpdf.py_kw.md

---

### Front Month

**Category**: Class/Type

**Definition**: Futures contract with nearest expiration date. Context: Smart symbology modifier 'n' selects front month (e.g., ES.n.0)

**Sources**: za_databento.py_kw.md

---

### frozenlist

**Category**: Data Structure

**Definition**: Immutable list implementation. Context: Aiohttp dependency for HTTP operations

**Sources**: requirements.txt_kw.md

---

### future

**Category**: Concept/Term

**Definition**: Python 2/3 compatibility (macOS system package). Context: System-level compatibility layer

**Sources**: requirements.txt_kw.md

---

### Future Features

**Category**: Class/Type

**Definition**: Planned enhancements including additional asset classes, AWS hosting, pairs trading, and hedge ratios. Context: Roadmap for project expansion beyond current equity focus

**Sources**: README.md_kw.md

---

### Futures Contracts

**Category**: Class/Type

**Definition**: Derivative contracts to buy/sell an asset at a future date. Context: Primary financial instruments analyzed by TradingBuddy

**Sources**: README.md_kw.md, app.py_kw.md

---


## G {#g-section}

### Geometric Brownian Motion

**Category**: Class/Type

**Definition**: Statistical model assuming log-normal price distribution. Context: Mathematical foundation for volatility scaling and range projections

**Sources**: zb_pandas.py_kw.md

---

### get_billable_size()

**Category**: Method/Function

**Definition**: Metadata method returning uncompressed data size in bytes. Context: Free API call to preview download cost

**Sources**: za_databento.py_kw.md

---

### get_cost()

**Category**: Method/Function

**Definition**: Metadata method returning estimated cost in USD. Context: Free API call calculating price based on billable size and dataset tier

**Sources**: za_databento.py_kw.md

---

### get_record_count()

**Category**: Method/Function

**Definition**: Metadata method returning number of records to be downloaded. Context: Free API call for sanity checking data volume

**Sources**: za_databento.py_kw.md

---

### get_string_width()

**Category**: Method/Function

**Definition**: FPDF method calculating text width in millimeters. Context: Used for right-aligning text and centering labels

**Sources**: zd_fpdf.py_kw.md

---

### GLBX.MDP3

**Category**: Class/Type

**Definition**: CME Globex Market Data Platform 3.0 dataset identifier. Context: Dataset covering futures, options, and cash products from CME Group

**Sources**: za_databento.py_kw.md

---


## H {#h-section}

### Header

**Category**: Class/Type

**Definition**: Top section of PDF containing title, date, and subheader. Context: "Trading Buddy" (22pt Bold), current date (12pt), "Equity Markets" (18pt Italic)

**Sources**: app.py_kw.md

---

### Hedge Ratios

**Category**: Class/Type

**Definition**: Optimal position sizing for risk management between correlated instruments. Context: Planned future feature requiring regression analysis (beta calculation)

**Sources**: README.md_kw.md

---

### high price

**Category**: Concept/Term

**Definition**: Maximum closing price over 3-month period. Context: Accessed as all_stats[symbol]['high'], right endpoint of high-low line

**Sources**: app.py_kw.md, zb_pandas.py_kw.md

---

### High-Low-Close

**Category**: Class/Type

**Definition**: Visual representation showing current price relative to 3-month range. Context: Displayed as horizontal line with marked positions in PDF report

**Sources**: README.md_kw.md

---

### Historical Data

**Category**: Class/Type

**Definition**: Past market data as opposed to real-time streaming. Context: Retrieved via db.Historical client class for backtesting and analysis

**Sources**: za_databento.py_kw.md

---

### Historical Volatility

**Category**: Class/Type

**Definition**: Annualized standard deviation of returns, measuring price variability. Context: Calculated using 252 trading days/year convention

**Sources**: README.md_kw.md, app.py_kw.md

---

### historical_vol

**Category**: Concept/Term

**Definition**: Annualized volatility as decimal (e.g., 0.1842 = 18.42%). Context: Used in expected_range() for price projections

**Sources**: zb_pandas.py_kw.md

---


## I {#i-section}

### idna

**Category**: Concept/Term

**Definition**: Internationalized Domain Names in Applications. Context: Unicode domain name support for HTTP requests

**Sources**: requirements.txt_kw.md

---

### if __name__ == '__main__'

**Category**: Concept/Term

**Definition**: Python idiom controlling script execution vs import behavior. Context: Calls main() when executed directly, allows importing without execution

**Sources**: app.py_kw.md

---

### image()

**Category**: Method/Function

**Definition**: FPDF method for embedding images in PDF. Context: Used to embed charts (static/{symbol}_chart.png) and distribution curve

**Sources**: app.py_kw.md, zd_fpdf.py_kw.md

---

### Imports

**Category**: Class/Type

**Definition**: Module dependencies loaded at file start. Context: Standard libraries (pandas, datetime, warnings) and custom modules (za_, zb_, zc_, zd_)

**Sources**: app.py_kw.md

---

### iniconfig

**Category**: Concept/Term

**Definition**: INI configuration file parser. Context: Pytest configuration file support

**Sources**: requirements.txt_kw.md

---

### input()

**Category**: Method/Function

**Definition**: Built-in Python function for user console input. Context: Used in safety prompt: "Proceed with the download? (y/n):"

**Sources**: za_databento.py_kw.md

---

### ISO 8601

**Category**: Class/Type

**Definition**: International date/time format standard. Context: Required format for START and END parameters: "YYYY-MM-DDTHH:MM"

**Sources**: za_databento.py_kw.md

---


## J {#j-section}

### jellyfish

**Category**: Concept/Term

**Definition**: String comparison and fuzzy matching library. Context: CS50 lib50 dependency for fuzzy string matching

**Sources**: requirements.txt_kw.md

---


## K {#k-section}

### kiwisolver

**Category**: Concept/Term

**Definition**: Constraint solving library. Context: Matplotlib layout engine dependency

**Sources**: requirements.txt_kw.md

---


## L {#l-section}

### Landscape Orientation

**Category**: Class/Type

**Definition**: PDF page layout wider than tall (297mm × 210mm). Context: Set in PDF class constructor via orientation='L'

**Sources**: app.py_kw.md, zd_fpdf.py_kw.md

---

### Layout Pattern

**Category**: Class/Type

**Definition**: Horizontal row arrangement for each symbol's data. Context: [Circle] -- [HiLo Line] -- [SD Curve] -- [Return Chart]

**Sources**: app.py_kw.md

---

### lib50

**Category**: Concept/Term

**Definition**: CS50 library for Python. Context: Required for CS50 submission system, provides utilities

**Sources**: requirements.txt_kw.md

---

### line()

**Category**: Method/Function

**Definition**: FPDF method drawing straight line between two points. Context: Creates horizontal high-low price range line

**Sources**: zd_fpdf.py_kw.md

---

### low price

**Category**: Concept/Term

**Definition**: Minimum closing price over 3-month period. Context: Accessed as all_stats[symbol]['low'], left endpoint of high-low line

**Sources**: app.py_kw.md, zb_pandas.py_kw.md

---

### lower bounds

**Category**: Concept/Term

**Definition**: Expected minimum prices for 1-5 day periods (lower_1 through lower_5). Context: Current price minus expected_range for each time period

**Sources**: zb_pandas.py_kw.md

---


## M {#m-section}

### macholib

**Category**: Concept/Term

**Definition**: Mach-O binary manipulation (macOS system package). Context: System library for macOS executable handling

**Sources**: requirements.txt_kw.md

---

### Mailchimp

**Category**: Class/Type

**Definition**: Email marketing automation platform. Context: Potential future integration for automated report distribution

**Sources**: README.md_kw.md

---

### main()

**Category**: Method/Function

**Definition**: Primary function containing all application logic. Context: Single entry point orchestrating data processing and PDF generation pipeline

**Sources**: app.py_kw.md, za_databento.py_kw.md

---

### matplotlib

**Category**: Library/Module

**Definition**: Python plotting library for creating customizable data visualizations. Context: Generates time series charts of percentage returns for PDF embedding

**Sources**: README.md_kw.md, app.py_kw.md, requirements.txt_kw.md, zc_matplotlib.py_kw.md

---

### Metadata Queries

**Category**: Class/Type

**Definition**: Free API calls to preview data characteristics before download. Context: Three queries: record count, billable size, cost estimate

**Sources**: za_databento.py_kw.md

---

### Micro Contracts

**Category**: Class/Type

**Definition**: Smaller-sized futures contracts (1/10 of standard contracts). Context: Lower capital requirements, more accessible to retail traders

**Sources**: README.md_kw.md, app.py_kw.md

---

### Millimeter Units

**Category**: Class/Type

**Definition**: Default measurement system for PDF coordinates and dimensions. Context: All x, y, width, height values in mm (e.g., xpos=105 means 105mm from left)

**Sources**: zd_fpdf.py_kw.md

---

### Modular Design

**Category**: Class/Type

**Definition**: Software architecture separating functionality into independent modules. Context: Development version uses za_, zb_, zc_, zd_ modules vs. monolithic project.py

**Sources**: README.md_kw.md, app.py_kw.md

---

### MonthLocator

**Category**: Class/Type

**Definition**: Matplotlib ticker placing axis ticks at month boundaries. Context: Automatically positions x-axis labels at first day of each month

**Sources**: zc_matplotlib.py_kw.md

---

### multi_cell()

**Category**: Method/Function

**Definition**: FPDF method for multi-line text with automatic wrapping. Context: Used for footer disclaimer and column header explainers

**Sources**: app.py_kw.md

---

### multidict

**Category**: Data Structure

**Definition**: Multi-value dictionary data structure. Context: Aiohttp dependency for HTTP headers

**Sources**: requirements.txt_kw.md

---


## N {#n-section}

### Network Performance

**Category**: Class/Type

**Definition**: Download speed and latency characteristics. Context: Typical 500ms latency, 5-10 MB/sec transfer rate

**Sources**: za_databento.py_kw.md

---

### Normal Distribution

**Category**: Class/Type

**Definition**: Statistical probability distribution (bell curve) used for price movement modeling. Context: Standard deviation levels based on 68-95-99.7 rule

**Sources**: README.md_kw.md, zb_pandas.py_kw.md, zd_fpdf.py_kw.md

---

### Number Formatting

**Category**: Class/Type

**Definition**: Thousand separator formatting for price display. Context: {:,.0f}.format() produces "4,123" instead of "4123"

**Sources**: zd_fpdf.py_kw.md

---

### numpy

**Category**: Library/Module

**Definition**: Python library for numerical computing and mathematical operations. Context: Used alongside pandas for volatility calculations and statistical functions

**Sources**: README.md_kw.md, requirements.txt_kw.md, zb_pandas.py_kw.md

---


## O {#o-section}

### OHLCV

**Category**: Class/Type

**Definition**: Open, High, Low, Close, Volume - standard financial data format. Context: Data schema requested from Databento API ("ohlcv-1d" for daily bars)

**Sources**: README.md_kw.md, app.py_kw.md, za_databento.py_kw.md

---

### one_sd

**Category**: Concept/Term

**Definition**: One standard deviation of daily price movements. Context: Accessed as all_stats[symbol]['one_sd'], used to draw normal distribution

**Sources**: app.py_kw.md, zb_pandas.py_kw.md

---

### Open Interest

**Category**: Class/Type

**Definition**: Number of outstanding futures contracts. Context: Smart symbology number '.0' selects highest open interest (most liquid)

**Sources**: za_databento.py_kw.md

---

### Orchestration

**Category**: Class/Type

**Definition**: Coordination of multiple modules to achieve complex workflow. Context: app.py coordinates data reading, calculation, plotting, and PDF generation

**Sources**: app.py_kw.md

---

### OrderedDict

**Category**: Data Structure

**Definition**: Dictionary preserving insertion order (returned by calculate_stats). Context: Contains 18 statistical metrics with consistent key ordering

**Sources**: README.md_kw.md, app.py_kw.md, zb_pandas.py_kw.md

---

### output()

**Category**: Method/Function

**Definition**: FPDF method saving PDF to file. Context: Called in app.py as pdf.output('static/app.pdf')

**Sources**: zd_fpdf.py_kw.md

---


## P {#p-section}

### packaging

**Category**: Concept/Term

**Definition**: Package version parsing and comparison utilities. Context: Dependency for pip and setuptools

**Sources**: requirements.txt_kw.md

---

### Pairs Trading

**Category**: Class/Type

**Definition**: Statistical arbitrage strategy trading price relationships between correlated assets. Context: Planned future feature for calculating ratios (e.g., /MES vs /MNQ)

**Sources**: README.md_kw.md

---

### pandas

**Category**: Library/Module

**Definition**: Data manipulation and analysis library with DataFrame support. Context: Core dependency - DataFrame operations, statistical calculations, CSV I/O

**Sources**: README.md_kw.md, app.py_kw.md, requirements.txt_kw.md, zb_pandas.py_kw.md

---

### pandas DataFrame

**Category**: Data Structure

**Definition**: Two-dimensional labeled data structure returned by function. Context: Result of to_df() conversion with formatted prices and timestamps

**Sources**: za_databento.py_kw.md

---

### Parameter Validation

**Category**: Class/Type

**Definition**: Checking input values for correctness before processing. Context: Currently absent; recommended to validate SYMBOLS, dates, schema

**Sources**: za_databento.py_kw.md

---

### pct_change() method

**Category**: Method/Function

**Definition**: Pandas method calculating percentage change between rows. Context: df['close'].pct_change(1) computes daily returns for volatility

**Sources**: zb_pandas.py_kw.md

---

### pd.to_datetime()

**Category**: Method/Function

**Definition**: Pandas function converting strings to datetime objects. Context: Converts ts_event column for proper date axis rendering

**Sources**: zc_matplotlib.py_kw.md

---

### PDF Class

**Category**: Class/Type

**Definition**: Custom class from zd_fpdf extending fpdf.FPDF. Context: Provides draw_circle, draw_sd, draw_hilo methods plus landscape initialization

**Sources**: app.py_kw.md

---

### PDF class

**Category**: Class/Type

**Definition**: Custom class extending FPDF with specialized drawing methods. Context: Adds draw_circle, draw_hilo, draw_sd for financial visualizations

**Sources**: zd_fpdf.py_kw.md

---

### PDF Report

**Category**: Class/Type

**Definition**: Final output document containing all statistics and visualizations. Context: Generated using custom PDF class, saved to static/app.pdf or static/project_app.pdf

**Sources**: README.md_kw.md

---

### pdf.output()

**Category**: Method/Function

**Definition**: Method to save PDF object to disk. Context: Writes final report to static/app.pdf

**Sources**: app.py_kw.md

---

### Percent Return

**Category**: Class/Type

**Definition**: Percentage change in price over 3-month period. Context: (Final Close - Initial Close) / Initial Close × 100

**Sources**: README.md_kw.md

---

### Percentage Return

**Category**: Class/Type

**Definition**: Cumulative return over 3-month period shown in chart. Context: Calculated as (close - initial) / initial × 100, visualized in time series

**Sources**: app.py_kw.md

---

### PercentFormatter

**Category**: Class/Type

**Definition**: Matplotlib ticker displaying values as percentages. Context: mtick.PercentFormatter(decimals=0) shows "5%" instead of "5.0"

**Sources**: zc_matplotlib.py_kw.md

---

### Performance Optimization

**Category**: Class/Type

**Definition**: Strategies for improving execution speed. Context: Parallelization, client reuse, caching, streaming for large datasets

**Sources**: za_databento.py_kw.md

---

### pexpect

**Category**: Concept/Term

**Definition**: Spawn and control programs, expect-style automation. Context: submit50 dependency for command-line interactions

**Sources**: requirements.txt_kw.md

---

### Pillow

**Category**: Class/Type

**Definition**: Python Imaging Library (PIL fork) for image processing. Context: Image format conversion, dependency for matplotlib and fpdf2

**Sources**: requirements.txt_kw.md

---

### pip-audit

**Category**: Concept/Term

**Definition**: Tool for scanning Python dependencies for vulnerabilities. Context: Recommended for security auditing of installed packages

**Sources**: requirements.txt_kw.md

---

### pip3 freeze

**Category**: Concept/Term

**Definition**: Command to generate requirements.txt with installed packages. Context: Creates snapshot of current environment with exact versions

**Sources**: requirements.txt_kw.md

---

### pip3 install

**Category**: Concept/Term

**Definition**: Command to install packages from requirements.txt. Context: `pip3 install -r requirements.txt` installs all dependencies

**Sources**: requirements.txt_kw.md

---

### Pipeline Architecture

**Category**: Class/Type

**Definition**: Sequential data transformation pattern. Context: CSV → DataFrame → Statistics → Charts → PDF

**Sources**: app.py_kw.md

---

### plt.rcParams

**Category**: Concept/Term

**Definition**: Matplotlib runtime configuration parameters. Context: Global settings for font family and size

**Sources**: zc_matplotlib.py_kw.md

---

### plt.subplots()

**Category**: Method/Function

**Definition**: Function creating figure and axes objects. Context: Returns fig, ax tuple for plotting operations

**Sources**: zc_matplotlib.py_kw.md

---

### pluggy

**Category**: Concept/Term

**Definition**: Plugin system framework. Context: Pytest plugin architecture dependency

**Sources**: requirements.txt_kw.md

---

### PNG Files

**Category**: Class/Type

**Definition**: Portable Network Graphics image format for charts. Context: Saved to static/{symbol}_chart.png with transparent backgrounds

**Sources**: app.py_kw.md

---

### Positioning

**Category**: Class/Type

**Definition**: Coordinate-based placement of PDF elements. Context: set_xy() method with millimeter coordinates, origin at top-left

**Sources**: app.py_kw.md

---

### pprint

**Category**: Concept/Term

**Definition**: Pretty printer module for formatted output. Context: Imported but unused in app.py (likely from development/debugging)

**Sources**: app.py_kw.md, zb_pandas.py_kw.md

---

### pretty_px parameter

**Category**: Concept/Term

**Definition**: Boolean flag to format prices as floats instead of integers. Context: to_df(pretty_px=True) converts fixed-point integers to decimal prices

**Sources**: za_databento.py_kw.md

---

### pretty_ts parameter

**Category**: Concept/Term

**Definition**: Boolean flag to convert Unix timestamps to datetime objects. Context: to_df(pretty_ts=True) formats nanosecond timestamps as pandas Timestamps

**Sources**: za_databento.py_kw.md

---

### Price Annotations

**Category**: Class/Type

**Definition**: Text labels showing high, low, and close price values. Context: Positioned around high-low line with thousand separators

**Sources**: zd_fpdf.py_kw.md

---

### Pricing Model

**Category**: Class/Type

**Definition**: Databento's pay-per-gigabyte cost structure. Context: $1-10 per GB depending on dataset; this project costs ~$0.0002

**Sources**: za_databento.py_kw.md

---

### print()

**Category**: Method/Function

**Definition**: Built-in function for console output. Context: Displays count, billable size, cost, and confirmation messages

**Sources**: za_databento.py_kw.md

---

### project.py

**Category**: Concept/Term

**Definition**: Monolithic file containing entire project in one file per CS50P requirements. Context: Duplicates functionality from modular version for course submission

**Sources**: README.md_kw.md

---

### Proportional Positioning

**Category**: Class/Type

**Definition**: Mathematical mapping of price values to line positions. Context: Formula: x = x_start + ((price - low) / (high - low)) × length

**Sources**: zd_fpdf.py_kw.md

---

### ptyprocess

**Category**: Concept/Term

**Definition**: PTY (pseudo-terminal) handling library. Context: Pexpect dependency for terminal control

**Sources**: requirements.txt_kw.md

---

### pycparser

**Category**: Concept/Term

**Definition**: C parser implemented in Python. Context: cffi dependency for parsing C declarations

**Sources**: requirements.txt_kw.md

---

### pyparsing

**Category**: Concept/Term

**Definition**: Parser generator library. Context: Dependency for matplotlib and packaging

**Sources**: requirements.txt_kw.md

---

### PyPI

**Category**: Class/Type

**Definition**: Python Package Index - repository for Python packages. Context: Source for downloading packages during installation

**Sources**: requirements.txt_kw.md

---

### pyplot

**Category**: Concept/Term

**Definition**: State-based matplotlib interface module. Context: Imported as plt, returned by create_plot() for method chaining

**Sources**: zc_matplotlib.py_kw.md

---

### pytest

**Category**: Testing

**Definition**: Python testing framework used for unit and integration tests. Context: Test files verify data download, calculations, and plot generation

**Sources**: README.md_kw.md, requirements.txt_kw.md

---

### Python

**Category**: Class/Type

**Definition**: Programming language used for entire project. Context: CS50P focuses on Python programming fundamentals and libraries

**Sources**: README.md_kw.md

---

### python-dateutil

**Category**: Concept/Term

**Definition**: Extensions to Python's datetime module. Context: Pandas dependency for date parsing and timezone handling

**Sources**: requirements.txt_kw.md

---

### pytz

**Category**: Concept/Term

**Definition**: World timezone definitions database. Context: Pandas dependency for timezone localization and UTC conversions

**Sources**: requirements.txt_kw.md

---

### PyYAML

**Category**: Class/Type

**Definition**: YAML parser and emitter. Context: Configuration file support, has known security vulnerabilities

**Sources**: requirements.txt_kw.md

---


## R {#r-section}

### Record Count

**Category**: Class/Type

**Definition**: Number of data records to be returned by query. Context: For 3 months daily data: ~63 records per symbol

**Sources**: za_databento.py_kw.md

---

### Reproducible Builds

**Category**: Class/Type

**Definition**: Ability to recreate exact environment using version-pinned dependencies. Context: Primary purpose of requirements.txt with exact versions

**Sources**: requirements.txt_kw.md

---

### requests

**Category**: Concept/Term

**Definition**: HTTP library for making API calls. Context: Databento dependency for HTTP requests to API

**Sources**: requirements.txt_kw.md

---

### requirements.txt

**Category**: Concept/Term

**Definition**: File listing all Python package dependencies with versions. Context: Generated via pip3 freeze, enables reproducible environment setup

**Sources**: README.md_kw.md

---

### Return Calculation

**Category**: Class/Type

**Definition**: Percentage change in price over 3-month period. Context: Formula (final - initial) / final, rounded to 4 decimals

**Sources**: zb_pandas.py_kw.md

---

### return df

**Category**: Concept/Term

**Definition**: Statement returning formatted DataFrame to caller. Context: Final line of db_download_data after all processing complete

**Sources**: za_databento.py_kw.md

---

### RGB Color

**Category**: Class/Type

**Definition**: Red-Green-Blue color specification for PDF elements. Context: Blue circle (83, 167, 219), Gray text (112, 112, 112), Black (0, 0, 0)

**Sources**: app.py_kw.md, zd_fpdf.py_kw.md

---

### Rounding Strategy

**Category**: Class/Type

**Definition**: Different precision levels for different statistic types. Context: Whole numbers for bounds, 4 decimals for percentages, integers for SD

**Sources**: zb_pandas.py_kw.md

---


## S {#s-section}

### Safety Confirmation

**Category**: Class/Type

**Definition**: User prompt preventing accidental expensive downloads. Context: Shows cost info, asks "Proceed with the download? (y/n):"

**Sources**: za_databento.py_kw.md

---

### Safety Parameter

**Category**: Class/Type

**Definition**: Boolean flag requiring user confirmation before data download. Context: Prevents accidental API charges, can be disabled for testing

**Sources**: README.md_kw.md

---

### safety parameter

**Category**: Concept/Term

**Definition**: Boolean flag in db_download_data requiring user confirmation. Context: Set to False in commented code to skip download prompt

**Sources**: app.py_kw.md, za_databento.py_kw.md

---

### savefig()

**Category**: Method/Function

**Definition**: Matplotlib method to save figure to disk. Context: Saves charts with bbox_inches='tight' and transparent=True

**Sources**: app.py_kw.md

---

### Schema

**Category**: Class/Type

**Definition**: Visual layout example of PDF report structure. Context: static/schema.png shows how final PDF is organized

**Sources**: README.md_kw.md

---

### SCHEMA parameter

**Category**: Class/Type

**Definition**: String specifying type of data to download. Context: "ohlcv-1d" for daily bars; alternatives include "trades", "mbp-1", etc.

**Sources**: za_databento.py_kw.md

---

### set_auto_page_break()

**Category**: Method/Function

**Definition**: FPDF method controlling automatic pagination. Context: Disabled to maintain single-page layout with precise positioning

**Sources**: app.py_kw.md

---

### set_draw_color()

**Category**: Method/Function

**Definition**: FPDF method setting color for shapes and lines. Context: Used for circle borders and horizontal lines

**Sources**: zd_fpdf.py_kw.md

---

### set_fill_color()

**Category**: Method/Function

**Definition**: FPDF method setting color for shape interiors. Context: Sets blue fill for symbol circles

**Sources**: zd_fpdf.py_kw.md

---

### set_font()

**Category**: Method/Function

**Definition**: FPDF method to set font family, style, and size. Context: Arial in Bold (22pt), Regular (12pt), Italic (18pt, 10pt, 6pt) variants

**Sources**: app.py_kw.md, zd_fpdf.py_kw.md

---

### set_line_width()

**Category**: Method/Function

**Definition**: FPDF method setting stroke width for shapes and lines. Context: 1mm width for circles and lines

**Sources**: zd_fpdf.py_kw.md

---

### set_margin()

**Category**: Method/Function

**Definition**: FPDF method configuring page margins. Context: Set to 0 for precise positioning control

**Sources**: zd_fpdf.py_kw.md

---

### set_text_color()

**Category**: Method/Function

**Definition**: FPDF method to set RGB color for text. Context: Gray (112, 112, 112) for subheader, black (0, 0, 0) default

**Sources**: app.py_kw.md

---

### set_xy()

**Category**: Method/Function

**Definition**: FPDF method to position cursor at specific coordinates. Context: Negative values reference from right (-40) or bottom (-10) edges

**Sources**: app.py_kw.md, zd_fpdf.py_kw.md

---

### six

**Category**: Concept/Term

**Definition**: Python 2/3 compatibility library. Context: Legacy dependency for older packages

**Sources**: requirements.txt_kw.md

---

### Smart Symbology

**Category**: Class/Type

**Definition**: Databento notation for automatic futures contract rolling. Context: Format {root}.{modifier}.{number} e.g., "ES.n.0" for front-month S&P 500

**Sources**: README.md_kw.md, app.py_kw.md, za_databento.py_kw.md

---

### spines

**Category**: Concept/Term

**Definition**: Border lines around plot area (top, right, bottom, left). Context: Top and left hidden, right and bottom styled gray

**Sources**: zc_matplotlib.py_kw.md

---

### SSL/TLS

**Category**: Trading Symbol

**Definition**: Secure Sockets Layer / Transport Layer Security protocols. Context: Cryptography and certifi packages provide secure HTTPS connections

**Sources**: requirements.txt_kw.md

---

### Standard Deviation

**Category**: Class/Type

**Definition**: Statistical measure of variability/dispersion from the mean. Context: Daily move standard deviations (1σ, 2σ, 3σ) for probability ranges

**Sources**: README.md_kw.md, app.py_kw.md, zb_pandas.py_kw.md

---

### Standard Deviation Annotations

**Category**: Class/Type

**Definition**: Six text labels showing ±1σ, ±2σ, ±3σ values. Context: Positioned over normal distribution image in draw_sd()

**Sources**: zd_fpdf.py_kw.md

---

### START parameter

**Category**: Class/Type

**Definition**: Start timestamp for data query in ISO 8601 format. Context: String format "YYYY-MM-DDTHH:MM", inclusive start of date range

**Sources**: za_databento.py_kw.md

---

### static/

**Category**: Trading Symbol

**Definition**: Directory containing downloaded CSV data, generated charts, and PDF outputs. Context: Stores schema.png, distribution.png, *.csv, *_chart.png, and *.pdf files

**Sources**: README.md_kw.md, app.py_kw.md

---

### Statistical Foundation

**Category**: Class/Type

**Definition**: Mathematical assumptions underlying calculations. Context: Log-normal distribution, volatility scaling, confidence intervals

**Sources**: zb_pandas.py_kw.md

---

### Statistics

**Category**: Class/Type

**Definition**: Calculated metrics including close, high, low, return, standard deviations, and expected ranges. Context: Comprehensive set of 18 statistics stored in OrderedDict for each symbol

**Sources**: README.md_kw.md

---

### stream()

**Category**: Method/Function

**Definition**: API method for efficient data download. Context: timeseries.stream() downloads data in chunks, returns DBNStore

**Sources**: za_databento.py_kw.md

---

### strftime()

**Category**: Method/Function

**Definition**: String format time method for date formatting. Context: '%B %d, %Y' produces "November 19, 2025" style

**Sources**: app.py_kw.md

---

### stype_in parameter

**Category**: Concept/Term

**Definition**: Symbol type specification for API queries. Context: Set to 'smart' to indicate smart symbology format

**Sources**: za_databento.py_kw.md

---

### submit50

**Category**: Concept/Term

**Definition**: CS50 submission tool. Context: Submit project to CS50 grading system

**Sources**: requirements.txt_kw.md

---

### super().__init__()

**Category**: Method/Function

**Definition**: Call to parent class constructor. Context: Initializes FPDF with landscape orientation parameter

**Sources**: zd_fpdf.py_kw.md

---

### Symbol Circle

**Category**: Class/Type

**Definition**: Large blue filled circle with centered symbol text. Context: 25mm radius, displays "/MES", "/MNQ", etc.

**Sources**: app.py_kw.md, zd_fpdf.py_kw.md

---

### symbols dictionary

**Category**: Data Structure

**Definition**: Mapping of display symbols to Databento smart symbology. Context: {'/MES': 'ES.n.0', '/MNQ': 'MNQ.n.0', '/MYM': 'MYM.n.0', '/M2K': 'M2K.n.0'}

**Sources**: app.py_kw.md

---

### SYMBOLS parameter

**Category**: Class/Type

**Definition**: List of symbols in Databento smart format. Context: e.g., ["ES.n.0", "NQ.n.0"] for S&P 500 and Nasdaq futures

**Sources**: za_databento.py_kw.md

---


## T {#t-section}

### termcolor

**Category**: Concept/Term

**Definition**: ANSI color formatting for terminal output. Context: lib50/submit50 dependency for colored terminal text

**Sources**: requirements.txt_kw.md

---

### Testing Strategy

**Category**: Testing

**Definition**: Approach for validating function correctness. Context: Unit tests for DataFrame structure, integration tests for full pipeline

**Sources**: za_databento.py_kw.md

---

### Text Rendering

**Category**: Class/Type

**Definition**: System for displaying formatted text in PDF. Context: Combines set_font(), set_xy(), and cell() methods

**Sources**: zd_fpdf.py_kw.md

---

### Thousand Separators

**Category**: Class/Type

**Definition**: Comma formatting for large numbers. Context: {:,.0f} format string produces "4,123" from 4123

**Sources**: zd_fpdf.py_kw.md

---

### Three-Month Period

**Category**: Class/Type

**Definition**: Time window for historical data analysis. Context: Date range from START to END in commented download code

**Sources**: app.py_kw.md

---

### three_sd

**Category**: Concept/Term

**Definition**: Three standard deviations (99.7% confidence interval). Context: Calculated as one_sd × 3, represents extreme daily moves

**Sources**: zb_pandas.py_kw.md

---

### tick_right()

**Category**: Method/Function

**Definition**: Method positioning y-axis tick labels on right side. Context: Follows right spine for cleaner left-side appearance

**Sources**: zc_matplotlib.py_kw.md

---

### Time Scaling

**Category**: Class/Type

**Definition**: Volatility adjustment for different time periods using square root. Context: √T factor in expected_range and √252 for annualization

**Sources**: zb_pandas.py_kw.md

---

### Time Series Chart

**Category**: Class/Type

**Definition**: Plot showing data points over chronological period. Context: X-axis is dates, y-axis is cumulative percentage return

**Sources**: zc_matplotlib.py_kw.md

---

### timeseries.stream()

**Category**: Method/Function

**Definition**: API method downloading historical time series data. Context: Returns DBNStore object to be converted to DataFrame

**Sources**: za_databento.py_kw.md

---

### to_df()

**Category**: Method/Function

**Definition**: Method converting DBNStore to pandas DataFrame. Context: Accepts pretty_px and pretty_ts formatting parameters

**Sources**: za_databento.py_kw.md

---

### tomli

**Category**: Concept/Term

**Definition**: TOML parser library. Context: Pytest dependency for reading pyproject.toml configuration

**Sources**: requirements.txt_kw.md

---

### Trading

**Category**: Class/Type

**Definition**: Buying and selling of financial instruments. Context: Project helps traders make informed decisions about which markets to trade

**Sources**: README.md_kw.md

---

### Trading Buddy

**Category**: Class/Type

**Definition**: Project name displayed in PDF header. Context: Main title in 22pt Arial Bold at position (8, 5)

**Sources**: app.py_kw.md

---

### Trading Days

**Category**: Class/Type

**Definition**: Number of market-open days per year (252). Context: Used in annualization factor √252 for volatility calculation

**Sources**: zb_pandas.py_kw.md

---

### TradingBuddy

**Category**: Class/Type

**Definition**: Name of the project and PDF report. Context: Python application generating statistical reports for futures trading

**Sources**: README.md_kw.md

---

### transparent parameter

**Category**: Concept/Term

**Definition**: Matplotlib savefig option for transparent backgrounds. Context: Set to True for PNG charts to blend seamlessly in PDF

**Sources**: app.py_kw.md, zc_matplotlib.py_kw.md

---

### two_sd

**Category**: Concept/Term

**Definition**: Two standard deviations (95% confidence interval). Context: Calculated as one_sd × 2, typical range for daily moves

**Sources**: zb_pandas.py_kw.md

---


## U {#u-section}

### Uncompressed Size

**Category**: Class/Type

**Definition**: Data size before compression, used for standardized billing. Context: get_billable_size() returns uncompressed bytes regardless of transfer compression

**Sources**: za_databento.py_kw.md

---

### upper bounds

**Category**: Concept/Term

**Definition**: Expected maximum prices for 1-5 day periods (upper_1 through upper_5). Context: Current price plus expected_range for each time period

**Sources**: zb_pandas.py_kw.md

---

### urllib3

**Category**: Concept/Term

**Definition**: Low-level HTTP client library. Context: Requests dependency for connection pooling and SSL

**Sources**: requirements.txt_kw.md

---

### UTC Timezone

**Category**: Class/Type

**Definition**: Coordinated Universal Time used for all timestamps. Context: START and END in UTC; returned ts_event also UTC

**Sources**: za_databento.py_kw.md

---


## V {#v-section}

### Vertical Spacing

**Category**: Class/Type

**Definition**: Consistent 40mm increment between symbol rows. Context: ypos_start += 40 after each symbol iteration

**Sources**: app.py_kw.md

---

### Video Demo

**Category**: Class/Type

**Definition**: YouTube demonstration of the project. Context: https://youtu.be/Ogssa1nArto shows project functionality

**Sources**: README.md_kw.md

---

### Virtual Environment

**Category**: Class/Type

**Definition**: Isolated Python environment for dependency management. Context: Created via python3 -m venv env, activated with source env/bin/activate

**Sources**: README.md_kw.md, requirements.txt_kw.md

---

### Visual Hierarchy

**Category**: Class/Type

**Definition**: Design pattern using font size, weight, color for organization. Context: Title (22pt Bold) > Subheader (18pt Italic) > Date (12pt) > Footer (6pt)

**Sources**: app.py_kw.md

---

### Visualization

**Category**: Class/Type

**Definition**: Graphical representation of data. Context: Matplotlib generates percentage return time series charts embedded in PDF

**Sources**: README.md_kw.md

---

### Volatility

**Category**: Class/Type

**Definition**: Measure of price fluctuation intensity. Context: Annualized historical volatility calculated as √252 × std(daily_returns)

**Sources**: README.md_kw.md

---

### Volatility Scaling

**Category**: Class/Type

**Definition**: Mathematical relationship between time period and volatility. Context: Volatility grows with square root of time, not linearly

**Sources**: zb_pandas.py_kw.md

---


## W {#w-section}

### warnings.filterwarnings()

**Category**: Method/Function

**Definition**: Python function to suppress warning messages. Context: Set to 'ignore' to reduce console noise during execution

**Sources**: app.py_kw.md, za_databento.py_kw.md

---

### Wildcard Import

**Category**: Class/Type

**Definition**: Import pattern using asterisk to import all module contents. Context: from config import * brings in all configuration variables

**Sources**: app.py_kw.md

---

### Wrapper Function

**Category**: Class/Type

**Definition**: Function encapsulating complex API calls with simplified interface. Context: db_download_data wraps multiple Databento API methods

**Sources**: za_databento.py_kw.md

---


## X {#x-section}

### xpos_start

**Category**: Concept/Term

**Definition**: X-coordinate for left margin of symbol elements. Context: Set to 10mm, remains constant throughout symbol loop

**Sources**: app.py_kw.md

---


## Y {#y-section}

### yarl

**Category**: Concept/Term

**Definition**: URL parsing library. Context: Aiohttp dependency for URL manipulation

**Sources**: requirements.txt_kw.md

---

### ypos_start

**Category**: Concept/Term

**Definition**: Y-coordinate cursor for vertical positioning of symbols. Context: Starts at 40mm, increments by 40mm for each symbol

**Sources**: app.py_kw.md

---


## Z {#z-section}

### za_databento

**Category**: Library/Module

**Definition**: Module handling Databento API data downloads. Context: Provides db_download_data function (currently unused in main)

**Sources**: app.py_kw.md

---

### za_databento.py

**Category**: Library/Module

**Definition**: Module handling data download from Databento API. Context: First module in processing pipeline (za = first in sequence)

**Sources**: README.md_kw.md, za_databento.py_kw.md

---

### zb_pandas

**Category**: Library/Module

**Definition**: Module for statistical calculations using pandas/numpy. Context: Provides expected_range and calculate_stats functions

**Sources**: app.py_kw.md

---

### zb_pandas.py

**Category**: Library/Module

**Definition**: Statistical calculations module in TradingBuddy pipeline. Context: Second module (zb), processes data from za_databento into metrics

**Sources**: README.md_kw.md, zb_pandas.py_kw.md

---

### zc_matplotlib

**Category**: Library/Module

**Definition**: Module for creating time series visualizations. Context: Provides create_plot function returning pyplot object

**Sources**: app.py_kw.md

---

### zc_matplotlib.py

**Category**: Library/Module

**Definition**: Visualization module in TradingBuddy pipeline. Context: Third module (zc), generates charts from OHLCV data

**Sources**: README.md_kw.md, zc_matplotlib.py_kw.md

---

### zd_fpdf

**Category**: Library/Module

**Definition**: Module containing custom PDF class and drawing methods. Context: Provides PDF class with draw_circle, draw_sd, draw_hilo methods

**Sources**: app.py_kw.md

---

### zd_fpdf.py

**Category**: Library/Module

**Definition**: Module containing custom PDF class and drawing methods. Context: Fourth module in processing pipeline (final output generation)

**Sources**: README.md_kw.md, zd_fpdf.py_kw.md

---

### Zero Reference Line

**Category**: Class/Type

**Definition**: Horizontal dashed line at 0% return level. Context: Provides visual anchor distinguishing positive/negative returns

**Sources**: zc_matplotlib.py_kw.md

---

### zstandard

**Category**: Concept/Term

**Definition**: Zstandard compression algorithm library. Context: Databento dependency for data compression

**Sources**: requirements.txt_kw.md

---


# Comprehensive Statistics & Analysis

## Keyword Distribution

**Total Unique Keywords**: 282

**Documentation Sources**: 26 files

**Alphabetic Coverage**: 25 letters (A-Z)

## Keywords by Category

### Class/Type

Count: 120

- API
- API Authentication
- API Key
- API Rate Limits
- AWS
- Annualized Volatility
- Arial Font
- Asset Classes
- Billable Size
- Brand Colors
- ... and 110 more

### Concept/Term

Count: 81

- 3-Month Period
- ==
- aiohttp
- all_stats
- altgraph
- app.pdf
- app.py
- attrs
- auto_page_break
- bbox_inches
- ... and 71 more

### Data Structure

Count: 6

- DataFrame
- OrderedDict
- frozenlist
- multidict
- pandas DataFrame
- symbols dictionary

### Error/Exception

Count: 2

- Error Handling
- exceptiongroup

### Library/Module

Count: 17

- DataBento
- Databento
- FPDF base class
- databento
- databento.Historical
- fpdf2
- matplotlib
- numpy
- pandas
- za_databento
- ... and 7 more

### Method/Function

Count: 47

- End of Day (EOD)
- __init__()
- add_page()
- axhline()
- calculate_stats()
- cell()
- circle()
- create_plot()
- date.today()
- db_download_data()
- ... and 37 more

### Testing

Count: 2

- Testing Strategy
- pytest

### Trading Symbol

Count: 7

- /M2K
- /MES
- /MNQ
- /MYM
- @ file://
- SSL/TLS
- static/

## Most Cross-Referenced Keywords

*(Keywords appearing in multiple documentation files)*

1. **fpdf2** - Referenced in 4 source files: README.md_kw.md, app.py_kw.md, requirements.txt_kw.md, zd_fpdf.py_kw.md
2. **matplotlib** - Referenced in 4 source files: README.md_kw.md, app.py_kw.md, requirements.txt_kw.md, zc_matplotlib.py_kw.md
3. **pandas** - Referenced in 4 source files: README.md_kw.md, app.py_kw.md, requirements.txt_kw.md, zb_pandas.py_kw.md
4. **config.py** - Referenced in 3 source files: README.md_kw.md, app.py_kw.md, za_databento.py_kw.md
5. **numpy** - Referenced in 3 source files: README.md_kw.md, requirements.txt_kw.md, zb_pandas.py_kw.md
6. **Normal Distribution** - Referenced in 3 source files: README.md_kw.md, zb_pandas.py_kw.md, zd_fpdf.py_kw.md
7. **OHLCV** - Referenced in 3 source files: README.md_kw.md, app.py_kw.md, za_databento.py_kw.md
8. **OrderedDict** - Referenced in 3 source files: README.md_kw.md, app.py_kw.md, zb_pandas.py_kw.md
9. **Smart Symbology** - Referenced in 3 source files: README.md_kw.md, app.py_kw.md, za_databento.py_kw.md
10. **Standard Deviation** - Referenced in 3 source files: README.md_kw.md, app.py_kw.md, zb_pandas.py_kw.md
11. **Billable Size** - Referenced in 3 source files: README.md_kw.md, app.py_kw.md, za_databento.py_kw.md
12. **Arial Font** - Referenced in 3 source files: app.py_kw.md, zc_matplotlib.py_kw.md, zd_fpdf.py_kw.md
13. **app.py** - Referenced in 2 source files: README.md_kw.md, app.py_kw.md
14. **Databento** - Referenced in 2 source files: README.md_kw.md, za_databento.py_kw.md
15. **Futures Contracts** - Referenced in 2 source files: README.md_kw.md, app.py_kw.md
16. **Historical Volatility** - Referenced in 2 source files: README.md_kw.md, app.py_kw.md
17. **Micro Contracts** - Referenced in 2 source files: README.md_kw.md, app.py_kw.md
18. **Modular Design** - Referenced in 2 source files: README.md_kw.md, app.py_kw.md
19. **pytest** - Referenced in 2 source files: README.md_kw.md, requirements.txt_kw.md
20. **static/** - Referenced in 2 source files: README.md_kw.md, app.py_kw.md
21. **Virtual Environment** - Referenced in 2 source files: README.md_kw.md, requirements.txt_kw.md
22. **za_databento.py** - Referenced in 2 source files: README.md_kw.md, za_databento.py_kw.md
23. **zb_pandas.py** - Referenced in 2 source files: README.md_kw.md, zb_pandas.py_kw.md
24. **zc_matplotlib.py** - Referenced in 2 source files: README.md_kw.md, zc_matplotlib.py_kw.md
25. **zd_fpdf.py** - Referenced in 2 source files: README.md_kw.md, zd_fpdf.py_kw.md
26. **/M2K** - Referenced in 2 source files: README.md_kw.md, app.py_kw.md
27. **/MES** - Referenced in 2 source files: README.md_kw.md, app.py_kw.md
28. **/MNQ** - Referenced in 2 source files: README.md_kw.md, app.py_kw.md
29. **/MYM** - Referenced in 2 source files: README.md_kw.md, app.py_kw.md
30. **cell()** - Referenced in 2 source files: app.py_kw.md, zd_fpdf.py_kw.md
31. **close price** - Referenced in 2 source files: app.py_kw.md, zb_pandas.py_kw.md
32. **CONSUMER_KEY** - Referenced in 2 source files: app.py_kw.md, za_databento.py_kw.md
33. **Coordinate System** - Referenced in 2 source files: app.py_kw.md, zd_fpdf.py_kw.md
34. **high price** - Referenced in 2 source files: app.py_kw.md, zb_pandas.py_kw.md
35. **image()** - Referenced in 2 source files: app.py_kw.md, zd_fpdf.py_kw.md
36. **Landscape Orientation** - Referenced in 2 source files: app.py_kw.md, zd_fpdf.py_kw.md
37. **low price** - Referenced in 2 source files: app.py_kw.md, zb_pandas.py_kw.md
38. **main()** - Referenced in 2 source files: app.py_kw.md, za_databento.py_kw.md
39. **one_sd** - Referenced in 2 source files: app.py_kw.md, zb_pandas.py_kw.md
40. **pprint** - Referenced in 2 source files: app.py_kw.md, zb_pandas.py_kw.md
41. **RGB Color** - Referenced in 2 source files: app.py_kw.md, zd_fpdf.py_kw.md
42. **safety parameter** - Referenced in 2 source files: app.py_kw.md, za_databento.py_kw.md
43. **set_font()** - Referenced in 2 source files: app.py_kw.md, zd_fpdf.py_kw.md
44. **set_xy()** - Referenced in 2 source files: app.py_kw.md, zd_fpdf.py_kw.md
45. **Symbol Circle** - Referenced in 2 source files: app.py_kw.md, zd_fpdf.py_kw.md
46. **transparent parameter** - Referenced in 2 source files: app.py_kw.md, zc_matplotlib.py_kw.md
47. **warnings.filterwarnings()** - Referenced in 2 source files: app.py_kw.md, za_databento.py_kw.md

## Most Detailed Definitions

*(Keywords with the most comprehensive descriptions)*

1. **Asset Classes** (202 chars): Five major categories of financial instruments: equities, interest rates, cryptos, foreign exchange, and commodities. Co...
2. **API** (200 chars): Application Programming Interface used to fetch financial data from Databento. Context: The project uses the Databento A...
3. **Arial Font** (195 chars): Font family used throughout PDF report (Bold, Italic, Regular variants). Context: Applied to title (22pt Bold), date (12...
4. **CS50P** (186 chars): CS50's Introduction to Programming with Python - the course for which this project was created. Context: Final project s...
5. **app.py** (185 chars): Main application file containing orchestration logic for the modular version of TradingBuddy. Context: Imports functions...
6. **calculate_stats** (184 chars): Function from zb_pandas module that computes 18 statistical metrics from DataFrame. Context: Returns OrderedDict with cl...
7. **API Authentication** (184 chars): Process of validating credentials with Databento servers using CONSUMER_KEY. Context: Client initialized with db.Histori...
8. **all_stats** (181 chars): Dictionary storing calculated statistics for all symbols in the pipeline. Context: Initialized as empty dict, populated ...
9. **Statistics** (178 chars): Calculated metrics including close, high, low, return, standard deviations, and expected ranges. Context: Comprehensive ...
10. **auto_page_break** (170 chars): PDF setting to control automatic pagination when content exceeds page bounds. Context: Disabled via set_auto_page_break(...
11. **Future Features** (169 chars): Planned enhancements including additional asset classes, AWS hosting, pairs trading, and hedge ratios. Context: Roadmap ...
12. **Databento** (163 chars): Financial data API provider offering clean, institutional-quality market data. Context: Primary data source for the proj...
13. **create_plot** (162 chars): Function from zc_matplotlib module generating cumulative return time series chart. Context: Returns pyplot object that i...
14. **Pairs Trading** (161 chars): Statistical arbitrage strategy trading price relationships between correlated assets. Context: Planned future feature fo...
15. **config.py** (160 chars): Configuration file containing API keys and constants (gitignored for security). Context: Imported by modules to access C...
16. **PDF Report** (160 chars): Final output document containing all statistics and visualizations. Context: Generated using custom PDF class, saved to ...
17. **Modular Design** (159 chars): Software architecture separating functionality into independent modules. Context: Development version uses za_, zb_, zc_...
18. **static/** (158 chars): Directory containing downloaded CSV data, generated charts, and PDF outputs. Context: Stores schema.png, distribution.pn...
19. **Disclaimer Text** (158 chars): Legal footer text with statistical notes and risk warnings. Context: Three-part disclaimer: data period note, informatio...
20. **Cost Transparency** (157 chars): Design principle showing record count, size, and cost before download. Context: Three metadata queries (count, size, cos...

## Keyword Patterns & Insights

**Trading Symbols**: 7 unique symbols
Examples: /M2K, /MES, /MNQ, /MYM, @ file://

**Methods & Functions**: 47 documented methods
Examples: End of Day (EOD), __init__(), add_page(), axhline(), calculate_stats()

**Libraries & Modules**: 17 external/internal modules
Examples: DataBento, Databento, FPDF base class, databento, databento.Historical


# Quick Glossary

*Essential terms defined in one sentence*

- **OHLCV**: Open, High, Low, Close, Volume - standard financial data format
- **DataFrame**: Two-dimensional labeled data structure from pandas library
- **Volatility**: Statistical measure of price fluctuation intensity
- **Expected Range**: Calculated probability-based price movement projection
- **Standard Deviation**: Statistical measure of variability from the mean
- **Smart Symbology**: Databento notation for automatic futures contract rolling
- **Micro Contracts**: Futures contracts at 1/10 standard size
- **Annualized**: Scaled to yearly basis using 252 trading days
- **PDF**: Portable Document Format - final output report file
- **Modular Design**: Architecture separating functionality into independent modules

---

## Document Information

This comprehensive keyword index was generated from the following source files:

1. .gitignore_kw.md
2. README.md_kw.md
3. app.py_kw.md
4. project.py_kw.md
5. requirements.txt_kw.md
6. M2K.csv_kw.md
7. M2K_chart_kw.md
8. MES.csv_kw.md
9. MES_chart_kw.md
10. MNQ.csv_kw.md
11. MNQ_chart_kw.md
12. MYM.csv_kw.md
13. MYM_chart_kw.md
14. app_kw.md
15. distribution_kw.md
16. project_app_kw.md
17. schema_kw.md
18. test_project.py_kw.md
19. test_za_databento.py_kw.md
20. test_zb_pandas.py_kw.md
21. test_zc_matplotlib.py_kw.md
22. test_zd_fpdf.py_kw.md
23. za_databento.py_kw.md
24. zb_pandas.py_kw.md
25. zc_matplotlib.py_kw.md
26. zd_fpdf.py_kw.md

**Total Sources**: 26 documentation files
**Keywords Indexed**: 282
**Purpose**: Comprehensive reference for developers, learners, and contributors

*For detailed descriptions, implementation details, and usage examples, refer to the individual _kw.md source files or the comprehensive_book.md guide.*

---

# Extended Reference Sections

## Context-Based Keyword Groupings

### Data Pipeline Keywords

The TradingBuddy application follows a sequential data transformation pipeline:

1. **Data Acquisition** (za_databento): API Key, CONSUMER_KEY, Databento, db_download_data(), GLBX.MDP3, Historical Data, OHLCV, Smart Symbology, Stream, Timeseries.stream(), Cost Estimate, Cost Transparency, Safety Confirmation, Billable Size, Record Count, Metadata Queries
2. **Statistical Computation** (zb_pandas): DataFrame, calculate_stats(), expected_range(), Volatility, Standard Deviation, Daily Returns, Annualized Volatility, Historical Volatility, Normal Distribution, Confidence Intervals, Rounding Strategy, OrderedDict
3. **Visualization** (zc_matplotlib): create_plot(), Time Series Chart, Cumulative Returns, Chart Styling, Font Configuration, DateFormatter, MonthLocator, PercentFormatter, Color Palette, Zero Reference Line
4. **PDF Assembly** (zd_fpdf): PDF Class, draw_circle(), draw_hilo(), draw_sd(), Coordinate System, Text Rendering, Image Embedding, Color Management, Landscape Orientation, Number Formatting

### Trading Concepts

These keywords represent core financial domain knowledge:

- **Contract Types**: Futures Contracts, Micro Contracts, Index Futures, Front Month, Open Interest
- **Price Metrics**: Close Price, High Price, Low Price, Current Price, OHLCV Data
- **Volatility**: Historical Volatility, Annualized Volatility, Standard Deviation, 1σ/2σ/3σ, Expected Range
- **Returns**: Percent Return, Daily Returns, Cumulative Returns, 3-Month Return
- **Indices**: S&P 500, NASDAQ-100, Dow Jones, Russell 2000, Equity Markets
- **Time/Periods**: Trading Days, Trading Period, End of Day (EOD), 3-Month Analysis

### Technical Architecture Concepts

Understanding the software design:

- **Design Patterns**: Modular Design, Pipeline Architecture, Orchestration, Wrapper Function, Sequential Processing
- **Data Structures**: DataFrame, OrderedDict, Dictionary, CSV Format, OHLCV Format, JSON, DBNStore
- **Processing Models**: Batch Processing, File I/O, In-Memory Processing, Streaming, Transformation Pipeline
- **Error Handling**: Safety Parameter, Safety Confirmation, Parameter Validation, Error Handling, Try-Catch
- **Configuration**: config.py, CONSUMER_KEY, API Key, Environment Variables, Constants, Secrets Management

### Library-Specific Keywords

#### pandas Keywords
- DataFrame, Series, pct_change(), diff(), std(), max(), min(), read_csv(), to_csv(), to_df(), head(), tail()

#### numpy Keywords
- Array, np.sqrt(), np.std(), Mathematical Operations, Numerical Computing, Vectorization

#### matplotlib Keywords
- pyplot, Figure, Axes, ax.plot(), axhline(), set_xlim(), set_ylim(), savefig(), show()

#### fpdf2 Keywords
- FPDF, PDF, cell(), circle(), line(), image(), set_font(), set_color(), add_page(), output()

#### databento Keywords
- Historical Client, Stream API, get_billable_size(), get_cost(), get_record_count(), Metadata Queries

### Testing & Quality Assurance

- **Framework**: pytest, Test Fixtures, Unit Testing, Integration Testing
- **Strategies**: Deterministic Testing, Boundary Testing, Type Validation, Date Validation
- **Files**: test_project.py, test_za_databento.py, test_zb_pandas.py, test_zc_matplotlib.py, test_zd_fpdf.py
- **Concepts**: Code Coverage, Mock Data, Pre-calculated Values, Edge Cases

## Cross-Module Reference Map

### Keyword → Modules Using Keyword

**API Key**: za_databento, config.py, app.py
**DataFrame**: zb_pandas, zc_matplotlib, app.py, test files
**Volatility**: zb_pandas, zc_matplotlib, app.py
**PDF**: zd_fpdf, app.py, project.py
**Chart**: zc_matplotlib, app.py, project.py
**Statistics**: zb_pandas, app.py, project.py
**Symbol**: za_databento, app.py, project.py, static data
**CSS50P**: project.py, README.md, requirements.txt
**Testing**: test_* files, requirements.txt

## Detailed Use Case Examples

### Use Case 1: Understanding Data Flow
From API to PDF Report:

Keywords in sequence: CONSUMER_KEY → API Authentication → OHLCV Data → DataFrame → calculate_stats() → OrderedDict → create_plot() → PNG Image → PDF Class → draw_* methods → PDF Output

### Use Case 2: Adding a New Asset Class
To support crypto futures, you would need to understand:

Keywords involved: Smart Symbology, SYMBOLS parameter, Front Month, Micro Contracts, Databento API, Stream(), Record Count, OHLCV, Historical Data, Volatility Scaling, Expected Range, PDF Layout, Coordinate System

### Use Case 3: Troubleshooting Failed Runs
Common failure points and related keywords:

- **Authentication issues**: API Key, CONSUMER_KEY, config.py, Unauthorized Error
- **Data issues**: Record Count, Billable Size, Cost Estimate, Safety Parameter, Metadata Queries
- **Calculation issues**: Standard Deviation, Volatility, Expected Range, DataFrame Shape, NaN Values
- **Visualization issues**: Chart Styling, Font Configuration, Image Embedding, Color Management
- **Output issues**: PDF Output, Coordinate System, Page Layout, File I/O

## Acronyms & Abbreviations

| Acronym | Full Form | Context |
|---------|-----------|---------|
| API | Application Programming Interface | Databento data access |
| OHLCV | Open, High, Low, Close, Volume | Financial data format |
| CSV | Comma-Separated Values | Data storage format |
| PDF | Portable Document Format | Final output format |
| PNG | Portable Network Graphics | Chart image format |
| UTC | Coordinated Universal Time | Timestamp standard |
| USD | United States Dollar | Cost currency |
| EOD | End of Day | Daily bar timing |
| SD | Standard Deviation | Volatility measure |
| σ | Sigma | Standard deviation symbol |
| 1σ/2σ/3σ | One/Two/Three Sigma | Confidence levels |
| DTE | Days To Expiration | Time parameter |
| RGB | Red, Green, Blue | Color model |
| ID | Identifier | Unique reference |
| SQL | Structured Query Language | Not used in this project |
| GUI | Graphical User Interface | Not implemented (CLI only) |

## Statistical Methods Reference

### Key Formulas Mentioned

1. **Historical Volatility**: √252 × σ(daily returns)
2. **Daily Percent Change**: (Close - Close[t-1]) / Close[t-1] × 100
3. **Expected Range**: Current Price × Volatility × √(Days/365)
4. **Confidence Intervals**: Based on 68-95-99.7 rule for 1σ, 2σ, 3σ
5. **Cumulative Return**: (Final Price - Initial Price) / Initial Price × 100

### Statistical Distributions Used

- **Normal Distribution**: Assumed for price movements
- **Log-Normal Distribution**: Underlying theoretical model
- **Geometric Brownian Motion**: Foundation for volatility scaling

## File Organization Reference

### Root Level Files with Keywords
- **project.py**: Main monolithic implementation file
- **app.py**: Modular orchestration entry point
- **.gitignore**: Version control exclusions
- **README.md**: Project overview and documentation
- **requirements.txt**: Python package dependencies
- **config.py**: Configuration with API credentials

### Module Files with Keywords
- **za_databento.py**: Data acquisition module
- **zb_pandas.py**: Statistical computation module
- **zc_matplotlib.py**: Visualization module
- **zd_fpdf.py**: PDF generation module

### Test Files with Keywords
- **test_project.py**: Main test suite
- **test_za_databento.py**: Data module tests
- **test_zb_pandas.py**: Statistics module tests
- **test_zc_matplotlib.py**: Visualization module tests
- **test_zd_fpdf.py**: PDF module tests

### Static/Data Files with Keywords
- **static/MES.csv, MNQ.csv, MYM.csv, M2K.csv**: OHLCV data files
- **static/*_chart.png**: Generated chart images
- **static/distribution.png**: Standard deviation visualization
- **static/schema.png**: PDF layout reference
- **static/app.pdf, project_app.pdf**: Generated reports

## Development Workflow Keywords

### Initial Setup
- Virtual Environment, pip3 install, requirements.txt, config.py, CONSUMER_KEY, API Key

### Development
- Modular Design, Code Organization, Import Statements, Wildcard Import, Module Functions, Method Chaining

### Testing
- pytest, Test Files, Unit Testing, Test Coverage, Type Validation, Mock Data, Fixtures

### Debugging
- warnings.filterwarnings(), print(), pprint, Console Output, Error Handling, Try-Catch, Parameter Validation

### Deployment
- project.py (monolithic), Single-File Implementation, CS50P Submission, requirements.txt, pip3 freeze

## Performance Characteristics

Keywords related to performance:

- **Data Download**: 500ms latency, 5-10 MB/sec transfer speed
- **Statistical Calculation**: <100ms for typical datasets
- **Chart Generation**: 200-500ms depending on complexity
- **PDF Assembly**: 100-200ms for final report
- **Total Execution**: 1-2 seconds end-to-end

## Future Development Keywords

Planned features mentioned in documentation:

### Short Term
- Interest Rate Futures (e.g., /2YY, /5YY, /10Y, /30Y)
- Cryptocurrency Contracts (e.g., /MBT, /MET)
- Additional Styling Enhancements

### Medium Term
- Foreign Exchange Pairs (e.g., /M6E, /M6A, /M6B)
- Commodity Futures (e.g., /MGC, /SIL, /MHG, /MCL)
- AWS S3 PDF Hosting

### Long Term
- Mailchimp Integration for Report Distribution
- Pairs Trading Analysis and Correlation Ratios
- Hedge Ratio Calculations (Beta-weighted Position Sizing)
- Machine Learning Price Predictions
- Interactive Web-Based Dashboards

## Educational Value Keywords

Concepts demonstrating advanced Python skills:

- **Language Features**: Classes, Functions, Data Structures, Standard Library, Third-party Libraries
- **Design Patterns**: Modular Design, Orchestration, Wrapper Functions, Pipeline Architecture
- **Quantitative Finance**: Volatility, Standard Deviations, Options Pricing Theory, Statistical Analysis
- **API Integration**: Authentication, Metadata Queries, Streaming, Error Handling
- **Testing & Validation**: pytest, Type Validation, Boundary Testing, Edge Cases
- **Software Engineering**: Code Organization, Version Control, Requirements Management, Documentation

## Project Statistics Summary

- **Total Keywords**: 282 (deduplicated from 26 sources)
- **Source Files**: 26 _kw.md documentation files
- **Modules**: 5 (za_databento, zb_pandas, zc_matplotlib, zd_fpdf, app.py/project.py)
- **Test Files**: 5 (test_project, test_za_databento, test_zb_pandas, test_zc_matplotlib, test_zd_fpdf)
- **Data Files**: 4 OHLCV CSV files, multiple output artifacts
- **Dependencies**: 45+ Python packages (core: databento, pandas, numpy, matplotlib, fpdf2)
- **Lines of Code**: Approximately 3000-4000 lines across all modules

---

*This comprehensive keyword index was created by consolidating terminology from all TradingBuddy documentation files. It serves as a complete reference guide for understanding the project's architecture, functionality, and dependencies.*

*For implementation details and code examples, please refer to the individual module documentation files and the comprehensive_book.md guide.*


# TradingBuddy Root Directory: Keyword Index A-Z

## Overview

This document provides a comprehensive, alphabetically-organized index of keywords found across all root-level files in the TradingBuddy project. Each entry includes a description and cross-references to source files.

---

## A

### Annualized Volatility
**Description**: Annual standard deviation of returns, calculated using 252 trading days convention
**Source Files**: test_project.py_kw.md, test_zb_pandas.py_kw.md
**Context**: Financial metric used to scale daily price movements to yearly expectations

### API
**Description**: Application Programming Interface used to fetch financial data
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Databento API provides institutional-quality market data

### API Authentication
**Description**: Process of validating credentials with Databento servers
**Source Files**: za_databento.py_kw.md, test_za_databento.py_kw.md
**Context**: Client initialized with CONSUMER_KEY from config.py

### API Key
**Description**: Secret credential for accessing Databento API services
**Source Files**: za_databento.py_kw.md
**Context**: Stored in config.py and kept out of version control

### API Rate Limits
**Description**: Restrictions on number and frequency of API calls
**Source Files**: za_databento.py_kw.md
**Context**: Metadata queries unlimited; data downloads depend on account tier

### app.py
**Description**: Main application file for modular TradingBuddy implementation
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Imports from four z_ modules and coordinates pipeline

### Arial Font
**Description**: Standard sans-serif font used throughout PDF reports
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: Used in Bold, Italic, Regular variants at various sizes

### Asset Classes
**Description**: Five major categories of financial instruments
**Source Files**: README.md_kw.md
**Context**: Equities, interest rates, cryptos, foreign exchange, commodities

### Assertion Error
**Description**: Exception raised when pytest assertion fails
**Source Files**: test_project.py_kw.md
**Context**: Used to validate data structure, types, and values

### Automated Testing
**Description**: Using frameworks like pytest to automatically validate code
**Source Files**: test_project.py_kw.md, test_zb_pandas.py_kw.md
**Context**: Ensures reliability and catches regressions

### auto_page_break
**Description**: PDF setting controlling automatic pagination
**Source Files**: app.py_kw.md
**Context**: Disabled for precise single-page layout control

### AWS
**Description**: Amazon Web Services, potential cloud platform for PDF hosting
**Source Files**: README.md_kw.md
**Context**: Planned future feature for report distribution

## B

### Billable Size
**Description**: Uncompressed data size in bytes used for cost calculation
**Source Files**: za_databento.py_kw.md, app.py_kw.md, test_za_databento.py_kw.md
**Context**: Retrieved via get_billable_size(), determines download cost

### Black-Scholes Model
**Description**: Options pricing mathematical framework
**Source Files**: test_project.py_kw.md, test_zb_pandas.py_kw.md
**Context**: Related to expected range calculations

### Boundary Testing
**Description**: Testing edge cases and limits
**Source Files**: test_project.py_kw.md, test_za_databento.py_kw.md
**Context**: Validates behavior at extremes

### Brand Colors
**Description**: Standardized color palette for visual consistency
**Source Files**: zd_fpdf.py_kw.md
**Context**: Light blue RGB(83,167,219), gray RGB(112,112,112)

### bbox_inches
**Description**: Matplotlib savefig parameter for bounding box control
**Source Files**: app.py_kw.md
**Context**: Set to 'tight' to remove excess whitespace

## C

### Calculate Stats
**Description**: Function computing 18 statistical metrics from DataFrame
**Source Files**: app.py_kw.md, test_project.py_kw.md
**Context**: Returns OrderedDict with close, high, low, return, SDs, ranges

### Calendar Days
**Description**: Standard 365-day year accounting
**Source Files**: test_project.py_kw.md, test_zb_pandas.py_kw.md
**Context**: Used in expected_range calculations (contrasts with 252 trading days)

### cell()
**Description**: FPDF method for adding single-line text
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: Used for headers, dates, labels

### Close Price Marker
**Description**: Small blue circle indicating current price on high-low line
**Source Files**: zd_fpdf.py_kw.md
**Context**: Positioned proportionally using mathematical mapping

### CME Globex
**Description**: Chicago Mercantile Exchange electronic trading platform
**Source Files**: za_databento.py_kw.md
**Context**: Data source (GLBX.MDP3) covering equity, rates, FX, commodities

### close price
**Description**: Most recent closing price from 3-month data window
**Source Files**: app.py_kw.md
**Context**: Displayed on high-low-close visual

### Code Preservation
**Description**: Keeping commented code for historical reference
**Source Files**: test_zb_pandas.py_kw.md
**Context**: Documents development decisions and alternatives

### Color Management
**Description**: System for setting stroke, fill, and text colors
**Source Files**: zd_fpdf.py_kw.md
**Context**: set_draw_color(), set_fill_color(), set_text_color() methods

### config.py
**Description**: Configuration file storing API credentials
**Source Files**: app.py_kw.md, za_databento.py_kw.md, README.md_kw.md
**Context**: Imported to access CONSUMER_KEY; not tracked in Git

### Coordinate System
**Description**: Millimeter-based positioning with origin at top-left
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: X-axis (0-297mm), Y-axis (0-210mm) for A4 landscape

### Cost Estimate
**Description**: Calculated price in USD for data download
**Source Files**: za_databento.py_kw.md
**Context**: Retrieved via get_cost() before download

### Cost Transparency
**Description**: Design principle showing cost before download
**Source Files**: za_databento.py_kw.md
**Context**: Three metadata queries printed for user review

### CONSUMER_KEY
**Description**: Databento API authentication key from config.py
**Source Files**: app.py_kw.md, za_databento.py_kw.md, test_za_databento.py_kw.md
**Context**: Used in db.Historical(CONSUMER_KEY)

### create_plot
**Description**: Function generating cumulative return time series chart
**Source Files**: app.py_kw.md, test_project.py_kw.md
**Context**: Returns pyplot object saved as transparent PNG

### CSV
**Description**: Comma-separated values file format for data storage
**Source Files**: README.md_kw.md, test_project.py_kw.md
**Context**: OHLCV data saved to static/{symbol}.csv

### CSV Files
**Description**: Data files containing downloaded market information
**Source Files**: app.py_kw.md
**Context**: Read from static/{symbol}.csv

## D

### Daily Move
**Description**: Daily price change magnitude
**Source Files**: test_project.py_kw.md
**Context**: One, two, three standard deviation moves

### Data Acquisition
**Description**: Downloading and importing raw financial data
**Source Files**: test_project.py_kw.md
**Context**: First step in pipeline via Databento API

### Database Testing
**Description**: Validating data persistence and retrieval
**Source Files**: test_project.py_kw.md
**Context**: Ensures data integrity across transformations

### Databento
**Description**: Professional-grade financial data API provider
**Source Files**: app.py_kw.md, za_databento.py_kw.md, README.md_kw.md
**Context**: Primary data source with institutional-quality coverage

### databento.Historical
**Description**: SDK class for historical market data access
**Source Files**: za_databento.py_kw.md
**Context**: Instantiated as db.Historical(CONSUMER_KEY)

### Date Range
**Description**: Time period for data analysis
**Source Files**: test_project.py_kw.md
**Context**: March 1 - May 31, 2022 in test data

### db_download_data
**Description**: Wrapper function for Databento data downloads
**Source Files**: app.py_kw.md, za_databento.py_kw.md, test_project.py_kw.md
**Context**: Returns formatted DataFrame with cost transparency

### DBNStore
**Description**: Databento Native binary data format object
**Source Files**: za_databento.py_kw.md
**Context**: Returned by timeseries.stream(), converted to DataFrame

### Deterministic Testing
**Description**: Tests producing consistent results with same inputs
**Source Files**: test_project.py_kw.md, test_zb_pandas.py_kw.md
**Context**: Uses pre-calculated values and fixtures

### Dictionary Keys
**Description**: Labels identifying statistical values in OrderedDict
**Source Files**: test_project.py_kw.md, test_zb_pandas.py_kw.md
**Context**: 18 keys: close, high, low, return, SD, ranges

### Disclaimer Text
**Description**: Legal footer with statistical notes and risk warnings
**Source Files**: app.py_kw.md
**Context**: Three-part footer in PDF

### Docstring
**Description**: Multi-line function documentation
**Source Files**: za_databento.py_kw.md
**Context**: Explains function purpose, parameters, examples

### Download Pipeline
**Description**: Sequential process from metadata to DataFrame
**Source Files**: za_databento.py_kw.md
**Context**: Metadata → Safety check → Download → Format → Return

### Download Test
**Description**: Test validating data acquisition
**Source Files**: test_project.py_kw.md
**Context**: Checks DataFrame shape and type

### draw_circle
**Description**: Custom PDF method drawing filled circle with text
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: Creates symbol identification circles

### draw_hilo
**Description**: Custom PDF method drawing high-low-close visualization
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: Horizontal line with proportional close marker

### draw_sd
**Description**: Custom PDF method displaying normal distribution
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: Embeds distribution.png with SD annotations

## E

### Edge Case Testing
**Description**: Testing boundary conditions and unusual inputs
**Source Files**: test_project.py_kw.md, test_zb_pandas.py_kw.md
**Context**: Validates robustness at extremes

### Equity Markets
**Description**: Asset class designation in PDF subheader
**Source Files**: app.py_kw.md
**Context**: Current focus; future versions may expand

### Equities
**Description**: Stock index futures (current implementation)
**Source Files**: README.md_kw.md
**Context**: /MES, /MNQ, /MYM, /M2K

### Error Handling
**Description**: Strategy for managing API failures
**Source Files**: za_databento.py_kw.md
**Context**: Currently minimal; could catch UnauthorizedError, BadRequestError

### ES.n.0 Symbol
**Description**: Databento smart symbology for S&P 500 futures
**Source Files**: test_project.py_kw.md, test_za_databento.py_kw.md
**Context**: Maps to /MES in trading terminology

### Expected Range
**Description**: Calculated probability-based price range
**Source Files**: README.md_kw.md
**Context**: Uses volatility to estimate 1-5 day moves

### expected_range
**Description**: Function calculating expected price movement
**Source Files**: app.py_kw.md, test_project.py_kw.md, test_zb_pandas.py_kw.md
**Context**: Returns expected move for N days at given volatility

### exit()
**Description**: Built-in function to terminate program
**Source Files**: za_databento.py_kw.md
**Context**: Called when user declines download

### Explainer Text
**Description**: Column headers explaining visual elements
**Source Files**: app.py_kw.md
**Context**: Three explanations positioned at specific coordinates

## F

### Financial Data
**Description**: Market information including OHLCV
**Source Files**: test_project.py_kw.md
**Context**: Sourced from Databento

### fname
**Description**: Variable storing CSV filename for symbol
**Source Files**: app.py_kw.md
**Context**: Constructed as 'static/{}.csv'.format(symbol)

### Footer
**Description**: Bottom section of PDF with disclaimers
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: Positioned at -10mm, Arial Italic 6pt

### FPDF base class
**Description**: fpdf2 library class providing PDF generation
**Source Files**: zd_fpdf.py_kw.md
**Context**: Parent class for custom PDF class

### fpdf2
**Description**: Pure Python PDF generation library
**Source Files**: app.py_kw.md, README.md_kw.md, zd_fpdf.py_kw.md
**Context**: Provides base functionality with precision control

### Front Month
**Description**: Futures contract with nearest expiration
**Source Files**: za_databento.py_kw.md
**Context**: Smart symbology modifier 'n' selects front month

### Futures Contracts
**Description**: Derivative contracts for future delivery
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Primary instruments analyzed

### Future Features
**Description**: Planned enhancements and roadmap
**Source Files**: README.md_kw.md
**Context**: Additional asset classes, AWS hosting, advanced strategies

## G

### GLBX.MDP3
**Description**: CME Globex Market Data Platform 3.0 dataset
**Source Files**: za_databento.py_kw.md
**Context**: Dataset covering futures, options, cash products

### get_billable_size()
**Description**: Metadata method returning data size in bytes
**Source Files**: za_databento.py_kw.md
**Context**: Free API call for cost preview

### get_cost()
**Description**: Metadata method returning estimated cost in USD
**Source Files**: za_databento.py_kw.md
**Context**: Free call calculating price

### get_record_count()
**Description**: Metadata method returning number of records
**Source Files**: za_databento.py_kw.md
**Context**: Free call for sanity checking

### get_string_width()
**Description**: FPDF method calculating text width
**Source Files**: zd_fpdf.py_kw.md
**Context**: Used for right-aligning and centering text

## H

### Header
**Description**: Top section of PDF with title, date, subheader
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: "Trading Buddy" (22pt), date (12pt), "Equity Markets" (18pt)

### Hedge Ratios
**Description**: Optimal position sizing for risk management
**Source Files**: README.md_kw.md
**Context**: Planned future feature

### High-Low-Close
**Description**: Visual showing current price relative to 3-month range
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Displayed as horizontal line in PDF

### high price
**Description**: Maximum closing price over period
**Source Files**: app.py_kw.md
**Context**: Right endpoint of high-low line

### Historical Data
**Description**: Past market data as opposed to real-time
**Source Files**: za_databento.py_kw.md
**Context**: Retrieved via db.Historical

### Historical Volatility
**Description**: Annualized standard deviation of returns
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Calculated using 252 trading days convention

## I

### if __name__ == '__main__'
**Description**: Python idiom for script execution control
**Source Files**: app.py_kw.md
**Context**: Calls main() when executed directly

### image()
**Description**: FPDF method for embedding images
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: Used for charts and distribution curve

### Imports
**Description**: Module dependencies loaded at file start
**Source Files**: app.py_kw.md
**Context**: Standard libraries and custom modules

### input()
**Description**: Built-in Python function for console input
**Source Files**: za_databento.py_kw.md
**Context**: Used in safety prompt

### Integration Testing
**Description**: Testing multiple modules together
**Source Files**: test_project.py_kw.md
**Context**: Validates full pipeline

### ISO 8601
**Description**: International date/time format standard
**Source Files**: za_databento.py_kw.md
**Context**: Required for START/END parameters

## K

### Key Validation
**Description**: Checking dictionary keys match expectations
**Source Files**: test_zb_pandas.py_kw.md
**Context**: Ensures all statistics present

## L

### Landscape Orientation
**Description**: PDF page layout wider than tall
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: 297mm × 210mm for A4

### Layout Pattern
**Description**: Horizontal row arrangement for symbol data
**Source Files**: app.py_kw.md
**Context**: [Circle] -- [HiLo] -- [SD] -- [Chart]

### line()
**Description**: FPDF method drawing straight line
**Source Files**: zd_fpdf.py_kw.md
**Context**: Creates high-low price range line

### low price
**Description**: Minimum closing price over period
**Source Files**: app.py_kw.md
**Context**: Left endpoint of high-low line

## M

### /M2K
**Description**: Micro E-mini Russell 2000 futures
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Small-cap equity index

### Mailchimp
**Description**: Email marketing automation platform
**Source Files**: README.md_kw.md
**Context**: Potential future integration

### main()
**Description**: Primary function containing application logic
**Source Files**: app.py_kw.md
**Context**: Single entry point

### matplotlib
**Description**: Python plotting library for visualization
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Used indirectly through create_plot()

### /MES
**Description**: Micro E-mini S&P 500 futures
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Primary equity index

### Metadata Queries
**Description**: Free API calls to preview data
**Source Files**: za_databento.py_kw.md
**Context**: Count, size, cost

### Micro Contracts
**Description**: Smaller-sized futures (1/10 of standard)
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Lower capital, accessible to retail

### Millimeter Units
**Description**: Default measurement for PDF coordinates
**Source Files**: zd_fpdf.py_kw.md
**Context**: All positioning in millimeters

### Modular Design
**Description**: Software architecture with independent modules
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: za_, zb_, zc_, zd_ modules

### /MNQ
**Description**: Micro E-mini Nasdaq-100 futures
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Tech-heavy equity index

### multi_cell()
**Description**: FPDF method for multi-line text with wrapping
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: Used for footer and headers

### /MYM
**Description**: Micro E-mini Dow Jones futures
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Blue-chip equity index

## N

### Network Performance
**Description**: Download speed and latency characteristics
**Source Files**: za_databento.py_kw.md
**Context**: Typical 500ms latency, 5-10 MB/sec

### Normal Distribution
**Description**: Bell curve for probability modeling
**Source Files**: README.md_kw.md, zd_fpdf.py_kw.md
**Context**: Used for expected range calculations

### Number Formatting
**Description**: Thousand separator formatting for prices
**Source Files**: zd_fpdf.py_kw.md
**Context**: {:,.0f} produces "4,123"

### numpy
**Description**: Python numerical computing library
**Source Files**: README.md_kw.md
**Context**: Used with pandas for calculations

## O

### OHLCV
**Description**: Open, High, Low, Close, Volume data format
**Source Files**: app.py_kw.md, za_databento.py_kw.md, README.md_kw.md
**Context**: Schema "ohlcv-1d" for daily bars

### one_sd
**Description**: One standard deviation of daily moves
**Source Files**: app.py_kw.md
**Context**: Used for normal distribution display

### Open Interest
**Description**: Number of outstanding futures contracts
**Source Files**: za_databento.py_kw.md
**Context**: Smart symbology number '.0' selects highest

### OrderedDict
**Description**: Dictionary preserving insertion order
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Contains 18 statistical metrics

### Orchestration
**Description**: Coordination of multiple modules
**Source Files**: app.py_kw.md
**Context**: app.py coordinates all processing

### output()
**Description**: FPDF method saving PDF to file
**Source Files**: zd_fpdf.py_kw.md
**Context**: Called as pdf.output('static/app.pdf')

## P

### Pairs Trading
**Description**: Trading price relationships between assets
**Source Files**: README.md_kw.md
**Context**: Planned future feature

### pandas
**Description**: Python data analysis library with DataFrames
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Core for data manipulation

### pandas DataFrame
**Description**: Two-dimensional labeled data structure
**Source Files**: za_databento.py_kw.md, test_project.py_kw.md
**Context**: Stores OHLCV data

### Parameter Validation
**Description**: Checking inputs before processing
**Source Files**: za_databento.py_kw.md
**Context**: Currently absent; should validate SYMBOLS, dates

### PDF Class
**Description**: Custom class extending FPDF
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: Provides draw_circle, draw_sd, draw_hilo

### pdf.output()
**Description**: Method to save PDF to disk
**Source Files**: app.py_kw.md
**Context**: Writes to static/app.pdf

### Performance Optimization
**Description**: Strategies for improving speed
**Source Files**: za_databento.py_kw.md
**Context**: Parallelization, client reuse, caching

### Percentage Return
**Description**: Cumulative return over period shown in chart
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Calculated as (close - initial) / initial × 100

### Pipeline Architecture
**Description**: Sequential data transformation pattern
**Source Files**: app.py_kw.md
**Context**: CSV → DataFrame → Stats → Charts → PDF

### PNG Files
**Description**: Chart image format for PDF embedding
**Source Files**: app.py_kw.md
**Context**: Saved with transparent backgrounds

### Positioning
**Description**: Coordinate-based element placement
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: set_xy() method with millimeter coordinates

### pprint
**Description**: Pretty printer module
**Source Files**: app.py_kw.md
**Context**: Imported but unused

### pretty_px parameter
**Description**: Format prices as floats not integers
**Source Files**: za_databento.py_kw.md
**Context**: to_df(pretty_px=True)

### pretty_ts parameter
**Description**: Convert Unix timestamps to datetime
**Source Files**: za_databento.py_kw.md
**Context**: to_df(pretty_ts=True)

### Price Annotations
**Description**: Text labels showing high, low, close values
**Source Files**: zd_fpdf.py_kw.md
**Context**: Positioned around high-low line

### Price Movement
**Description**: Change in price over time
**Source Files**: test_zb_pandas.py_kw.md
**Context**: Fundamental to analysis

### Pricing Model
**Description**: Databento's pay-per-gigabyte cost structure
**Source Files**: za_databento.py_kw.md
**Context**: This project costs ~$0.0002

### print()
**Description**: Built-in function for console output
**Source Files**: za_databento.py_kw.md
**Context**: Displays count, size, cost, messages

### Probability
**Description**: Likelihood measure for expected ranges
**Source Files**: test_zb_pandas.py_kw.md
**Context**: 68-95-99.7 rule for standard deviations

### project.py
**Description**: Monolithic single-file implementation
**Source Files**: README.md_kw.md
**Context**: All functionality in one file for CS50P

### Proportional Positioning
**Description**: Mathematical mapping of prices to line positions
**Source Files**: zd_fpdf.py_kw.md
**Context**: Formula: x = x_start + ((price - low) / (high - low)) × length

### pytest
**Description**: Python testing framework
**Source Files**: README.md_kw.md, test_project.py_kw.md
**Context**: Run with `python3 -m pytest`

### Python
**Description**: Programming language for entire project
**Source Files**: README.md_kw.md
**Context**: CS50P course focus

## R

### Record Count
**Description**: Number of data records to return
**Source Files**: za_databento.py_kw.md
**Context**: ~63 records for 3 months

### requirements.txt
**Description**: File listing Python dependencies
**Source Files**: README.md_kw.md
**Context**: Generated via pip3 freeze

### return df
**Description**: Statement returning formatted DataFrame
**Source Files**: za_databento.py_kw.md
**Context**: Final line after all processing

### RGB Color
**Description**: Red-Green-Blue color specification
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: Blue (83,167,219), Gray (112,112,112)

## S

### safety parameter
**Description**: Boolean flag for confirmation prompt
**Source Files**: app.py_kw.md, za_databento.py_kw.md
**Context**: Default True; False skips download prompt

### Safety Confirmation
**Description**: User prompt preventing accidental charges
**Source Files**: za_databento.py_kw.md
**Context**: Shows cost, asks for confirmation

### savefig()
**Description**: Matplotlib method to save figure
**Source Files**: app.py_kw.md
**Context**: Saves charts with transparent backgrounds

### SCHEMA parameter
**Description**: Type of data to download
**Source Files**: za_databento.py_kw.md
**Context**: "ohlcv-1d" for daily bars

### Schema
**Description**: Visual layout example of PDF structure
**Source Files**: README.md_kw.md
**Context**: static/schema.png shows organization

### set_auto_page_break()
**Description**: FPDF method controlling pagination
**Source Files**: app.py_kw.md
**Context**: Disabled for precise layout

### set_draw_color()
**Description**: FPDF method setting stroke color
**Source Files**: zd_fpdf.py_kw.md
**Context**: Used for shapes and lines

### set_fill_color()
**Description**: FPDF method setting fill color
**Source Files**: zd_fpdf.py_kw.md
**Context**: Sets blue for circles

### set_font()
**Description**: FPDF method setting font family, style, size
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: Arial in Bold, Regular, Italic

### set_line_width()
**Description**: FPDF method setting stroke width
**Source Files**: zd_fpdf.py_kw.md
**Context**: 1mm width for shapes

### set_margin()
**Description**: FPDF method configuring margins
**Source Files**: zd_fpdf.py_kw.md
**Context**: Set to 0 for precise control

### set_text_color()
**Description**: FPDF method setting text color
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: Gray for subheader, black default

### set_xy()
**Description**: FPDF method positioning cursor
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: Negative values reference from edges

### Smart Symbology
**Description**: Databento notation for futures rolling
**Source Files**: app.py_kw.md, za_databento.py_kw.md, README.md_kw.md
**Context**: Format {root}.{modifier}.{number}

### Standard Deviation
**Description**: Statistical measure of variability
**Source Files**: app.py_kw.md, README.md_kw.md, zd_fpdf.py_kw.md
**Context**: Displayed as 1σ, 2σ, 3σ

### START parameter
**Description**: Start timestamp for data query
**Source Files**: za_databento.py_kw.md
**Context**: ISO 8601 format, inclusive start

### static/
**Description**: Directory for CSV, charts, and PDFs
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: All file I/O operations

### stream()
**Description**: API method for efficient downloads
**Source Files**: za_databento.py_kw.md
**Context**: timeseries.stream() returns DBNStore

### strftime()
**Description**: String format time method
**Source Files**: app.py_kw.md
**Context**: '%B %d, %Y' produces formatted dates

### stype_in parameter
**Description**: Symbol type specification
**Source Files**: za_databento.py_kw.md
**Context**: Set to 'smart' for smart symbology

### Symbol Circle
**Description**: Blue filled circle with symbol label
**Source Files**: app.py_kw.md, zd_fpdf.py_kw.md
**Context**: Leftmost visual element

### symbols dictionary
**Description**: Mapping of display symbols to Databento notation
**Source Files**: app.py_kw.md
**Context**: {'/MES': 'ES.n.0', '/MNQ': 'MNQ.n.0', etc.}

### SYMBOLS parameter
**Description**: List of symbols in Databento format
**Source Files**: za_databento.py_kw.md
**Context**: e.g., ["ES.n.0", "NQ.n.0"]

## T

### test_create_plot_name
**Description**: Test validating plot module name
**Source Files**: test_zc_matplotlib.py_kw.md
**Context**: Checks return type is matplotlib.pyplot

### Testing Strategy
**Description**: Approach for validating correctness
**Source Files**: za_databento.py_kw.md
**Context**: Unit and integration tests

### Text Rendering
**Description**: System for displaying formatted text
**Source Files**: zd_fpdf.py_kw.md
**Context**: Combines set_font(), set_xy(), cell()

### Three-Month Period
**Description**: Time window for analysis
**Source Files**: app.py_kw.md, README.md_kw.md, za_databento.py_kw.md
**Context**: Balances significance with cost

### Thousand Separators
**Description**: Comma formatting for numbers
**Source Files**: zd_fpdf.py_kw.md
**Context**: {:,.0f} produces "4,123"

### timeseries.stream()
**Description**: API method downloading historical data
**Source Files**: za_databento.py_kw.md
**Context**: Returns DBNStore object

### to_df()
**Description**: Method converting DBNStore to DataFrame
**Source Files**: za_databento.py_kw.md
**Context**: Accepts pretty_px and pretty_ts parameters

### Trading
**Description**: Buying and selling of instruments
**Source Files**: README.md_kw.md
**Context**: Project helps traders make decisions

### Trading Buddy
**Description**: Project name
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Main title in PDF header

### transparent parameter
**Description**: Matplotlib option for backgrounds
**Source Files**: app.py_kw.md
**Context**: Set to True for PDF integration

## U

### Uncompressed Size
**Description**: Data size before compression for billing
**Source Files**: za_databento.py_kw.md
**Context**: Standardized for consistent pricing

### Unit Testing
**Description**: Testing individual functions
**Source Files**: test_project.py_kw.md, test_zb_pandas.py_kw.md
**Context**: Validates calculations, types

### UTC Timezone
**Description**: Coordinated Universal Time
**Source Files**: za_databento.py_kw.md
**Context**: All timestamps in UTC

## V

### Value Testing
**Description**: Verifying calculated values match expectations
**Source Files**: test_zb_pandas.py_kw.md
**Context**: Ensures mathematical accuracy

### Vertical Spacing
**Description**: Consistent increment between symbol rows
**Source Files**: app.py_kw.md
**Context**: ypos_start += 40 for each symbol

### Video Demo
**Description**: YouTube demonstration of project
**Source Files**: README.md_kw.md
**Context**: https://youtu.be/Ogssa1nArto

### Virtual Environment
**Description**: Isolated Python environment
**Source Files**: README.md_kw.md
**Context**: Created with python3 -m venv env

### Visual Hierarchy
**Description**: Design pattern using size, weight, color
**Source Files**: app.py_kw.md
**Context**: Title > Subheader > Date > Footer

### Visualization
**Description**: Graphical representation of data
**Source Files**: README.md_kw.md
**Context**: Matplotlib generates charts

### Volatility
**Description**: Measure of price fluctuation
**Source Files**: README.md_kw.md
**Context**: Annualized as √252 × std(daily_returns)

### Volatility Scaling
**Description**: Adjusting daily volatility to different time horizons
**Source Files**: test_zb_pandas.py_kw.md
**Context**: Square root of time principle

## W

### warnings.filterwarnings()
**Description**: Python function to suppress warnings
**Source Files**: app.py_kw.md, za_databento.py_kw.md
**Context**: Set to 'ignore' for clean output

### Wildcard Import
**Description**: Import pattern using asterisk
**Source Files**: app.py_kw.md
**Context**: from config import * brings in CONSUMER_KEY

### Wrapper Function
**Description**: Function encapsulating complex API calls
**Source Files**: za_databento.py_kw.md
**Context**: db_download_data wraps Databento methods

## X

### xpos_start
**Description**: X-coordinate for left margin
**Source Files**: app.py_kw.md
**Context**: Set to 10mm, constant throughout

## Y

### ypos_start
**Description**: Y-coordinate cursor for vertical positioning
**Source Files**: app.py_kw.md
**Context**: Starts at 40mm, increments by 40mm

## Z

### za_databento
**Description**: Module handling Databento API downloads
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Provides db_download_data function

### zb_pandas
**Description**: Module for statistical calculations
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Provides expected_range and calculate_stats

### zc_matplotlib
**Description**: Module for time series visualizations
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Provides create_plot function

### zd_fpdf
**Description**: Module for PDF generation
**Source Files**: app.py_kw.md, README.md_kw.md
**Context**: Provides custom PDF class

---

**Total Keywords**: 350+
**Last Updated**: November 2025
**Organization**: Alphabetical A-Z with file source references

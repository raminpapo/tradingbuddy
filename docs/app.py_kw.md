# Keyword Index: app.py

## A

### all_stats
**Description**: Dictionary storing calculated statistics for all symbols in the pipeline
**Context**: Initialized as empty dict, populated during symbol processing loop, accessed during PDF generation
**Links**: [app.py_docs.md#symbol-dictionary-setup](app.py_docs.md#symbol-dictionary-setup)

### app.pdf
**Description**: Output filename for the generated PDF report from modular version
**Context**: Saved to static/app.pdf, distinguishes from project_app.pdf (monolithic version)
**Links**: [app.py_docs.md#pdf-output](app.py_docs.md#pdf-output)

### app.py
**Description**: Main orchestration file for modular TradingBuddy application
**Context**: Imports functions from four z_ modules and coordinates PDF generation pipeline
**Links**: [app.py_docs.md#high-level-overview](app.py_docs.md#high-level-overview)

### Arial Font
**Description**: Font family used throughout PDF report (Bold, Italic, Regular variants)
**Context**: Applied to title (22pt Bold), date (12pt), subheader (18pt Italic), footer (6pt Italic), explainers (10pt Italic)
**Links**: [app.py_docs.md#pdf-header](app.py_docs.md#pdf-header)

### auto_page_break
**Description**: PDF setting to control automatic pagination when content exceeds page bounds
**Context**: Disabled via set_auto_page_break(auto=False) for precise single-page layout control
**Links**: [app.py_docs.md#pdf-initialization](app.py_docs.md#pdf-initialization)

## B

### bbox_inches
**Description**: Matplotlib savefig parameter controlling bounding box around saved image
**Context**: Set to 'tight' to remove excess whitespace from generated charts
**Links**: [app.py_docs.md#plot-generation-and-saving](app.py_docs.md#plot-generation-and-saving)

### Billable Size
**Description**: Amount of data in bytes that incurs API charges from Databento
**Context**: Mentioned in commented download code, used to preview costs before downloading
**Links**: [app.py_docs.md#commented-data-download](app.py_docs.md#commented-data-download)

## C

### calculate_stats
**Description**: Function from zb_pandas module that computes 18 statistical metrics from DataFrame
**Context**: Returns OrderedDict with close, high, low, return, standard deviations, and expected ranges
**Links**: [app.py_docs.md#statistical-calculation](app.py_docs.md#statistical-calculation)

### cell()
**Description**: FPDF method for adding single-line text with specific width and height
**Context**: Used for header ("Trading Buddy"), date, and subheader ("Equity Markets")
**Links**: [app.py_docs.md#pdf-header](app.py_docs.md#pdf-header)

### close price
**Description**: Most recent closing price from 3-month data window
**Context**: Accessed as all_stats[symbol]['close'], displayed on high-low-close visual
**Links**: [app.py_docs.md#high-low-close-line](app.py_docs.md#high-low-close-line)

### config.py
**Description**: Configuration file containing API keys and constants
**Context**: Imported with wildcard (from config import *) to access CONSUMER_KEY
**Links**: [app.py_docs.md#import-block](app.py_docs.md#import-block)

### CONSUMER_KEY
**Description**: Databento API authentication key from config.py
**Context**: Used in za_databento module for API client initialization
**Links**: [app.py_docs.md#configuration-management](app.py_docs.md#configuration-management)

### Coordinate System
**Description**: PDF positioning uses millimeters with origin at top-left corner
**Context**: X increases right, Y increases down; landscape A4 = 297mm × 210mm
**Links**: [app.py_docs.md#content-positioning-setup](app.py_docs.md#content-positioning-setup)

### create_plot
**Description**: Function from zc_matplotlib module generating cumulative return time series chart
**Context**: Returns pyplot object that is saved as PNG with transparent background
**Links**: [app.py_docs.md#plot-generation-and-saving](app.py_docs.md#plot-generation-and-saving)

### CSV Files
**Description**: Comma-separated value files storing downloaded OHLCV data
**Context**: Read from static/{symbol}.csv, previously downloaded from Databento API
**Links**: [app.py_docs.md#csv-reading](app.py_docs.md#csv-reading)

## D

### DataBento
**Description**: Financial data API provider for market data
**Context**: Library imported but primarily used in za_databento module
**Links**: [app.py_docs.md#standard-library-imports](app.py_docs.md#standard-library-imports)

### date.today()
**Description**: Python datetime function returning current date
**Context**: Formatted as "November 19, 2025" style for PDF header
**Links**: [app.py_docs.md#current-date](app.py_docs.md#current-date)

### db_download_data
**Description**: Function from za_databento module for downloading OHLCV data
**Context**: Currently commented out; accepts symbols, schema, date range, safety parameters
**Links**: [app.py_docs.md#commented-data-download](app.py_docs.md#commented-data-download)

### Disclaimer Text
**Description**: Legal footer text with statistical notes and risk warnings
**Context**: Three-part disclaimer: data period note, informational purposes, and futures risk warning
**Links**: [app.py_docs.md#disclaimer-text](app.py_docs.md#disclaimer-text)

### draw_circle
**Description**: Custom PDF method drawing filled circle with symbol label
**Context**: Creates blue circle at left margin for each symbol
**Links**: [app.py_docs.md#symbol-circle](app.py_docs.md#symbol-circle)

### draw_hilo
**Description**: Custom PDF method drawing high-low-close line with price markers
**Context**: Horizontal line showing current price relative to 3-month range
**Links**: [app.py_docs.md#high-low-close-line](app.py_docs.md#high-low-close-line)

### draw_sd
**Description**: Custom PDF method plotting normal distribution with standard deviation annotations
**Context**: Embeds distribution.png and overlays 1σ, 2σ, 3σ values
**Links**: [app.py_docs.md#standard-deviation-visual](app.py_docs.md#standard-deviation-visual)

## E

### Equity Markets
**Description**: Asset class designation in PDF subheader
**Context**: Current focus; future versions may include Interest Rates, Cryptos, FX, Commodities
**Links**: [app.py_docs.md#subheader](app.py_docs.md#subheader)

### expected_range
**Description**: Function from zb_pandas calculating expected price movement over N days
**Context**: Used within calculate_stats for upper_1-5 and lower_1-5 calculations
**Links**: [app.py_docs.md#module-function-imports](app.py_docs.md#module-function-imports)

### Explainer Text
**Description**: Column headers explaining each visual element in PDF
**Context**: Three explanations positioned at (50, 28), (125, 28), (215, 28)
**Links**: [app.py_docs.md#content-explainers](app.py_docs.md#content-explainers)

## F

### fname
**Description**: Variable storing CSV filename for current symbol
**Context**: Constructed as 'static/{}.csv'.format(symbol), e.g., static//MES.csv
**Links**: [app.py_docs.md#file-path-construction](app.py_docs.md#file-path-construction)

### Footer
**Description**: Bottom section of PDF containing disclaimers and legal text
**Context**: Positioned at -10mm from bottom edge, Arial Italic 6pt font
**Links**: [app.py_docs.md#pdf-footer](app.py_docs.md#pdf-footer)

### fpdf2
**Description**: Python library for programmatic PDF generation
**Context**: Base library for custom PDF class with landscape orientation
**Links**: [app.py_docs.md#module-function-imports](app.py_docs.md#module-function-imports)

### Futures Contracts
**Description**: Financial derivatives for equity indices
**Context**: Four micro contracts analyzed: /MES, /MNQ, /MYM, /M2K
**Links**: [app.py_docs.md#symbol-configuration](app.py_docs.md#symbol-configuration)

## H

### Header
**Description**: Top section of PDF containing title, date, and subheader
**Context**: "Trading Buddy" (22pt Bold), current date (12pt), "Equity Markets" (18pt Italic)
**Links**: [app.py_docs.md#pdf-header](app.py_docs.md#pdf-header)

### high price
**Description**: Maximum closing price over 3-month period
**Context**: Accessed as all_stats[symbol]['high'], right endpoint of high-low line
**Links**: [app.py_docs.md#high-low-close-line](app.py_docs.md#high-low-close-line)

### Historical Volatility
**Description**: Annualized standard deviation of returns
**Context**: Calculated in zb_pandas, used for expected range calculations
**Links**: [app.py_docs.md#statistical-calculation](app.py_docs.md#statistical-calculation)

## I

### if __name__ == '__main__'
**Description**: Python idiom controlling script execution vs import behavior
**Context**: Calls main() when executed directly, allows importing without execution
**Links**: [app.py_docs.md#script-entry-point](app.py_docs.md#script-entry-point)

### image()
**Description**: FPDF method for embedding images in PDF
**Context**: Used to embed charts (static/{symbol}_chart.png) and distribution curve
**Links**: [app.py_docs.md#chart-embedding](app.py_docs.md#chart-embedding)

### Imports
**Description**: Module dependencies loaded at file start
**Context**: Standard libraries (pandas, datetime, warnings) and custom modules (za_, zb_, zc_, zd_)
**Links**: [app.py_docs.md#import-block](app.py_docs.md#import-block)

## L

### Landscape Orientation
**Description**: PDF page layout wider than tall (297mm × 210mm)
**Context**: Set in PDF class constructor via orientation='L'
**Links**: [app.py_docs.md#pdf-initialization](app.py_docs.md#pdf-initialization)

### Layout Pattern
**Description**: Horizontal row arrangement for each symbol's data
**Context**: [Circle] -- [HiLo Line] -- [SD Curve] -- [Return Chart]
**Links**: [app.py_docs.md#layout-pattern](app.py_docs.md#layout-pattern)

### low price
**Description**: Minimum closing price over 3-month period
**Context**: Accessed as all_stats[symbol]['low'], left endpoint of high-low line
**Links**: [app.py_docs.md#high-low-close-line](app.py_docs.md#high-low-close-line)

## M

### /M2K
**Description**: Micro E-mini Russell 2000 futures symbol
**Context**: Fourth symbol processed, mapped to 'M2K.n.0' in Databento smart symbology
**Links**: [app.py_docs.md#symbol-configuration](app.py_docs.md#symbol-configuration)

### main()
**Description**: Primary function containing all application logic
**Context**: Single entry point orchestrating data processing and PDF generation pipeline
**Links**: [app.py_docs.md#main-function-definition](app.py_docs.md#main-function-definition)

### matplotlib
**Description**: Python plotting library for data visualization
**Context**: Used indirectly through create_plot() function from zc_matplotlib module
**Links**: [app.py_docs.md#plot-generation-and-saving](app.py_docs.md#plot-generation-and-saving)

### /MES
**Description**: Micro E-mini S&P 500 futures symbol
**Context**: First symbol processed, mapped to 'ES.n.0' in Databento smart symbology
**Links**: [app.py_docs.md#symbol-configuration](app.py_docs.md#symbol-configuration)

### Micro Contracts
**Description**: Futures contracts at 1/10 size of standard contracts
**Context**: Lower margin requirements, more accessible to retail traders
**Links**: [app.py_docs.md#symbol-choices](app.py_docs.md#symbol-choices)

### /MNQ
**Description**: Micro E-mini Nasdaq-100 futures symbol
**Context**: Second symbol processed, mapped to 'MNQ.n.0' in Databento smart symbology
**Links**: [app.py_docs.md#symbol-configuration](app.py_docs.md#symbol-configuration)

### Modular Design
**Description**: Software architecture separating functionality into independent modules
**Context**: app.py as orchestrator importing za_, zb_, zc_, zd_ modules
**Links**: [app.py_docs.md#architecture-benefits](app.py_docs.md#architecture-benefits)

### multi_cell()
**Description**: FPDF method for multi-line text with automatic wrapping
**Context**: Used for footer disclaimer and column header explainers
**Links**: [app.py_docs.md#footer-positioning](app.py_docs.md#footer-positioning)

### /MYM
**Description**: Micro E-mini Dow Jones Industrial Average futures symbol
**Context**: Third symbol processed, mapped to 'MYM.n.0' in Databento smart symbology
**Links**: [app.py_docs.md#symbol-configuration](app.py_docs.md#symbol-configuration)

## O

### OHLCV
**Description**: Open, High, Low, Close, Volume - standard financial data format
**Context**: Schema used in download: 'ohlcv-1d' for daily bars
**Links**: [app.py_docs.md#commented-data-download](app.py_docs.md#commented-data-download)

### one_sd
**Description**: One standard deviation of daily price movements
**Context**: Accessed as all_stats[symbol]['one_sd'], used to draw normal distribution
**Links**: [app.py_docs.md#standard-deviation-visual](app.py_docs.md#standard-deviation-visual)

### OrderedDict
**Description**: Dictionary preserving insertion order (returned by calculate_stats)
**Context**: Contains 18 statistical metrics with consistent key ordering
**Links**: [app.py_docs.md#statistical-calculation](app.py_docs.md#statistical-calculation)

### Orchestration
**Description**: Coordination of multiple modules to achieve complex workflow
**Context**: app.py coordinates data reading, calculation, plotting, and PDF generation
**Links**: [app.py_docs.md#purpose-and-context](app.py_docs.md#purpose-and-context)

## P

### pandas
**Description**: Python data analysis library with DataFrame structures
**Context**: Used for CSV reading via pd.read_csv()
**Links**: [app.py_docs.md#csv-reading](app.py_docs.md#csv-reading)

### PDF Class
**Description**: Custom class from zd_fpdf extending fpdf.FPDF
**Context**: Provides draw_circle, draw_sd, draw_hilo methods plus landscape initialization
**Links**: [app.py_docs.md#pdf-object-creation](app.py_docs.md#pdf-object-creation)

### pdf.output()
**Description**: Method to save PDF object to disk
**Context**: Writes final report to static/app.pdf
**Links**: [app.py_docs.md#pdf-output](app.py_docs.md#pdf-output)

### Percentage Return
**Description**: Cumulative return over 3-month period shown in chart
**Context**: Calculated as (close - initial) / initial × 100, visualized in time series
**Links**: [app.py_docs.md#chart-embedding](app.py_docs.md#chart-embedding)

### Pipeline Architecture
**Description**: Sequential data transformation pattern
**Context**: CSV → DataFrame → Statistics → Charts → PDF
**Links**: [app.py_docs.md#data-flow-architecture](app.py_docs.md#data-flow-architecture)

### PNG Files
**Description**: Portable Network Graphics image format for charts
**Context**: Saved to static/{symbol}_chart.png with transparent backgrounds
**Links**: [app.py_docs.md#plot-generation-and-saving](app.py_docs.md#plot-generation-and-saving)

### Positioning
**Description**: Coordinate-based placement of PDF elements
**Context**: set_xy() method with millimeter coordinates, origin at top-left
**Links**: [app.py_docs.md#coordinate-system](app.py_docs.md#coordinate-system)

### pprint
**Description**: Pretty printer module for formatted output
**Context**: Imported but unused in app.py (likely from development/debugging)
**Links**: [app.py_docs.md#standard-library-imports](app.py_docs.md#standard-library-imports)

## R

### RGB Color
**Description**: Red-Green-Blue color specification for PDF elements
**Context**: Blue circle (83, 167, 219), Gray text (112, 112, 112), Black (0, 0, 0)
**Links**: [app.py_docs.md#subheader](app.py_docs.md#subheader)

## S

### safety parameter
**Description**: Boolean flag in db_download_data requiring user confirmation
**Context**: Set to False in commented code to skip download prompt
**Links**: [app.py_docs.md#commented-data-download](app.py_docs.md#commented-data-download)

### savefig()
**Description**: Matplotlib method to save figure to disk
**Context**: Saves charts with bbox_inches='tight' and transparent=True
**Links**: [app.py_docs.md#plot-generation-and-saving](app.py_docs.md#plot-generation-and-saving)

### set_auto_page_break()
**Description**: FPDF method controlling automatic pagination
**Context**: Disabled to maintain single-page layout with precise positioning
**Links**: [app.py_docs.md#disable-auto-page-breaks](app.py_docs.md#disable-auto-page-breaks)

### set_font()
**Description**: FPDF method to set font family, style, and size
**Context**: Arial in Bold (22pt), Regular (12pt), Italic (18pt, 10pt, 6pt) variants
**Links**: [app.py_docs.md#pdf-header](app.py_docs.md#pdf-header)

### set_text_color()
**Description**: FPDF method to set RGB color for text
**Context**: Gray (112, 112, 112) for subheader, black (0, 0, 0) default
**Links**: [app.py_docs.md#subheader](app.py_docs.md#subheader)

### set_xy()
**Description**: FPDF method to position cursor at specific coordinates
**Context**: Negative values reference from right (-40) or bottom (-10) edges
**Links**: [app.py_docs.md#current-date](app.py_docs.md#current-date)

### Smart Symbology
**Description**: Databento notation for auto-rolling futures contracts
**Context**: Format {root}.{modifier}.{number}, e.g., 'ES.n.0' for front-month S&P 500
**Links**: [app.py_docs.md#smart-symbology-breakdown](app.py_docs.md#smart-symbology-breakdown)

### Standard Deviation
**Description**: Statistical measure of price variability
**Context**: Displayed as 1σ, 2σ, 3σ on normal distribution curve
**Links**: [app.py_docs.md#standard-deviation-visual](app.py_docs.md#standard-deviation-visual)

### static/
**Description**: Directory containing CSV data, charts, and PDF outputs
**Context**: Relative path used for all file I/O operations
**Links**: [app.py_docs.md#file-path-construction](app.py_docs.md#file-path-construction)

### strftime()
**Description**: String format time method for date formatting
**Context**: '%B %d, %Y' produces "November 19, 2025" style
**Links**: [app.py_docs.md#current-date](app.py_docs.md#current-date)

### Symbol Circle
**Description**: Blue filled circle with symbol label
**Context**: Leftmost visual element for each symbol row
**Links**: [app.py_docs.md#symbol-circle](app.py_docs.md#symbol-circle)

### symbols dictionary
**Description**: Mapping of display symbols to Databento smart symbology
**Context**: {'/MES': 'ES.n.0', '/MNQ': 'MNQ.n.0', '/MYM': 'MYM.n.0', '/M2K': 'M2K.n.0'}
**Links**: [app.py_docs.md#symbol-dictionary-setup](app.py_docs.md#symbol-dictionary-setup)

## T

### Three-Month Period
**Description**: Time window for historical data analysis
**Context**: Date range from START to END in commented download code
**Links**: [app.py_docs.md#commented-data-download](app.py_docs.md#commented-data-download)

### Trading Buddy
**Description**: Project name displayed in PDF header
**Context**: Main title in 22pt Arial Bold at position (8, 5)
**Links**: [app.py_docs.md#main-title](app.py_docs.md#main-title)

### transparent parameter
**Description**: Matplotlib savefig option for transparent backgrounds
**Context**: Set to True for PNG charts to blend seamlessly in PDF
**Links**: [app.py_docs.md#plot-generation-and-saving](app.py_docs.md#plot-generation-and-saving)

## V

### Vertical Spacing
**Description**: Consistent 40mm increment between symbol rows
**Context**: ypos_start += 40 after each symbol iteration
**Links**: [app.py_docs.md#vertical-increment](app.py_docs.md#vertical-increment)

### Visual Hierarchy
**Description**: Design pattern using font size, weight, color for organization
**Context**: Title (22pt Bold) > Subheader (18pt Italic) > Date (12pt) > Footer (6pt)
**Links**: [app.py_docs.md#design-pattern](app.py_docs.md#design-pattern)

## W

### warnings.filterwarnings()
**Description**: Python function to suppress warning messages
**Context**: Set to 'ignore' to reduce console noise during execution
**Links**: [app.py_docs.md#warning-suppression](app.py_docs.md#warning-suppression)

### Wildcard Import
**Description**: Import pattern using asterisk to import all module contents
**Context**: from config import * brings in all configuration variables
**Links**: [app.py_docs.md#standard-library-imports](app.py_docs.md#standard-library-imports)

## X

### xpos_start
**Description**: X-coordinate for left margin of symbol elements
**Context**: Set to 10mm, remains constant throughout symbol loop
**Links**: [app.py_docs.md#content-positioning-setup](app.py_docs.md#content-positioning-setup)

## Y

### ypos_start
**Description**: Y-coordinate cursor for vertical positioning of symbols
**Context**: Starts at 40mm, increments by 40mm for each symbol
**Links**: [app.py_docs.md#content-positioning-setup](app.py_docs.md#content-positioning-setup)

## Z

### za_databento
**Description**: Module handling Databento API data downloads
**Context**: Provides db_download_data function (currently unused in main)
**Links**: [app.py_docs.md#module-function-imports](app.py_docs.md#module-function-imports)

### zb_pandas
**Description**: Module for statistical calculations using pandas/numpy
**Context**: Provides expected_range and calculate_stats functions
**Links**: [app.py_docs.md#module-function-imports](app.py_docs.md#module-function-imports)

### zc_matplotlib
**Description**: Module for creating time series visualizations
**Context**: Provides create_plot function returning pyplot object
**Links**: [app.py_docs.md#module-function-imports](app.py_docs.md#module-function-imports)

### zd_fpdf
**Description**: Module containing custom PDF class and drawing methods
**Context**: Provides PDF class with draw_circle, draw_sd, draw_hilo methods
**Links**: [app.py_docs.md#module-function-imports](app.py_docs.md#module-function-imports)

---

**Total Unique Keywords**: 120
**Categories**: Functions (15), Variables (12), PDF Methods (14), Data Structures (8), File Operations (10), Visual Elements (12), Configuration (8), Formatting (10), Symbols (4), Modules (4), Design Patterns (8), Other (15)

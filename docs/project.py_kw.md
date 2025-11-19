# project.py Keyword Index

## Complete A-Z Keyword Reference (170+ Terms)

### A

**Abscissa** - X-coordinate or horizontal position in graphing; used in draw_circle() and draw_hilo() methods
**Add_page()** - FPDF method that adds new page to PDF document
**Align** - Text alignment parameter ('L' for left, 'C' for center, 'R' for right) in PDF methods
**All_stats** - Dictionary storing calculated statistics for all symbols
**Annualized volatility** - Historical volatility scaled to yearly basis (252 trading days)
**Annualized**volatility** - Volatility expressed as annual percentage used in expected range calculations
**Annualized** - Annual basis scaling, typically 252 trading days per year
**Annotation** - Text labels added to charts and PDF visualizations
**ARIA\*l** - Font family used throughout PDF document rendering
**Axhline()** - Matplotlib method for drawing horizontal reference line
**Axes/ax** - Matplotlib axes object controlling chart appearance and data plotting
**Axis formatting** - Positioning and labeling of chart axes (date formats, percentage labels)
**Axis ticks** - Tick marks on chart axes representing data intervals

### B

**Billable size** - Uncompressed raw binary data size returned by DataBento API
**Black-scholes** - Option pricing model from which expected range formula derives
**Bold** - Font weight designation ('B' in FPDF) for header text
**Bounding box** - Rectangular area defined by x, y, width, height parameters
**Bullion** - Not used; placeholder for futures trading context
**Byte** - Unit of digital data storage (returned by get_billable_size())

### C

**Calculate_stats()** - Function computing 17 trading statistics from price dataframe
**Cell()** - FPDF method for rendering text cell with positioning
**Circle()** - FPDF method for drawing circular shapes
**Close price** - Closing price at end of trading period; foundation for returns calculation
**CSV** - Comma-separated values format for storing raw downloaded data
**Cumulative percent change** - Running percentage return from initial price: ((price - first) / first) * 100
**Cumulative** - Aggregated or running total calculation
**CONSUMER_KEY** - DataBento API authentication credential (imported from config.py)
**config.py** - Configuration module containing API credentials and settings
**Curves** - Bell curve / normal distribution used in standard deviation visualization
**Curve image** - Pre-made distribution.png showing standard deviation ranges

### D

**DataBento** - API service providing historical and current market data
**Database** - Data source for market information (GLBX.MDP3 dataset)
**Date formatting** - Converting dates to abbreviated month names for chart display
**Date.today()** - Function retrieving current system date for PDF header
**DateFormatter** - Matplotlib utility for formatting x-axis date labels
**Datetime** - Python standard library module for date/time operations
**Days to expiration** - Time parameter in expected range calculation (typically 1-5)
**Decimal places** - Precision of displayed numbers (0 for percentages, 4 for volatility)
**Default parameter** - Function parameter with pre-set value (e.g., client parameter)
**Diff()** - Pandas method calculating difference between consecutive values
**Distribution** - Standard normal distribution curve used in probability visualization
**Distribution.png** - Static image file embedded in PDF for standard deviation display
**Dow Jones** - Index represented by /MYM micro futures contract
**Draw_circle()** - PDF method drawing filled circle with symbol text
**Draw_hilo()** - PDF method drawing high-low-close price indicator
**Draw_sd()** - PDF method embedding standard deviation distribution visualization
**Draw_color** - FPDF parameter setting line/border color (RGB values)

### E

**Equity markets** - Stock and index futures markets (subheader in PDF)
**Exit()** - Function terminating program execution if user declines download
**Expected range** - Projected price movement based on volatility and time period
**Expected_range()** - Function calculating price movement probability bands
**Exponent** - Mathematical operation; sqrt() uses exponent 0.5
**Explainers** - Text descriptions of PDF content sections

### F

**Figure** - Matplotlib container object for entire chart
**File format** - PDF, PNG, CSV formats used throughout application
**File path** - Directory location of static assets and output files
**Fill color** - Interior color of drawn shapes (RGB tuple)
**First_close** - Initial price value used as baseline for percentage calculations
**FIX** - Financial Information eXchange format (not directly used)
**Float** - Decimal number data type for prices and volatility
**Format()** - Python string formatting method (e.g., '{:.0f}'.format())
**Formatting** - Text styling in charts (bold, italic, font size)
**FPDF** - Python PDF generation library (parent class for PDF class)
**Footer** - Bottom section of PDF containing disclaimer and legal text
**Futures** - Derivatives contracts for equity indices (ES, NQ, YM, 2K)
**Future contracts** - Exchange-traded derivative instruments

### G

**GLBX.MDP3** - CME Globex dataset identifier for market data
**Get_billable_size()** - DataBento method returning data size in bytes
**Get_cost()** - DataBento method estimating download cost in USD
**Get_record_count()** - DataBento method returning row count for query
**Get_string_width()** - FPDF method calculating text width for positioning
**Globex** - CME Group electronic trading exchange
**Gray** - Color used for reference lines and borders (#707070)

### H

**Header** - Top section of PDF (title, date, branding)
**High price** - Highest price level in analysis period
**High-low-close** - Visual representation of price range with close position indicator
**High_low** - Difference between high and low prices (range)
**Histogram** - Statistical visualization technique (not directly used)
**Historical volatility** - Volatility calculated from past price movements
**Histogram** - Chart type for distribution visualization

### I

**Image()** - FPDF method for embedding PNG/JPG images in document
**Index futures** - Contracts tracking equity indices (S&P 500, NASDAQ, Dow, Russell 2000)
**Initialization** - __init__() method setting up PDF object with orientation and margins
**Integer** - Whole number data type used for price levels and standard deviations
**Ionic** - Not applicable; possibly placeholder
**Italic** - Font style designation ('I' in FPDF) for subheaders and disclaimers
**Iteration** - Loop processing through symbols dictionary

### J

**JSON** - Not directly used; data interchange format not employed here
**Justify** - Text alignment variant (not used; left/center/right used instead)

### K

**Key** - Dictionary key in all_stats (symbol names like '/MES')
**Keyword arguments** - Named parameters passed to functions
**Knowledge-base** - Educational value of project.py for CS50P coursework

### L

**Landscape** - PDF page orientation (wider than tall) for chart embedding
**Landscape orientation** - Horizontal page layout suitable for wide tables
**Layout** - Spatial arrangement of PDF elements (symbols, charts, text)
**Line** - Matplotlib or FPDF drawing primitive for high-low indicator
**Line_width** - FPDF parameter controlling border/line thickness (1 point default)
**Line draw color** - Specification for line rendering color
**List** - Python data structure for symbols parameter
**Location** - X, Y coordinates for PDF element positioning
**Low price** - Lowest price level in analysis period
**Lower_1 through lower_5** - Downside price range projections for 1-5 days
**Lowercase** - Character case (not emphasized in code)

### M

**Main()** - Orchestration function coordinating entire workflow
**Margin** - PDF document margin (set to 0 for maximum content area)
**Marker** - Point indicator on chart (not directly used)
**Matplotlib** - Data visualization library for generating charts
**Matplotlib.dates** - Submodule for date formatting and locating
**Matplotlib.ticker** - Submodule for axis tick formatting
**Metadata** - Information about data (record count, size, cost)
**Method** - Function defined within class (draw_circle, draw_hilo, etc.)
**M2K** - Micro E-mini Russell 2000 index futures symbol
**MES** - Micro E-mini S&P 500 index futures symbol
**MNQ** - Micro E-mini NASDAQ-100 index futures symbol
**MYM** - Micro E-mini Dow Jones index futures symbol
**Month** - Time interval for x-axis date formatting
**MonthLocator** - Matplotlib utility for placing month marks on date axis
**Multi_cell()** - FPDF method for text that spans multiple lines

### N

**NASDAQ-100** - Market index (tracked by NQ.n.0 symbol)
**Normal distribution** - Bell curve probability distribution
**Numpy** - Numerical computing library for mathematical operations
**Numpy.sqrt()** - NumPy function calculating square root

### O

**OHLCV** - Open, High, Low, Close, Volume (standard price bar format)
**Orchestration** - Coordination of multiple functions in main()
**OrderedDict** - Dictionary maintaining insertion order for stats
**Ordinate** - Y-coordinate or vertical position in graphing
**Orientation** - Page layout (landscape vs portrait)
**Output** - Generated PDF file (project_app.pdf)

### P

**Pandas** - Data manipulation library for dataframe operations
**Parameters** - Function input arguments
**Pct_change()** - Pandas method calculating percent change between values
**PDF** - Portable Document Format; output file format
**PDF() class** - Custom class extending FPDF with trading visualization
**PercentFormatter** - Matplotlib utility formatting numbers as percentages
**Percent return** - Return expressed as percentage: (end - start) / end
**Percent** - Representation of change as percentage (e.g., 22% volatility)
**Percentage** - Decimal multiplied by 100 for display purposes
**Pixel** - Unit of screen measurement (not directly relevant to PDF in mm)
**Precision** - Decimal places in calculations (0 for integers, 4 for floats)
**Price level** - Specific price point (open, high, low, close)
**Print()** - Python function for console output of metadata
**Production** - Suitability for real-world use (project.py is educational)
**Professionalism** - Design quality and presentation of output
**Probability** - Statistical likelihood of price range (standard deviations)
**Project_app.pdf** - Final output file generated by main()

### Q

**Quartile** - Percentile division (not directly used)
**Query** - DataBento API request for data retrieval

### R

**Radius** - Circle dimension parameter (default 25mm)
**Radius** - Circular shape size (25mm for symbol, 3mm for close indicator)
**Range** - Difference between high and low; or expected range calculation
**Record count** - Number of data records in query result
**Reference line** - Horizontal zero line on chart (axhline)
**Return** - Percent change in price over analysis period
**RGB** - Red, Green, Blue color model (e.g., 83, 167, 219)
**Rounding** - Decimal precision in number formatting
**Russell 2000** - Market index (tracked by M2K.n.0 symbol)
**Round()** - Python function rounding numbers to specified decimal places

### S

**S&P 500** - Standard & Poor's 500 index (tracked by ES.n.0 symbol)
**Safety** - Boolean parameter enabling confirmation before data download
**Savefig()** - Matplotlib method saving figure to PNG file
**Schema** - Data structure specification (e.g., 'ohlcv-1d' for daily bars)
**Set_auto_page_break()** - FPDF method disabling automatic page continuation
**Set_draw_color()** - FPDF method setting line/border color
**Set_fill_color()** - FPDF method setting shape interior color
**Set_font()** - FPDF method specifying font family, weight, size
**Set_line_width()** - FPDF method setting border/line thickness
**Set_margin()** - FPDF method setting document margins
**Set_text_color()** - FPDF method setting text color
**Set_xy()** - FPDF method positioning cursor at x, y coordinates
**Set_ticks_position()** - Matplotlib method controlling tick placement
**Savefig()** - Matplotlib method exporting chart to image file
**Scaling** - Mathematical adjustment (sqrt(dte/y) for time scaling)
**Scatter plot** - Not used; alternative visualization type
**Schema** - Data specification format from DataBento API
**Smart format** - DataBento symbol format (e.g., ES.n.0 returns highest open interest)
**Sort** - Arrangement (keywords A-Z in this index)
**Spacing** - Positioning of elements (xpos, ypos, x_end, y_end)
**Spine** - Chart axis line (matplotlib term)
**Standard deviation** - Statistical measure of price variability
**Std()** - Pandas method calculating standard deviation
**Static assets** - Pre-made images and downloadable data files
**Statistics** - Computed metrics: close, high, low, return, volatility, ranges
**Stream()** - DataBento method for continuous data retrieval
**String formatting** - Preparing text for output ('{:,.0f}'.format())
**Subheader** - Secondary heading ("Equity Markets")
**Submission** - Educational project delivery requirement
**Substring** - Character sequence within larger text
**Symbol** - Trading contract identifier (/MES, /MNQ, /MYM, /M2K)
**Symbols dict** - Mapping of display symbols to DataBento format

### T

**Text color** - RGB specification for text rendering
**Timeseries** - Data organized by time sequence (time-indexed)
**Timeseries.stream()** - DataBento API endpoint for historical data
**Tick marks** - Reference marks on chart axes
**Ticks** - Time intervals or price levels on chart
**Timestamp** - Date/time value (ts_event column)
**Title** - Main heading in PDF ("Trading Buddy")
**To_csv()** - Pandas method exporting dataframe to CSV file
**To_df()** - DataBento method converting data to pandas dataframe
**To_datetime()** - Pandas utility parsing string dates to datetime objects
**Trading buddy** - Application name and PDF header
**Trading days** - Business days when markets are open (252/year)
**Trading period** - Duration of analysis (3 months: Oct 30, 2022 - Jan 30, 2023)
**Transparent** - PNG background option for chart image embedding
**Two_sd** - Double the one-day standard deviation

### U

**Upper_1 through upper_5** - Upside price range projections for 1-5 days
**Uppercase** - Character case (symbol codes)
**USD** - United States Dollars (cost currency)

### V

**Volatility** - Price variability measure; annualized and historical
**Volume** - Trading volume (included in OHLCV data)
**Volatility** - Standard deviation of price returns

### W

**Warnings** - Python module for alert suppression (filterwarnings)
**Wrapper** - Function encapsulating API complexity (db_download_data)

### X

**X-axis** - Horizontal chart axis (time/dates)
**Xpos** - X coordinate parameter for positioning
**Xpos_start** - Initial x position for PDF element layout (10mm)
**Xaxis** - Matplotlib axis object for horizontal chart dimension

### Y

**Y-axis** - Vertical chart axis (percentage return)
**Ypos** - Y coordinate parameter for positioning
**Ypos_start** - Initial y position for PDF element layout (40mm)
**Yaxis** - Matplotlib axis object for vertical chart dimension

### Z

**Zero line** - Horizontal reference at 0% return on chart
**Zip** - Not used; alternative iteration technique
**Zoning** - Not directly applicable; reference to module naming convention (za_, zb_, etc.)

---

## Statistical and Financial Terms Index

### Financial Concepts
- Annualized volatility
- Close price
- Equity markets
- Expected range
- Futures contracts
- High-low-close
- Historical volatility
- Index futures
- OHLCV data
- Percent return
- Price levels
- Standard deviation
- Trading period
- Volatility

### Mathematical Operations
- Difference calculation (diff())
- Percent change (pct_change())
- Rounding
- Square root (sqrt())
- Standard deviation (std())
- Summation (cumulative)

### Data Structures
- Dataframe (pandas)
- Dictionary
- List
- OrderedDict

### File Formats
- CSV
- PNG
- PDF

### API Terms
- DataBento
- Dataset (GLBX.MDP3)
- Metadata
- Query
- Schema
- Smart format
- Stream
- Timeseries

---

## Function and Method Quick Reference

**db_download_data()** - DataBento API wrapper
**expected_range()** - Volatility-based range calculator
**calculate_stats()** - Statistical computation engine
**create_plot()** - Chart generation function
**draw_circle()** - Symbol visualization method
**draw_hilo()** - Price range indicator method
**draw_sd()** - Standard deviation visualization method
**main()** - Workflow orchestration function

---

## Class and Inheritance Reference

**PDF (extends FPDF)** - PDF document builder class
**__init__()** - Constructor
**draw_circle()** - Instance method
**draw_hilo()** - Instance method
**draw_sd()** - Instance method

---

## Module and Library Reference

- **databento** - Financial data API
- **pandas** - Data manipulation
- **matplotlib** - Charting and visualization
- **numpy** - Numerical computing
- **fpdf** - PDF generation
- **datetime** - Date/time utilities
- **collections** - OrderedDict container

---

## Data Files and Artifacts

- CSV files: static/{symbol}.csv
- Chart images: static/{symbol}_chart.png
- Distribution image: static/distribution.png
- Output PDF: static/project_app.pdf

---

## Symbols Reference

| Symbol | Description | DataBento Format |
|--------|-------------|------------------|
| /MES | Micro E-mini S&P 500 | ES.n.0 |
| /MNQ | Micro E-mini NASDAQ-100 | NQ.n.0 |
| /MYM | Micro E-mini Dow Jones | YM.n.0 |
| /M2K | Micro E-mini Russell 2000 | M2K.n.0 |

---

## Parameter Reference Quick Guide

| Parameter | Type | Purpose |
|-----------|------|---------|
| SYMBOLS | list | DataBento symbols |
| SCHEMA | string | Data format spec |
| START | string | Query start date |
| END | string | Query end date |
| client | db.Historical | API client |
| safety | bool | Confirmation prompt |
| s | float | Current price |
| v | float | Volatility |
| dte | int | Days to expiration |
| y | int | Trading days/year |
| df | DataFrame | Price data |
| xpos, ypos | int | Coordinates |
| rad | int | Radius |
| symbol | string | Symbol text |
| name | string | Product name |
| high, low, close | float | Price levels |


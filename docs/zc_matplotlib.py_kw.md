# Keyword Index: zc_matplotlib.py

## A

### Arial Font
**Description**: Font family used for all chart text elements
**Context**: Set via plt.rcParams['font.family'] = 'Arial' to match PDF styling
**Links**: [zc_matplotlib.py_docs.md#font-configuration](zc_matplotlib.py_docs.md#font-configuration)

### axhline()
**Description**: Matplotlib method drawing horizontal line across plot
**Context**: Creates zero reference line at y=0 with dashed gray styling
**Links**: [zc_matplotlib.py_docs.md#zero-reference-line](zc_matplotlib.py_docs.md#zero-reference-line)

## C

### Color Palette
**Description**: Standardized colors for visual consistency
**Context**: Light blue #53a7db for data, medium gray #707070 for reference elements
**Links**: [zc_matplotlib.py_docs.md#color-psychology](zc_matplotlib.py_docs.md#color-psychology)

### create_plot()
**Description**: Main function generating cumulative return time series chart
**Context**: Takes DataFrame, returns pyplot module with configured chart
**Links**: [zc_matplotlib.py_docs.md#create-plot-function](zc_matplotlib.py_docs.md#create-plot-function)

### Cumulative Returns
**Description**: Running total of percentage change from initial price
**Context**: Calculated as ((close - first_close) / first_close) × 100
**Links**: [zc_matplotlib.py_docs.md#cumulative-return-calculation](zc_matplotlib.py_docs.md#cumulative-return-calculation)

## D

### DateFormatter
**Description**: Matplotlib class converting datetime to formatted strings
**Context**: DateFormatter("%b") displays abbreviated month names (Jan, Feb, Mar)
**Links**: [zc_matplotlib.py_docs.md#date-format-string](zc_matplotlib.py_docs.md#date-format-string)

### dimensions
**Description**: Chart size in inches for precise PDF embedding
**Context**: figsize=(3.93701, 1.1811*1.2) equals 100mm × 36mm
**Links**: [zc_matplotlib.py_docs.md#figure-creation](zc_matplotlib.py_docs.md#figure-creation)

## F

### figsize parameter
**Description**: Tuple specifying figure width and height in inches
**Context**: (3.93701, 1.4173) converts to 100mm × 36mm for PDF layout
**Links**: [zc_matplotlib.py_docs.md#dimension-calculation](zc_matplotlib.py_docs.md#dimension-calculation)

## M

### matplotlib
**Description**: Python plotting library for data visualization
**Context**: Used for time series charts with extensive customization
**Links**: [zc_matplotlib.py_docs.md#matplotlib-best-practices](zc_matplotlib.py_docs.md#matplotlib-best-practices)

### MonthLocator
**Description**: Matplotlib ticker placing axis ticks at month boundaries
**Context**: Automatically positions x-axis labels at first day of each month
**Links**: [zc_matplotlib.py_docs.md#tick-locator](zc_matplotlib.py_docs.md#tick-locator)

## P

### pd.to_datetime()
**Description**: Pandas function converting strings to datetime objects
**Context**: Converts ts_event column for proper date axis rendering
**Links**: [zc_matplotlib.py_docs.md#timestamp-parsing](zc_matplotlib.py_docs.md#timestamp-parsing)

### PercentFormatter
**Description**: Matplotlib ticker displaying values as percentages
**Context**: mtick.PercentFormatter(decimals=0) shows "5%" instead of "5.0"
**Links**: [zc_matplotlib.py_docs.md#y-axis-percentage-formatting](zc_matplotlib.py_docs.md#y-axis-percentage-formatting)

### plt.rcParams
**Description**: Matplotlib runtime configuration parameters
**Context**: Global settings for font family and size
**Links**: [zc_matplotlib.py_docs.md#font-configuration](zc_matplotlib.py_docs.md#font-configuration)

### plt.subplots()
**Description**: Function creating figure and axes objects
**Context**: Returns fig, ax tuple for plotting operations
**Links**: [zc_matplotlib.py_docs.md#figure-creation](zc_matplotlib.py_docs.md#figure-creation)

### pyplot
**Description**: State-based matplotlib interface module
**Context**: Imported as plt, returned by create_plot() for method chaining
**Links**: [zc_matplotlib.py_docs.md#return-statement](zc_matplotlib.py_docs.md#return-statement)

## S

### spines
**Description**: Border lines around plot area (top, right, bottom, left)
**Context**: Top and left hidden, right and bottom styled gray
**Links**: [zc_matplotlib.py_docs.md#spine-styling](zc_matplotlib.py_docs.md#spine-styling)

## T

### tick_right()
**Description**: Method positioning y-axis tick labels on right side
**Context**: Follows right spine for cleaner left-side appearance
**Links**: [zc_matplotlib.py_docs.md#tick-positioning](zc_matplotlib.py_docs.md#tick-positioning)

### Time Series Chart
**Description**: Plot showing data points over chronological period
**Context**: X-axis is dates, y-axis is cumulative percentage return
**Links**: [zc_matplotlib.py_docs.md#chart-anatomy](zc_matplotlib.py_docs.md#chart-anatomy)

### transparent parameter
**Description**: savefig option for transparent background
**Context**: Set to True in app.py for seamless PDF embedding
**Links**: [zc_matplotlib.py_docs.md#customized-save-options](zc_matplotlib.py_docs.md#customized-save-options)

## Z

### Zero Reference Line
**Description**: Horizontal dashed line at 0% return level
**Context**: Provides visual anchor distinguishing positive/negative returns
**Links**: [zc_matplotlib.py_docs.md#zero-reference-line](zc_matplotlib.py_docs.md#zero-reference-line)

### zc_matplotlib.py
**Description**: Visualization module in TradingBuddy pipeline
**Context**: Third module (zc), generates charts from OHLCV data
**Links**: [zc_matplotlib.py_docs.md#file-metadata](zc_matplotlib.py_docs.md#file-metadata)

---

**Total Unique Keywords**: 20
**Categories**: Functions (4), Formatting (6), Styling (4), Libraries (2), Concepts (4)

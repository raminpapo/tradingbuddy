# project.py Documentation

## File Metadata

**File Path:** `/home/user/tradingbuddy/project.py`
**File Type:** Python Module (CS50P Submission)
**Purpose:** Monolithic trading analysis application that downloads market data, calculates statistics, and generates trading analysis PDF reports
**Version:** CS50P Final Project Submission
**Date Created:** 2022-2023
**Size:** ~442 lines
**Dependencies:** databento, pandas, matplotlib, fpdf, numpy
**Related Test Files:** `/home/user/tradingbuddy/test_project.py`

---

## Overview

`project.py` is the **monolithic version** of the TradingBuddy application, submitted as the final project for CS50P (Harvard's Python course). Unlike the modular `app.py` version, which separates functionality across multiple modules (`za_databento.py`, `zb_pandas.py`, `zc_matplotlib.py`, `zd_fpdf.py`), `project.py` encapsulates all logic in a single, self-contained file.

### Purpose
The application provides trading professionals with automated equity market analysis by:
1. Downloading historical OHLCV (Open, High, Low, Close, Volume) data for futures contracts
2. Computing statistical measures (volatility, standard deviations, price ranges)
3. Generating visual charts showing cumulative percentage returns
4. Creating professional PDF reports with trading visualizations and analytics

### Target Markets
The application focuses on four major U.S. equity index futures:
- **/MES** (Micro E-mini S&P 500 futures)
- **/MNQ** (Micro E-mini NASDAQ-100 futures)
- **/MYM** (Micro E-mini Dow Jones futures)
- **/M2K** (Micro E-mini Russell 2000 futures)

### Data Source
All data is sourced from **DataBento**, a financial data API that provides historical market data with real-time pricing updates. The application uses the GLBX.MDP3 dataset (CME Group's Globex exchange data).

---

## Full Source Code

```python
# main imports
from config import *
import databento as db
import warnings
import pprint
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as mtick
import numpy as np

from fpdf import FPDF
from datetime import date
from collections import OrderedDict
from matplotlib.dates import DateFormatter
from matplotlib.dates import MonthLocator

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


def expected_range(s, v, dte, y=365):
    '''
    compute the expected range over dte days.

    s: stock price. for example, 1915.50
    v: annualized volatility. for example, 0.22 (22%)
    dte: days to expiration. for example, 1 will give the one day expected move.
    y: trading period (one year). for example, 365.
    '''

    return s * v * np.sqrt(dte / y)


def calculate_stats(df):
    '''
    given a dataframe from za_databento.py, return a dictionary of calculated statistics including: close, high, low, % return, one_sd, two_sd, three_sd, % historical_vol, upper_1, upper_2, upper_3, upper_4, upper_5, lower_1, lower_2, lower_3, lower_4 and lower_5.

    dataframe: df of data. for example, df.
    '''

    # create ordered dict, stats
    stats = OrderedDict()

    # -- calculate statistics and add to dict
    # close, high, low
    stats['close'] = df.iloc[-1]['close']
    stats['high'] = round(df['close'].max(), 0)
    stats['low'] = round(df['close'].min(), 0)

    # percent return over period (3 months)
    # add rounding and formatting
    stats['return'] = round((df.iloc[-1]['close'] - df.iloc[0]['close']) / df.iloc[-1]['close'], 4)

    # daily move standard deviations
    stats['one_sd'] = int(df['close'].diff(1).std())
    stats['two_sd'] = int(stats['one_sd'] * 2.)
    stats['three_sd'] = int(stats['one_sd'] * 3.)
    stats['historical_vol'] = round(np.sqrt(252) * np.std(df['close'].pct_change(1)), 4)

    # upper and lower n day limits
    stats['upper_1'] = int(stats['close'] + expected_range(stats['close'],
                       stats['historical_vol'], 1))
    stats['upper_2'] = int(stats['close'] + expected_range(stats['close'],
                       stats['historical_vol'], 2))
    stats['upper_3'] = int(stats['close'] + expected_range(stats['close'],
                       stats['historical_vol'], 3))
    stats['upper_4'] = int(stats['close'] + expected_range(stats['close'],
                       stats['historical_vol'], 4))
    stats['upper_5'] = int(stats['close'] + expected_range(stats['close'],
                       stats['historical_vol'], 5))
    stats['lower_1'] = int(stats['close'] - expected_range(stats['close'],
                       stats['historical_vol'], 1))
    stats['lower_2'] = int(stats['close'] - expected_range(stats['close'],
                       stats['historical_vol'], 2))
    stats['lower_3'] = int(stats['close'] - expected_range(stats['close'],
                       stats['historical_vol'], 3))
    stats['lower_4'] = int(stats['close'] - expected_range(stats['close'],
                       stats['historical_vol'], 4))
    stats['lower_5'] = int(stats['close'] - expected_range(stats['close'],
                       stats['historical_vol'], 5))

    return stats


def create_plot(df):
    '''
    create a time series chart of percent return. uses df generated from za_databento.py for use in the tradingbuddy pdf.

    df: pandas dataframe generated from za_databento.py.

    '''
    # format ts_event
    df['ts_event'] = pd.to_datetime(df['ts_event'])

    # calcualate pct change
    first_close = df.iloc[0]['close']
    # pct change = (new - old) / old
    df['cumulative_pct_change'] = ((df['close'] - first_close) / first_close) * 100

    # set font
    plt.rcParams['font.family'] = 'Arial'
    plt.rcParams.update({'font.size': 12})

    # create fig, ax
    # by default set in inches...
    # but fpdf is in mm
    fig, ax = plt.subplots(figsize=(3.93701, 1.1811*1.2))

    # plot data
    ax.axhline(y=0, color='#707070', linestyle='--', alpha=0.5)
    ax.plot(df['ts_event'], df['cumulative_pct_change'], color='#53a7db')

    # -- STYLE --
    # remove right and top spines
    ax.spines[['left', 'top']].set_visible(False)
    ax.spines[['right', 'bottom']].set_edgecolor('#707070')

    # set ticks right side
    ax.yaxis.tick_right()
    # hide x and y axis tick marks
    ax.yaxis.set_ticks_position('none')
    ax.xaxis.set_ticks_position('none')

    # format as percent
    ax.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))

    # format x axis dates
    date_form = DateFormatter("%b")
    ax.xaxis.set_major_formatter(date_form)
    ax.xaxis.set_major_locator(MonthLocator())

    return plt


class PDF(FPDF):
    def __init__(self):
        super().__init__(orientation='L')
        self.add_page()
        self.set_margin(0)


    def draw_circle(self, xpos, ypos, rad=25, symbol='', name=''):
        '''
        draws a filled circle of radius rad at xpos, ypos
        xpos: abscissa of upper-left bounding box
        ypos: ordinate of upper-left bounding box
        rad: radius of circle. for example, 25
        symbol: product symbol. for example '/MES'
        name: product name. for example, 'Micro S&P'
        '''

        # draw circle
        self.set_line_width(1)
        self.set_draw_color(240)
        self.set_fill_color(r=83, g=167, b=219)
        self.circle(x=xpos, y=ypos, r=rad, style='F')

        # add text annotation
        self.set_font('Arial', 'B', 16)
        self.set_xy(xpos, ypos)
        self.cell(w=rad, h=rad-2, txt='{}'.format(symbol), align='C')

        self.set_font('Arial', '', 14)
        self.set_xy(xpos, ypos*2.85)
        self.cell(w=rad, h=rad-2, txt='{}'.format(name), align='C')


    def draw_hilo(self, high, low, close,
              x_start, y_start,
              x_end, y_end):
        '''
        draws a high-low-close line with circle at the most recent close price
        high: underlying high price
        low: underlying low price
        x_start: abscissa of first point
        y_start: ordinate of first point
        x_end: abscissa of second point
        y_end: ordinate of second point
        '''

        # draw line
        self.set_line_width(1)
        self.set_draw_color(r=112, g=112, b=112)
        self.line(x1=x_start, y1=y_start,
                 x2=x_end, y2=y_end)

        # calculate close position
        length = x_end - x_start
        high_low = high - low
        close_low = close - low
        circle_x_position = x_start + ((close_low / high_low) * length)

        # draw circle at close position
        self.draw_circle(xpos=circle_x_position, ypos=y_start-1.5, rad=3)

        # add annotations
        self.set_font('Arial', '', 12)

        # draw low text
        self.set_xy(x_start - self.get_string_width('{:,.0f}'.format(low)) - 2,
                   y_start-8)
        self.cell(h=10, txt='{:,.0f}'.format(low), align='L')
        self.set_xy(x_start - self.get_string_width('Low') - 2, y_start-2)
        self.cell(h=10, txt='Low', align='L')

        # draw high text
        self.set_xy(x_end, y_end-8)
        self.cell(h=10, txt='{:,.0f}'.format(high), align='L')
        self.set_xy(x_end, y_end-2)
        self.cell(h=10, txt='High', align='L')

        # draw close text
        self.set_font('Arial', '', 14)
        self.set_xy(circle_x_position - (self.get_string_width('{:,.0f}'.format(close)) / 2),       y_end-12)
        self.cell(h=10, txt='{:,.0f}'.format(close), align='C')


    def draw_sd(self, xpos, ypos, sd):
        '''
        plots a normal distribution with one, two and three standard deviation movement values.
        xpos: x position
        ypos: y position
        sd: float standard deviation value
        '''

        # plot the standard curve
        self.image('static/distribution.png', x=xpos, y=ypos,
                  h=30, w=100)

        # add annotations
        self.set_font('Arial', '', 12)

        # write lows
        sd_one_len = self.get_string_width(str(int(sd)))
        sd_two_len = self.get_string_width(str(int(sd * 2.0)))
        sd_three_len = self.get_string_width(str(int(sd * 3.0)))

        # low 3
        self.set_xy(xpos*1.05, ypos+28)
        self.cell(h=10, txt='{:,.0f}'.format(int(sd * 3.0)), align='L')

        # low 2
        self.set_xy(xpos*1.19, ypos+28)
        self.cell(h=10, txt='{:,.0f}'.format(int(sd * 2.0)), align='L')

        # low 1
        self.set_xy(xpos*1.35, ypos+28)
        self.cell(h=10, txt='{:,.0f}'.format(int(sd)), align='L')

        # write highs
        # high 1
        self.set_xy(xpos*1.53, ypos+28)
        self.cell(h=10, txt='{:,.0f}'.format(int(sd)), align='L')

        # high 2
        self.set_xy(xpos*1.66, ypos+28)
        self.cell(h=10, txt='{:,.0f}'.format(int(sd * 2.0)), align='L')

        # high 3
        self.set_xy(xpos*1.80, ypos+28)
        self.cell(h=10, txt='{:,.0f}'.format(int(sd * 3.0)), align='L')


def main():

    # set symbols dict
    symbols = {'/MES': 'ES.n.0',
               '/MNQ': 'MNQ.n.0',
               '/MYM': 'MYM.n.0',
               '/M2K': 'M2K.n.0'}
    all_stats = {}

    for symbol in symbols:
        # set output file name
        fname = 'static/{}.csv'.format(symbol)
        # download data
        # ----- for testing we can turn this off ----- #
        db_download_data(SYMBOLS=[symbols[symbol]],
                SCHEMA='ohlcv-1d',
                START='2022-10-30T00:00',
                END='2023-01-30T00:10',
                safety=False).to_csv(fname)
        # ----- for testing we can turn this off ----- #
        # read in data
        df = pd.read_csv(fname)
        # calculate stats
        stats = calculate_stats(df)
        # append to allstats
        all_stats['{}'.format(symbol)] = stats
        # create plot
        create_plot(df).savefig('static/{}_chart.png'.format(symbol), bbox_inches='tight', transparent=True)

    # create pdf
    pdf = PDF()
    # prevent auto page break
    pdf.set_auto_page_break(auto=False)

    # add header
    pdf.set_font('Arial', 'B', 22)
    pdf.set_xy(8, 5)
    pdf.cell(30, 10, 'Trading Buddy', align='L')

    # add date
    pdf.set_font('Arial', '', 12)
    pdf.set_xy(-40, 5)
    pdf.cell(30, 10, '{}'.format(date.today().strftime('%B %d, %Y')), align='L')

    # add subheader
    pdf.set_font('Arial', 'I', 18)
    pdf.set_text_color(r=112, g=112, b=112)
    pdf.set_xy(8, 15)
    pdf.cell(30, 10, 'Equity Markets', align='L')

    # add footer
    pdf.set_font('Arial', 'I', 6)
    pdf.set_xy(8, -10)
    pdf.multi_cell(275, txt='*All statistics measure the last three months of data unless otherwise stated.\n© The information in this advertisement is current as of the date noted, is for informational purposes only, and does not contend to address the financial objectives, situation, or specific needs of any individual investor.Trading futures involves the risk of loss, including the possibility of loss greater than your initial investment.', align='L')
    pdf.set_text_color(r=0, g=0, b=0)

    # set initial start positions
    xpos_start = 10
    ypos_start = 40
    # write to pdf
    for stats in all_stats:
        # draw symbol circle
        pdf.draw_circle(xpos=xpos_start, ypos=ypos_start, symbol='{}'.format(stats),
            name='')

        # draw sd
        pdf.draw_sd(xpos=xpos_start+95, ypos=ypos_start-3, sd=all_stats[stats]['one_sd'])

        # draw high low close
        pdf.draw_hilo(high=all_stats[stats]['high'],
                      low=all_stats[stats]['low'],
                      close=all_stats[stats]['close'],
                      x_start=xpos_start+45, y_start=ypos_start+12,
                      x_end=xpos_start+90, y_end=ypos_start+12)

        # add chart
        pdf.image('static/{}_chart.png'.format(stats),
                  x=xpos_start+198, y=ypos_start-1, h=35, w=85)

        ypos_start += 40

    # add content explainers
    pdf.set_font('Arial', 'I', 10)
    pdf.set_xy(50, 28)
    pdf.multi_cell(60, txt='Current prices relative to recent highs and lows*',
             align='C')

    pdf.set_xy(125, 28)
    pdf.multi_cell(60, txt='Probability of daily net change inside these ranges', align='C')

    pdf.set_xy(215, 28)
    pdf.multi_cell(60, txt='Percentage path taken to current overall return', align='C')

    # output file
    pdf.output('static/project_app.pdf')


if __name__ == '__main__':
    main()
```

---

## CS50P Monolithic vs. Modular app.py Architecture

### Monolithic Design (project.py)

**Architecture:**
- Single file containing all logic
- All functions and classes defined inline
- Linear dependency chain with no imports from custom modules
- Self-contained and complete submission

**Advantages:**
- Easy to review as a CS50P submission (all code in one file)
- No external module dependencies to manage
- Clear demonstration of understanding across all domains (APIs, data processing, visualization, PDF generation)
- Simpler to run standalone without module imports

**File Size:** ~442 lines

**Execution:** Direct invocation via `python project.py`

### Modular Design (app.py)

**Architecture:**
- `app.py` - Main orchestration logic only
- `za_databento.py` - DataBento API wrapper
- `zb_pandas.py` - Statistical calculations and data processing
- `zc_matplotlib.py` - Chart and visualization logic
- `zd_fpdf.py` - PDF generation and drawing utilities

**Advantages:**
- Separation of concerns improves maintainability
- Each module has single responsibility
- Functions are reusable across different entry points
- Easier to extend and modify specific functionality
- Better suited for production-grade applications
- Facilitates unit testing of specific components
- Can be integrated into web frameworks (Flask, etc.)

**Total Line Count:** ~500+ lines distributed across 5 files

**Execution:** Via Flask web app or direct CLI invocation

### Key Differences

| Aspect | project.py (Monolithic) | app.py (Modular) |
|--------|----------------------|------------------|
| **Architecture** | Single file | Multiple modules |
| **Dependencies** | External libraries only | External + custom modules |
| **Maintenance** | Harder to maintain | Easier to maintain |
| **Testing** | Requires mocking of imports | Individual modules testable |
| **Extensibility** | Limited without refactoring | Extensible by design |
| **Use Case** | Educational submission | Production ready |
| **Import Structure** | from config import * | from [custom_modules] import * |
| **Code Reusability** | No code sharing | High code reusability |

---

## Function and Class Walkthroughs

### 1. db_download_data(SYMBOLS, SCHEMA, START, END, client, safety)

**Purpose:** Wrapper function for DataBento API that retrieves historical market data with cost and safety validation.

**Parameters:**
- `SYMBOLS` (list): List of symbols in DataBento smart format (e.g., ["ES.n.0"])
- `SCHEMA` (string): Data schema identifier (e.g., "ohlcv-1d" for daily OHLCV data)
- `START` (string): Start date in ISO format (e.g., "2022-03-01T00:00")
- `END` (string): End date in ISO format (e.g., "2022-05-31T00:10")
- `client` (db.Historical): Authenticated DataBento client (default requires CONSUMER_KEY from config)
- `safety` (boolean): If True, prompts user confirmation before download

**Process Flow:**
1. Queries DataBento metadata API for record count estimate
2. Retrieves billable size (uncompressed raw binary bytes)
3. Calculates estimated cost in USD
4. Prints count, size, and cost to stdout for user review
5. If `safety=True`, prompts user for 'y' confirmation before proceeding
6. If user declines or timeout, exits application
7. Streams data from DataBento using timeseries endpoint
8. Converts raw data to pandas DataFrame with formatted prices and timestamps
9. Returns complete DataFrame ready for analysis

**Output:** Pandas DataFrame with columns: [ts_event, open, high, low, close, volume]

**Error Handling:** Exits application if user rejects download confirmation

---

### 2. expected_range(s, v, dte, y)

**Purpose:** Calculates expected price movement range based on volatility and time horizon using annualized volatility.

**Formula:** `expected_range = price * volatility * sqrt(days_to_expiration / trading_days_per_year)`

**Parameters:**
- `s` (float): Current stock/futures price
- `v` (float): Annualized volatility (e.g., 0.22 for 22%)
- `dte` (int): Days to expiration or forecast period
- `y` (int): Trading days in period (default 365)

**Calculation Logic:**
- Uses square root of time scaling principle from option pricing theory
- Derived from Black-Scholes model's volatility adjustment
- Scales annual volatility to specified time period
- Multiplies volatility by current price to get absolute point movement

**Usage Example:**
```python
expected_range(1915.50, 0.22, 1)  # One-day expected move for S&P at $1915.50 with 22% annualized vol
```

**Returns:** Float representing expected price range in points

---

### 3. calculate_stats(df)

**Purpose:** Computes comprehensive trading statistics from OHLCV dataframe including volatility, standard deviations, and probability-based price ranges.

**Input:** Pandas DataFrame with columns [close, ts_event, etc.]

**Computed Statistics:**

**Price Levels:**
- `close`: Most recent closing price
- `high`: Highest closing price in period
- `low`: Lowest closing price in period

**Returns:**
- `return`: Percent return from first to last close (4 decimal precision)

**Volatility Metrics:**
- `one_sd`: Standard deviation of daily price changes (integer points)
- `two_sd`: Double the one-day standard deviation
- `three_sd`: Triple the one-day standard deviation
- `historical_vol`: Annualized volatility (sqrt(252) * std of daily percent changes)

**Projected Price Ranges:**
- `upper_1` through `upper_5`: Expected upside ranges for 1-5 days based on volatility
- `lower_1` through `lower_5`: Expected downside ranges for 1-5 days based on volatility

**Calculation Process:**
1. Extracts first and last close prices for period return
2. Calculates standard deviation of 1-day price differences
3. Annualizes volatility by scaling to 252 trading days
4. Computes expected ranges using `expected_range()` for each day (1-5)
5. Stores all metrics in OrderedDict maintaining calculation order

**Output:** OrderedDict with 17 key-value pairs

**Statistical Basis:** Uses historical volatility (HV) to estimate future price probability distributions

---

### 4. create_plot(df)

**Purpose:** Generates styled matplotlib time-series chart showing cumulative percentage return over analysis period.

**Input:** Pandas DataFrame from DataBento with ts_event and close columns

**Processing Steps:**

1. **Data Preparation:**
   - Converts ts_event column to datetime objects for proper axis formatting
   - Calculates cumulative percentage change: ((price - first_price) / first_price) * 100
   - Formula shows cumulative return as percentage from starting price

2. **Chart Configuration:**
   - Sets figure size to 3.93701" × 1.4173" (100mm × 36mm in PDF units)
   - Uses Arial font, 12pt default
   - Landscape orientation compatible with PDF layout

3. **Visual Styling:**
   - Blue line (#53a7db) for price movement
   - Gray dashed horizontal line at 0% reference
   - Removed left and top spines (modern data visualization)
   - Gray border on right and bottom edges (#707070)
   - Y-axis ticks positioned on right side
   - No visible tick marks (cleaner appearance)

4. **Axis Formatting:**
   - Y-axis: PercentFormatter with 0 decimal places (e.g., "15%")
   - X-axis: Abbreviated month names ("Jan", "Feb", etc.) at month intervals
   - DateFormatter and MonthLocator from matplotlib.dates

**Output:** Matplotlib pyplot object (not displayed; used for PDF embedding)

**Design Rationale:** Clean, professional look optimized for PDF embedding and print publication

---

### 5. PDF Class

**Parent Class:** `FPDF` from fpdf library (Python port of PHP FPDF)

**Purpose:** Custom PDF document builder extending FPDF with specialized trading visualization methods

#### Initialization: `__init__()`

```python
def __init__(self):
    super().__init__(orientation='L')  # Landscape orientation
    self.add_page()                    # Adds first blank page
    self.set_margin(0)                 # No default margins
```

**Setup:**
- Landscape orientation for wide trading analysis charts
- Single page default (can add more)
- Zero margins to maximize content area

#### Method: `draw_circle(xpos, ypos, rad, symbol, name)`

**Purpose:** Draws filled circle with symbol annotation (product identifier)

**Parameters:**
- `xpos`, `ypos`: Position of upper-left bounding box corner
- `rad`: Circle radius (default 25mm)
- `symbol`: Trading symbol (e.g., "/MES")
- `name`: Product name (e.g., "Micro S&P")

**Drawing Process:**
1. Sets line width to 1pt
2. Sets draw color to light gray (240)
3. Sets fill color to trading blue (RGB: 83, 167, 219)
4. Draws filled circle using FPDF circle method
5. Places symbol text in bold Arial 16pt, center-aligned
6. Places name text in regular Arial 14pt below symbol

**Visual Purpose:** Product identifier circle on left side of PDF

#### Method: `draw_hilo(high, low, close, x_start, y_start, x_end, y_end)`

**Purpose:** Draws high-low-close price line with indicator point at close price

**Parameters:**
- `high`, `low`, `close`: Price levels
- `x_start`, `y_start`: Starting point of line
- `x_end`, `y_end`: Ending point of line

**Drawing Algorithm:**
1. Draws gray line from start to end point
2. Calculates close position percentage: (close - low) / (high - low)
3. Maps percentage to horizontal position along line
4. Draws small circle (radius 3mm) at close position
5. Annotates low price on left side with label
6. Annotates high price on right side with label
7. Annotates close price above center point in larger font

**Purpose:** Visual representation of price levels relative to recent range

#### Method: `draw_sd(xpos, ypos, sd)`

**Purpose:** Embeds standard deviation distribution image and annotates with SD values

**Parameters:**
- `xpos`, `ypos`: Position of distribution image
- `sd`: One standard deviation value (int points)

**Process:**
1. Loads pre-made distribution curve image (static/distribution.png)
2. Resizes to 100mm wide × 30mm high
3. Calculates pixel widths for text labels
4. Places three lower SD values (-3σ, -2σ, -1σ) at calculated x-positions
5. Places three upper SD values (+1σ, +2σ, +3σ) at calculated x-positions
6. Uses Arial 12pt for all annotations
7. Positions text below image at y+28mm

**Purpose:** Shows probability of daily price movement within standard deviation ranges

---

### 6. main()

**Purpose:** Orchestration function that coordinates all workflow steps to generate final PDF report

**Execution Flow:**

**Phase 1: Data Setup**
```python
symbols = {'/MES': 'ES.n.0', '/MNQ': 'MNQ.n.0', '/MYM': 'MYM.n.0', '/M2K': 'M2K.n.0'}
```
- Defines mapping between display symbols and DataBento smart format symbols
- Initializes empty dictionary for statistics storage

**Phase 2: Data Download Loop**
For each symbol:
1. Creates CSV filename in static/ directory
2. Calls `db_download_data()` with 3-month range (Oct 30, 2022 - Jan 30, 2023)
3. Saves raw data to CSV (can toggle download for testing)
4. Reads CSV back into memory
5. Calls `calculate_stats()` to compute trading metrics
6. Stores stats in all_stats dictionary
7. Calls `create_plot()` to generate chart
8. Saves chart PNG to static/ directory

**Phase 3: PDF Generation**
1. Creates PDF object with landscape orientation
2. Disables automatic page breaks
3. Adds header: "Trading Buddy" in bold Arial 22pt
4. Adds date in top-right corner
5. Adds subheader: "Equity Markets" in italic Arial 18pt (gray)

**Phase 4: PDF Footer**
Adds disclaimer text in italic Arial 6pt covering:
- Data period note
- Risk disclosure for futures trading
- Copyright and informational disclaimer

**Phase 5: Content Rendering Loop**
For each symbol in all_stats:
1. Draws symbol circle at left position
2. Draws standard deviation distribution at center position
3. Draws high-low-close indicator at center position
4. Embeds chart image at right position
5. Increments vertical position by 40mm for next symbol

**Phase 6: Content Explainers**
Adds three italic Arial 10pt text blocks explaining:
1. "Current prices relative to recent highs and lows*"
2. "Probability of daily net change inside these ranges"
3. "Percentage path taken to current overall return"

**Phase 7: Output**
Saves final PDF to `static/project_app.pdf`

---

## Related Files and Dependencies

### Configuration File
- **`/home/user/tradingbuddy/config.py`**
  - Defines CONSUMER_KEY for DataBento authentication
  - Imported via wildcard: `from config import *`

### Test Files
- **`/home/user/tradingbuddy/test_project.py`**
  - Unit tests for project.py functions
  - Tests individual functions and statistical calculations
  - Validates PDF generation without API calls

### Modular Equivalents (app.py architecture)
- **`/home/user/tradingbuddy/za_databento.py`**
  - Contains db_download_data() extracted from project.py

- **`/home/user/tradingbuddy/zb_pandas.py`**
  - Contains expected_range() and calculate_stats() functions

- **`/home/user/tradingbuddy/zc_matplotlib.py`**
  - Contains create_plot() function

- **`/home/user/tradingbuddy/zd_fpdf.py`**
  - Contains PDF class and all drawing methods

### Test Modules for Modular Components
- **`/home/user/tradingbuddy/test_za_databento.py`** - DataBento wrapper tests
- **`/home/user/tradingbuddy/test_zb_pandas.py`** - Statistical calculation tests
- **`/home/user/tradingbuddy/test_zc_matplotlib.py`** - Visualization tests
- **`/home/user/tradingbuddy/test_zd_fpdf.py`** - PDF generation tests

### Output Artifacts
- **`static/{symbol}.csv`** - Raw downloaded data files
- **`static/{symbol}_chart.png`** - Generated matplotlib chart images
- **`static/distribution.png`** - Pre-made normal distribution curve image
- **`static/project_app.pdf`** - Final generated report

### External Dependencies
- **databento** - Financial data API client
- **pandas** - Data manipulation and analysis
- **matplotlib** - Chart and visualization library
- **numpy** - Numerical computing
- **fpdf** - PDF generation library (PyFPDF)
- **datetime** - Date/time utilities (standard library)
- **collections.OrderedDict** - Ordered dictionary for stats (standard library)

---

## Summary

`project.py` represents a complete, self-contained trading analysis application suitable for CS50P submission. It demonstrates proficiency across multiple Python domains including APIs, data processing, visualization, and document generation. While the monolithic architecture makes it ideal for educational submission, the underlying logic is identical to the modular `app.py` version, which refactors this code into maintainable components suitable for production use.

The application successfully automates the workflow of downloading market data, calculating trading statistics, visualizing price movements, and generating professional PDF reports for equity market analysis.

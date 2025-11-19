# MNQ_chart.png Documentation

## File Metadata

**Filename:** MNQ_chart.png
**File Type:** PNG (Portable Network Graphics) image
**MIME Type:** image/png
**File Size:** 11 KB (11,264 bytes)
**Dimensions:** 367 pixels × 153 pixels
**Color Depth:** 8-bit/color RGBA (Red, Green, Blue, Alpha channels)
**Encoding:** Non-interlaced PNG
**Location:** `/home/user/tradingbuddy/static/MNQ_chart.png`
**Last Modified:** November 18, 2024, 21:42 UTC

## Purpose and Context

MNQ_chart.png is a cumulative percentage returns visualization for the MNQ (Micro E-mini NASDAQ-100) futures contract. The NASDAQ-100 is a technology-heavy stock market index, making the MNQ contract particularly relevant for traders interested in the technology sector's performance. This chart is a critical component of the TradingBuddy application, which automatically generates statistical analysis and visual reports for financial futures contracts across multiple asset classes.

The MNQ contract represents the equity futures market segment and is analyzed alongside other equity indices including MES (Micro E-mini S&P 500), MYM (Micro E-mini Dow Jones), and M2K (Micro E-mini Russell 2000), providing comprehensive coverage of the U.S. equity market landscape.

## Generation Method

The MNQ_chart.png is generated programmatically through the TradingBuddy application's data pipeline:

1. **Data Acquisition:** Historical end-of-day closing price data for the MNQ contract is retrieved from the Databento API covering a continuous three-month period of market data.

2. **Data Validation and Processing:** The raw price data is cleaned, validated, and processed using pandas and numpy to handle missing values, calculate daily percentage changes, and compute cumulative returns.

3. **Statistical Calculation:** Percentage returns are calculated by comparing current prices to baseline prices, then aggregated cumulatively to show the total performance trajectory over the analysis period.

4. **Chart Creation:** The matplotlib library is used to generate a line chart showing the cumulative percentage returns, with appropriate scaling, labeling, and formatting.

5. **Image Export:** The matplotlib figure is exported as a PNG image with 367×153 pixel dimensions, optimized for embedding in PDF document layouts.

6. **File Storage:** The resulting PNG file is stored in the `/home/user/tradingbuddy/static/` directory for integration into the final PDF report.

## Visual Description

The MNQ_chart.png displays a clear, professional line chart showing cumulative percentage returns for the Micro E-mini NASDAQ-100 contract over a three-month historical period. Key visual elements include:

- **X-axis:** Trading dates across the three-month analysis window, showing temporal progression from the analysis start date to the current period
- **Y-axis:** Cumulative percentage return values, indicating the total percentage gain or loss from the beginning of the analysis period
- **Primary Line:** A color-coded line chart (typically blue) showing the continuous cumulative performance path, enabling visual identification of uptrends, downtrends, and sideways movement
- **Background Elements:** Subtle grid lines for precise value reading and neutral background for professional appearance
- **Color Palette:** Print-ready, professional colors that remain clear when embedded in PDF reports and maintain readability in both digital and printed formats
- **Compact Layout:** 367×153 pixel dimensions designed for efficient space usage in multi-section PDF layouts, allowing multiple charts to appear together

The visualization provides traders with immediate visual insight into NASDAQ-100 futures performance trends and cumulative returns, supporting quick analytical assessment.

## Usage in TradingBuddy Project

MNQ_chart.png integrates into the TradingBuddy application as a key component of the equity futures analysis:

1. **Automated Generation:** When the TradingBuddy application runs with MNQ included in the target symbols configuration, this chart is automatically generated as part of the comprehensive data analysis workflow.

2. **PDF Integration:** The chart is embedded into the final PDF report (either app.pdf or project_app.pdf) using fpdf2, appearing in the equity asset class section dedicated to NASDAQ performance.

3. **Companion Data File:** The chart corresponds to MNQ.csv, which contains the underlying end-of-day closing prices used in the analysis. Both files are persisted to disk for reference and reproducibility.

4. **Associated Statistics:** The chart is presented alongside detailed summary statistics for MNQ including:
   - Current price position relative to 3-month highs and lows
   - Daily move standard deviations (volatility measure)
   - Total 3-month percentage return (representing the endpoint of the charted line)

5. **Comparative Analysis:** The MNQ chart appears alongside charts from MES, MYM, and M2K in the PDF report, enabling direct visual comparison of performance across different equity market segments and allowing traders to identify which market segments are outperforming or underperforming.

6. **Technology Sector Focus:** As a NASDAQ-100 proxy, MNQ provides specific insight into technology stock performance, complementing the broader S&P 500 view provided by MES.

## Technical Specifications

- **Format:** Non-interlaced PNG for compatibility and efficiency
- **Color Space:** RGBA (Red-Green-Blue-Alpha) allowing transparency and layering in PDF contexts
- **Bit Depth:** 8-bit per color channel for smooth gradients and clear visual distinction
- **Resolution:** Raster image with fixed pixel dimensions; not scalable without quality loss
- **Aspect Ratio:** Approximately 2.4:1, providing a horizontal rectangular shape suitable for report sectioning
- **File Size Optimization:** 11 KB highly compressed PNG, suitable for embedding in PDF documents without significant file size impact

## Data Pipeline

The MNQ_chart.png data originates from the Databento API and undergoes the following processing:

1. API retrieval of end-of-day closing prices for MNQ
2. Pandas-based data cleaning and validation
3. Numpy calculations for percentage returns
4. Cumulative aggregation of returns
5. Matplotlib visualization creation
6. PNG export with RGBA color support
7. Integration into PDF via fpdf2

## Related Files and Dependencies

- **MNQ.csv:** The raw closing price dataset corresponding to this chart's underlying data
- **zc_matplotlib.py:** Module containing chart generation logic
- **zd_fpdf.py:** Module containing PDF embedding functionality
- **app.pdf:** Final PDF report containing this chart
- **project_app.pdf:** Alternative PDF report containing this chart
- **Databento API:** Source of the underlying price data

## Quality and Compatibility

The PNG format ensures universal compatibility with PDF readers, web browsers, image editors, and document viewing applications across all operating systems. The RGBA color model provides transparency support, useful for professional document layouts. Non-interlaced encoding optimizes compression for static distribution, ensuring quick file transfers while maintaining visual quality appropriate for professional financial reporting.

## Operational Context

In the TradingBuddy workflow, MNQ_chart.png serves as a visual summary of three months of trading activity in the NASDAQ-100 futures market. Traders use this visualization to quickly assess whether the technology sector (as represented by NASDAQ) has been gaining or losing value relative to the broader market (as shown by MES), informing strategic trading decisions and market analysis.

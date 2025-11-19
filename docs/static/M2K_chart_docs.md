# M2K_chart.png Documentation

## File Metadata

**Filename:** M2K_chart.png
**File Type:** PNG (Portable Network Graphics) image
**MIME Type:** image/png
**File Size:** 11 KB (11,264 bytes)
**Dimensions:** 367 pixels × 153 pixels
**Color Depth:** 8-bit/color RGBA (Red, Green, Blue, Alpha channels)
**Encoding:** Non-interlaced PNG
**Location:** `/home/user/tradingbuddy/static/M2K_chart.png`
**Last Modified:** November 18, 2024, 21:42 UTC

## Purpose and Context

M2K_chart.png is a cumulative percentage returns visualization for the M2K (Micro E-mini Russell 2000) futures contract. The Russell 2000 index represents small-cap and mid-cap U.S. companies, providing essential insight into the performance of smaller businesses and growth-oriented equity investments. This chart is a vital component of the TradingBuddy application's comprehensive equity market analysis, offering traders a complete picture of equity market performance across all capitalization segments.

M2K is the fourth and final equity futures contract in TradingBuddy's standard equities package, complementing MES (large-cap S&P 500), MNQ (technology-focused NASDAQ), and MYM (blue-chip Dow Jones) to provide complete equity market coverage.

## Generation Method

The M2K_chart.png is generated through TradingBuddy's automated data analysis pipeline:

1. **Data Acquisition:** Historical end-of-day closing prices for the M2K contract are retrieved from the Databento API, covering a complete three-month trading period with daily data points.

2. **Data Cleaning:** Pandas is used to clean the incoming data, handle any missing values, align dates with trading calendars, and prepare the data for analysis.

3. **Return Calculation:** Both daily percentage changes and cumulative returns are calculated using numpy and pandas functions, showing the total performance trajectory from the start to the end of the analysis period.

4. **Chart Visualization:** Matplotlib is employed to create a line chart representation of the cumulative returns, with professional styling, axis labels, and gridlines appropriate for financial data.

5. **Image Export:** The matplotlib figure is exported to PNG format with optimized dimensions of 367×153 pixels, suitable for embedding in multi-section PDF layouts.

6. **Persistent Storage:** The PNG file is saved to `/home/user/tradingbuddy/static/` for use in final report generation and archival purposes.

## Visual Description

The M2K_chart.png displays a clear, professional line chart visualization showing cumulative percentage returns for the Micro E-mini Russell 2000 contract over a three-month period. Key visual elements include:

- **X-axis:** Trading dates spanning the three-month analysis window, showing temporal progression from start date to current period with date markers
- **Y-axis:** Cumulative percentage return values, showing total gains or losses from period start, marked with clear percentage indicators
- **Performance Line:** A colored line (typically blue) clearly showing the continuous path of cumulative returns, enabling visual identification of trends and reversal points
- **Grid Structure:** Subtle background gridlines providing reference points for accurate value reading
- **Professional Styling:** Print-ready colors and formatting that remain clear and readable when embedded in PDF documents
- **Optimized Dimensions:** 367×153 pixel size designed for efficient PDF layout, allowing multiple charts to be displayed side-by-side or in multi-section arrangements

The visualization provides traders with immediate insight into small-cap and mid-cap equity market performance, a key segment often showing different characteristics than large-cap markets.

## Usage in TradingBuddy Project

M2K_chart.png integrates into the TradingBuddy application workflow as follows:

1. **Automated Generation:** When TradingBuddy executes with M2K included in the target symbols configuration, this chart is automatically generated as part of the equities analysis pipeline.

2. **PDF Report Integration:** The chart is embedded into the final PDF reports (app.pdf or project_app.pdf) using fpdf2, appearing in the small-cap/mid-cap equity market section.

3. **Companion Data File:** The chart is generated alongside M2K.csv, which contains the underlying end-of-day closing prices used in all calculations and visualizations.

4. **Supplementary Statistics:** The chart is presented with summary statistics for M2K including:
   - Current M2K price relative to 3-month high and low values
   - Daily move standard deviations (indicating volatility/price variability)
   - Total 3-month percentage return (corresponding to the net change shown in the chart)

5. **Comparative Equity Analysis:** In the PDF report, the M2K chart appears alongside charts from MES, MNQ, and MYM, enabling traders to compare small-cap performance against large-cap (MES), technology (MNQ), and blue-chip (MYM) segments of the equity market.

6. **Market Segment Diversity:** M2K provides specific insight into smaller companies and growth-oriented equities, complementing the large-cap and established company focus of other equity charts and offering a complete equity market perspective.

## Technical Specifications

- **Format:** Non-interlaced PNG for universal compatibility and efficient display
- **Color Model:** RGBA (8-bit per channel) allowing transparency and smooth color transitions
- **Image Type:** Raster format with fixed pixel dimensions (not scalable vector)
- **Aspect Ratio:** Approximately 2.4:1, providing a horizontal rectangle optimized for report layouts
- **File Size:** 11 KB with optimized PNG compression, appropriate for PDF embedding
- **Bit Depth:** 8-bit per color channel providing smooth gradients and visual distinction

## Data Processing and Transformation

M2K_chart.png data originates from Databento market data and undergoes this transformation:

1. Databento API retrieval of M2K end-of-day closing prices
2. Pandas-based cleaning, validation, and calendar alignment
3. Numpy calculations for daily and cumulative percentage returns
4. Matplotlib visualization with appropriate styling
5. PNG export at 367×153 pixel resolution with RGBA support
6. Integration into PDF reports via fpdf2

## Related Project Files and Dependencies

- **M2K.csv:** Raw end-of-day closing price data for the analysis period
- **zc_matplotlib.py:** Module containing all matplotlib chart generation code
- **zd_fpdf.py:** Module handling PDF creation and image embedding
- **app.pdf:** Final application report containing this chart
- **project_app.pdf:** Submission-ready report containing this chart
- **Databento API:** Source of all underlying market price data

## Cross-Platform Compatibility

The PNG format ensures universal compatibility across all operating systems (Windows, macOS, Linux), PDF readers (Adobe, web viewers, native OS viewers), and image applications. The RGBA color model supports transparency, useful for professional PDF layouts. Non-interlaced encoding optimizes file compression while maintaining visual quality appropriate for financial documentation.

## Market Context and Significance

As a Russell 2000 proxy, M2K represents the performance of approximately 2,000 small-cap and mid-cap U.S. companies, distinct from the large-cap focus of major indices. Small-cap stocks often exhibit different risk/return characteristics than large-caps, and traders analyzing M2K can assess whether smaller companies are outperforming or underperforming the broader market. This is particularly important for growth-oriented trading strategies and understanding different market segments' relative strength.

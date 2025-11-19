# MYM_chart.png Documentation

## File Metadata

**Filename:** MYM_chart.png
**File Type:** PNG (Portable Network Graphics) image
**MIME Type:** image/png
**File Size:** 9.8 KB (10,035 bytes)
**Dimensions:** 358 pixels × 153 pixels
**Color Depth:** 8-bit/color RGBA (Red, Green, Blue, Alpha channels)
**Encoding:** Non-interlaced PNG
**Location:** `/home/user/tradingbuddy/static/MYM_chart.png`
**Last Modified:** November 18, 2024, 21:42 UTC

## Purpose and Context

MYM_chart.png is a cumulative percentage returns visualization for the MYM (Micro E-mini Dow Jones) futures contract. The Dow Jones Industrial Average represents the largest and most established blue-chip companies in the U.S. economy, making MYM a key indicator of large-cap equity performance. This chart is generated as part of the TradingBuddy application's comprehensive analysis of equity futures markets, providing traders with visual insights into the performance of established, mature companies.

MYM is one of four equity futures contracts analyzed by TradingBuddy (alongside MES, MNQ, and M2K), offering a balanced perspective on different segments of the U.S. equity market, from large-cap blue chips to smaller-cap growth stocks.

## Generation Method

The MYM_chart.png is created through an automated process within the TradingBuddy application:

1. **Data Retrieval:** End-of-day closing price data for the MYM contract is fetched from the Databento API, spanning a three-month historical period of continuous trading data.

2. **Data Processing:** The raw closing price data is processed using pandas for data cleaning, alignment, and handling of market holidays, and numpy for efficient numerical calculations.

3. **Return Calculations:** The processing pipeline calculates daily percentage changes and cumulatively aggregates these returns to show the total performance trajectory over the three-month analysis window.

4. **Chart Generation:** Matplotlib is employed to create a professional line chart depicting cumulative percentage returns, with appropriate axes, labels, and formatting for financial data presentation.

5. **PNG Export:** The completed matplotlib figure is exported to PNG format with dimensions of 358×153 pixels, optimized for clean embedding within multi-section PDF layouts.

6. **Storage:** The PNG file is persisted to the `/home/user/tradingbuddy/static/` directory, where it remains available for PDF report generation and reference purposes.

## Visual Description

The MYM_chart.png presents a professional, clearly formatted line chart showing the cumulative percentage return performance of the Micro E-mini Dow Jones contract over a three-month period. Visual characteristics include:

- **X-axis:** Sequential trading dates spanning the three-month analysis period, with key date markers displayed at regular intervals
- **Y-axis:** Cumulative percentage return values, ranging from negative returns (losses) to positive returns (gains), clearly marked with percentage labels
- **Return Line:** A prominently displayed line (typically blue) tracing the continuous path of cumulative performance from the start date to the most recent data point
- **Background:** Professional, neutral background with subtle grid lines for easy value estimation and visual reference
- **Color Consistency:** Colors chosen for print readiness and clear visibility when embedded in PDF documents
- **Compact Proportions:** 358×153 pixel dimensions, slightly narrower than some companion charts but maintaining the same height, optimized for flexible PDF layout arrangements

The chart allows traders to instantly assess whether the Dow Jones (as represented by MYM futures) has appreciated or depreciated over the analysis period, and to identify major trend changes or price movements.

## Usage in TradingBuddy Project

MYM_chart.png is integrated into the TradingBuddy workflow as follows:

1. **Application Execution:** When TradingBuddy runs with MYM included in the symbols dictionary, the chart is automatically generated as part of the equities analysis pipeline.

2. **Report Inclusion:** The chart is embedded into the final PDF reports (app.pdf or project_app.pdf) using the fpdf2 library, appearing in the blue-chip equity section.

3. **Data File Association:** The chart is generated alongside MYM.csv, which contains the underlying end-of-day closing price data used for calculations.

4. **Statistical Pairing:** The chart works alongside summary statistics for MYM including:
   - Current MYM price relative to the 3-month high and low range
   - Daily move standard deviations (a measure of price volatility)
   - Total 3-month percentage return (visible as the net change from chart start to end)

5. **Comparative Context:** The MYM chart appears in the PDF report alongside MES, MNQ, and M2K charts, enabling traders to compare blue-chip equity performance (MYM) against broader market indices (MES), technology-focused indices (MNQ), and small-cap indices (M2K).

6. **Blue-Chip Analysis:** MYM provides specific insight into the largest, most established U.S. corporations, complementing broader market views and offering a focused view of the highest-market-cap segments.

## Technical Specifications

- **Format:** Non-interlaced PNG for universal compatibility and efficient display
- **Color Model:** RGBA with 8-bit per channel, supporting transparency and smooth color transitions
- **Raster Type:** Fixed-resolution pixel image; scaling requires interpolation and may affect quality
- **Aspect Ratio:** Approximately 2.34:1, a horizontal rectangle optimized for side-by-side placement in report layouts
- **File Efficiency:** 9.8 KB highly optimized, among the smallest of the chart files while maintaining full visual quality
- **Compression:** PNG compression algorithm optimized for efficient storage without quality loss

## Data Processing Pipeline

MYM_chart.png data originates from Databento and undergoes the following transformation:

1. API call to Databento for MYM end-of-day prices
2. Pandas-based data cleaning and validation
3. Numpy-based percentage return calculations
4. Cumulative return aggregation across three months
5. Matplotlib figure creation with appropriate styling
6. PNG export at 358×153 resolution with RGBA support
7. File storage and PDF integration via fpdf2

## Related Project Files

- **MYM.csv:** Raw end-of-day closing price data
- **zc_matplotlib.py:** Chart generation module
- **zd_fpdf.py:** PDF embedding and layout module
- **app.pdf:** Final application report containing this chart
- **project_app.pdf:** Submission report containing this chart
- **Databento API:** Source of the underlying market data

## Print and Digital Compatibility

The PNG format ensures compatibility across all major operating systems and PDF readers. The RGBA color space allows for professional layering and transparency effects in PDF contexts. The non-interlaced encoding provides fast loading while maintaining high compression, making it ideal for embedded use in electronic documents. The 358-pixel width (slightly narrower than some companion charts) allows for flexible layout arrangements in multi-chart PDF sections.

## Market Context

As a Dow Jones futures proxy, MYM represents the performance of 30 of the largest and most influential U.S. companies including Apple, Microsoft, Visa, and others. Traders analyzing MYM performance gain insight into large-cap, blue-chip equity market sentiment and can compare this conservative segment of the market against the broader market (MES), growth-oriented technology (MNQ), and smaller-cap opportunities (M2K).

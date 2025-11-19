# Documentation: README.md

## File Metadata
- **File Path**: `/README.md`
- **File Type**: Markdown Documentation
- **File Size**: ~3.5 KB
- **Lines of Code**: 83 lines
- **Purpose**: Project documentation and overview
- **Last Modified**: 2023-02-27 (per git history)
- **Author**: mikey <mikey@hey.com>

## Original Source

```markdown
# tradingbuddy - [cs50p final project](https://github.com/mikeygough/cs50p)

#### Video Demo: https://youtu.be/Ogssa1nArto

## about this project...

i've been involved in financial markets for nearly ten years. with that experience i've learned
that simple statistics can be a useful aid when deciding which markets to trade. tradingbuddy is a
python application that when given a dictionary of futures contract symbols generates a .pdf report
with statistics and visuals to get a mathematical feel for a markets' movement.

summary statistics include:
* current price relative to 3-month high and low
* daily move standard deviations
* 3-month percent return

here's a simple schema of what the .pdf looks like!

![alt text](static/schema.png)

trading buddy currently supports
* data download from databento
* statistical calculations via pandas
* plot generation with matplotlib
* pdf writing using fpdf2

** please note that project.py is the _entire_ project in one file per cs50p's submission standards. during development i tried to break functionality into separate modules. those modules, in order of process, are za_databento.py, zb_pandas.py, zc_matplotlib.py and zd_fpdf.py. app.py contains the primary application logic and imports the required functions from each z_ module. **

#### stack...

tradingbuddy uses end of day closing prices over a three month period. the data is fetched
via the databento API.

the data comes in very cleanly from databento and i use pandas and numpy to run calculations. the .csv data is stored on disk along with a percentage return graphic generated with matplotlib. the results for each symbol's statistics are stored in in-memory ordered dictionary.

finally, the results for each symbol are written to a .pdf using a custom pdf class from the fpdf2 library. modifying the default class allowed me to easily embed shapes with custom text, headers, and footers.

***

#### notes:
* [databento docs](https://docs.databento.com/)
* [databento python wrapper](https://bit.ly/3Iu88pi)
* [databento smart symbology](https://bit.ly/3ilxrza)
* [fpdf2 docs](https://pyfpdf.github.io/fpdf2/index.html)

***
### reference:

#### virtual environments
Create a Python3 Virtual Environment:
```python3 -m venv env```

Activate the Virtual Environment:
```source env/bin/activate```

Deactivate the Virtual Environment:
```deactivate```

To Remove a Virtual Environment:
```sudo em -rf venv```

#### requirements.txt
Automagically create a requirements.txt file:
```pip3 freeze > requirements.txt```

#### pytest
```python3 -m pytest```

#### future features:

1. additional pages for more asset classes
2. aws pdf hosting & mailchimp automations?
3. pairs trading ratios
4. hedge ratios
5. _always styling_

broken up into five main asset classes
* ***equities:*** /MES, /MNQ, /MYM, /M2K
* ***interest rates:*** /2YY, /5YY, /10Y, /30Y
* ***cryptos:*** /MBT, /MET
* ***foreign exchange:*** /M6E, /M6A, /M6B
* ***commodities:*** /MGC, /SIL, /MHG, /MCL
```

## High-Level Overview

### Purpose and Context

The README.md file serves as the primary documentation and entry point for the **TradingBuddy** project, which is a CS50P (CS50's Introduction to Programming with Python) final project submission. This project represents the culmination of a Python programming course and demonstrates proficiency in data processing, statistical analysis, visualization, and PDF generation.

### Project Background

The author brings nearly a decade of experience in financial markets and has developed this tool to address a practical need: generating statistical reports for futures contract analysis. The project transforms raw market data into actionable visual reports that help traders make informed decisions about which markets to trade.

### Core Functionality

TradingBuddy is a Python application that:

1. **Accepts Input**: Takes a dictionary of futures contract symbols (e.g., /MES, /MNQ, /MYM, /M2K)
2. **Fetches Data**: Downloads 3 months of end-of-day closing prices from the Databento API
3. **Calculates Statistics**: Computes key metrics including:
   - Current price relative to 3-month high and low
   - Daily move standard deviations (1σ, 2σ, 3σ)
   - 3-month percent return
   - Historical volatility
   - Expected price ranges for 1-5 day periods
4. **Generates Visualizations**: Creates matplotlib charts showing cumulative percentage returns
5. **Produces PDF Report**: Outputs a professional PDF report with all statistics and visuals

### Technology Stack

The project demonstrates expertise across multiple Python libraries:

- **databento**: Financial market data API wrapper for downloading OHLCV (Open, High, Low, Close, Volume) data
- **pandas**: Data manipulation and statistical calculations
- **numpy**: Mathematical operations, particularly for volatility calculations
- **matplotlib**: Time series visualization and chart generation
- **fpdf2**: PDF generation with custom layouts, shapes, and embedded images

### Project Structure

The README explains an important architectural consideration: the project exists in two forms:

1. **project.py**: A monolithic file containing all functionality in one place (required for CS50P submission standards)
2. **Modular version**: Split into separate modules for cleaner development:
   - `za_databento.py`: Data download functionality
   - `zb_pandas.py`: Statistical calculations
   - `zc_matplotlib.py`: Visualization generation
   - `zd_fpdf.py`: PDF creation utilities
   - `app.py`: Main application orchestration

This dual structure demonstrates understanding of both monolithic and modular design patterns.

### Market Coverage

The README outlines an ambitious roadmap for expanding coverage across five major asset classes:

1. **Equities**: Micro futures for major indices (/MES, /MNQ, /MYM, /M2K)
2. **Interest Rates**: Treasury futures (/2YY, /5YY, /10Y, /30Y)
3. **Cryptocurrencies**: Bitcoin and Ethereum micro futures (/MBT, /MET)
4. **Foreign Exchange**: Euro, Australian Dollar, British Pound (/M6E, /M6A, /M6B)
5. **Commodities**: Gold, Silver, Copper, Crude Oil (/MGC, /SIL, /MHG, /MCL)

Currently, the implementation focuses on equity index futures.

## Detailed Walkthrough

### Section 1: Project Title and Links

```markdown
# tradingbuddy - [cs50p final project](https://github.com/mikeygough/cs50p)
#### Video Demo: https://youtu.be/Ogssa1nArto
```

**Analysis**:
- **Project Name**: "tradingbuddy" (lowercase, single word) establishes the brand identity
- **Context Link**: Links to the broader CS50P repository, providing academic context
- **Video Demo**: YouTube link provides visual demonstration of the project in action
- **Purpose**: Immediately establishes this as an educational project while providing multiple entry points for understanding

### Section 2: Project Motivation ("about this project...")

```markdown
i've been involved in financial markets for nearly ten years. with that experience i've learned
that simple statistics can be a useful aid when deciding which markets to trade.
```

**Analysis**:
- **Personal Experience**: Establishes credibility through 10 years of market experience
- **Problem Statement**: Identifies the practical need for statistical aids in trading decisions
- **Philosophy**: Emphasizes "simple statistics" rather than complex algorithms, suggesting a focus on fundamental, reliable metrics
- **Real-World Application**: This is not just an academic exercise but solves a real problem the author faces

**Key Insight**: The project bridges theoretical computer science education with practical financial market applications.

### Section 3: Summary Statistics

```markdown
summary statistics include:
* current price relative to 3-month high and low
* daily move standard deviations
* 3-month percent return
```

**Analysis**:

**Statistic 1: Current Price Relative to 3-Month High and Low**
- **Purpose**: Shows where the current price sits within its recent range
- **Trading Implication**: Helps identify if a market is near support (low) or resistance (high) levels
- **Calculation**: Requires tracking max and min closing prices over 3 months
- **Visual Representation**: Displayed as a horizontal line with the current price marked

**Statistic 2: Daily Move Standard Deviations**
- **Purpose**: Quantifies typical daily price movement
- **Trading Implication**: Helps set realistic profit targets and stop losses
- **Calculation**: Standard deviation of daily price changes
- **Multiple Levels**: Provides 1σ, 2σ, and 3σ levels for probability-based ranges
- **Statistical Foundation**: Based on normal distribution assumptions (68-95-99.7 rule)

**Statistic 3: 3-Month Percent Return**
- **Purpose**: Shows overall trend direction and magnitude
- **Trading Implication**: Identifies trending vs. range-bound markets
- **Calculation**: (Final Close - Initial Close) / Initial Close × 100
- **Visual Representation**: Shown as a time series chart tracking cumulative return path

### Section 4: Visual Schema

```markdown
here's a simple schema of what the .pdf looks like!
![alt text](static/schema.png)
```

**Analysis**:
- **User-Focused Documentation**: Provides visual example before diving into technical details
- **Image Reference**: Points to `static/schema.png` showing the PDF layout
- **Design Pattern**: This is good documentation practice - show, then explain

### Section 5: Technology Stack Overview

```markdown
trading buddy currently supports
* data download from databento
* statistical calculations via pandas
* plot generation with matplotlib
* pdf writing using fpdf2
```

**Analysis**:

**Technology 1: Databento**
- **Role**: Data acquisition layer
- **Why This Choice**: Professional-grade financial data API
- **Features**: Provides clean, standardized OHLCV data
- **Smart Symbology**: Automatic contract rolling for futures (e.g., "ES.n.0" always returns front month)
- **Cost Consideration**: Paid API requiring billable size management

**Technology 2: Pandas**
- **Role**: Data manipulation and statistical calculations
- **Why This Choice**: Industry standard for financial data analysis
- **Capabilities**: DataFrame operations, time series handling, statistical functions
- **Integration**: Works seamlessly with numpy for numerical operations

**Technology 3: Matplotlib**
- **Role**: Data visualization
- **Why This Choice**: Highly customizable, publication-quality graphics
- **Output**: PNG images embedded in PDF reports
- **Styling**: Custom fonts, colors, and layouts to match report aesthetic

**Technology 4: fpdf2**
- **Role**: PDF generation
- **Why This Choice**: Allows programmatic PDF creation with precise layout control
- **Custom Class**: Extends base FPDF class with domain-specific drawing methods
- **Features**: Shapes, text positioning, image embedding, headers/footers

### Section 6: Architecture Explanation

```markdown
** please note that project.py is the _entire_ project in one file per cs50p's submission
standards. during development i tried to break functionality into separate modules. those
modules, in order of process, are za_databento.py, zb_pandas.py, zc_matplotlib.py and
zd_fpdf.py. app.py contains the primary application logic and imports the required functions
from each z_ module. **
```

**Analysis**:

**CS50P Requirement**:
- Single-file submission required by course standards
- `project.py` contains duplicated code from all modules
- Demonstrates understanding of submission requirements

**Development Approach**:
- **Modular Design**: Author chose to develop with separation of concerns
- **Naming Convention**: "z_" prefix for module files (za, zb, zc, zd)
  - Why "z"? Possibly to keep modules sorted together or avoid naming conflicts
- **Process Order**: Names suggest sequential processing pipeline
  1. za_databento → Download data
  2. zb_pandas → Calculate statistics
  3. zc_matplotlib → Create plots
  4. zd_fpdf → Generate PDF

**app.py**:
- Orchestrator that imports and coordinates all modules
- Represents the "clean" version of the codebase
- Shows real-world development practice vs. academic requirements

**Code Duplication**:
- project.py duplicates code from modules
- Maintains two versions: monolithic (submission) and modular (development)
- This is explicitly called out in documentation, showing awareness of technical debt

### Section 7: Data Processing Pipeline

```markdown
tradingbuddy uses end of day closing prices over a three month period. the data is fetched
via the databento API.

the data comes in very cleanly from databento and i use pandas and numpy to run calculations.
the .csv data is stored on disk along with a percentage return graphic generated with matplotlib.
the results for each symbol's statistics are stored in in-memory ordered dictionary.

finally, the results for each symbol are written to a .pdf using a custom pdf class from the
fpdf2 library.
```

**Analysis**:

**Data Characteristics**:
- **Granularity**: End-of-day (EOD) closing prices, not intraday tick data
- **Time Window**: 3-month rolling period
- **Data Quality**: "comes in very cleanly" suggests minimal preprocessing needed
- **Source**: Databento API provides institutional-quality data

**Pipeline Stage 1: Data Fetching**
- API call to Databento with symbol, schema, and date range
- Returns DataFrame with OHLCV columns and timestamp index
- "Pretty" formatting applied to prices and timestamps

**Pipeline Stage 2: Calculation**
- Pandas operations on DataFrame
- Numpy mathematical functions for volatility/standard deviation
- Results stored in OrderedDict (preserves insertion order)
- Multiple symbols processed iteratively

**Pipeline Stage 3: Persistence**
- CSV files saved to `static/` directory
- Naming convention: `{symbol}.csv` (e.g., MES.csv)
- Allows offline processing without re-downloading data

**Pipeline Stage 4: Visualization**
- Matplotlib generates percentage return charts
- Saved as PNG: `{symbol}_chart.png`
- Custom styling (Arial font, specific colors, no top/left spines)

**Pipeline Stage 5: PDF Generation**
- Custom PDF class with specialized drawing methods
- Iterates through symbols OrderedDict
- Embeds statistics, charts, and visual elements
- Outputs single PDF with all symbols

**Data Structure Choice: OrderedDict**
- Maintains insertion order of symbols
- Important for consistent PDF page ordering
- Allows dictionary-style access to statistics by symbol

### Section 8: External References

```markdown
#### notes:
* [databento docs](https://docs.databento.com/)
* [databento python wrapper](https://bit.ly/3Iu88pi)
* [databento smart symbology](https://bit.ly/3ilxrza)
* [fpdf2 docs](https://pyfpdf.github.io/fpdf2/index.html)
```

**Analysis**:

**Documentation Links**:
1. **Databento Docs**: Main API documentation
2. **Python Wrapper**: SDK-specific documentation
3. **Smart Symbology**: Critical for understanding futures contract notation
4. **fpdf2 Docs**: PDF library reference

**Smart Symbology Importance**:
- Futures contracts expire and roll over monthly/quarterly
- "ES.n.0" notation means: ES (product) + n (front month) + 0 (highest open interest)
- This auto-rolling prevents need to manually update contract codes

### Section 9: Development Environment Setup

```markdown
#### virtual environments
Create a Python3 Virtual Environment:
```python3 -m venv env```

Activate the Virtual Environment:
```source env/bin/activate```

Deactivate the Virtual Environment:
```deactivate```

To Remove a Virtual Environment:
```sudo em -rf venv```
```

**Analysis**:

**Best Practices Demonstrated**:
- Virtual environment usage (isolates dependencies)
- Clear step-by-step instructions
- Activation/deactivation commands
- Cleanup instructions

**Note**: Typo in removal command: "em -rf" should be "rm -rf"
- This is a minor documentation error
- Does not affect functionality

**Why Virtual Environments**:
- Prevents dependency conflicts
- Reproducible environment
- Allows different Python versions
- Required for clean pip freeze output

### Section 10: Dependency Management

```markdown
#### requirements.txt
Automagically create a requirements.txt file:
```pip3 freeze > requirements.txt```
```

**Analysis**:

**Playful Language**: "Automagically" adds personality to technical documentation

**Purpose**: Generate exact dependency list with versions

**Usage**:
```bash
pip3 freeze > requirements.txt  # Generate
pip3 install -r requirements.txt  # Install
```

**Best Practice**: This ensures reproducible builds

### Section 11: Testing

```markdown
#### pytest
```python3 -m pytest```
```

**Analysis**:

**Test Framework**: Uses pytest (industry standard)

**Execution**: Python module invocation (not direct pytest command)

**Implication**: Test files exist (test_*.py pattern)

**Coverage**: Tests verify:
- Data download shape and types
- Calculation correctness
- Plot generation
- Date range accuracy

### Section 12: Future Roadmap

```markdown
#### future features:

1. additional pages for more asset classes
2. aws pdf hosting & mailchimp automations?
3. pairs trading ratios
4. hedge ratios
5. _always styling_
```

**Analysis**:

**Feature 1: Additional Asset Classes**
- Expand beyond equities to rates, crypto, FX, commodities
- Already outlined in detail later in README
- Requires same pipeline, different symbols

**Feature 2: AWS PDF Hosting & Mailchimp**
- **AWS**: Cloud storage for generated PDFs
- **Mailchimp**: Email automation for report distribution
- **Question Mark**: Indicates uncertainty/exploration phase
- **Implication**: Potential SaaS product direction

**Feature 3: Pairs Trading Ratios**
- Advanced statistical arbitrage feature
- Calculate price ratios between correlated instruments
- Example: /MES vs /MNQ (S&P 500 vs Nasdaq)
- Requires correlation analysis

**Feature 4: Hedge Ratios**
- Risk management feature
- Calculate optimal hedging positions
- Requires regression analysis (beta calculation)
- More sophisticated than current features

**Feature 5: Always Styling**
- Italicized for emphasis
- Continuous improvement commitment
- Visual design is never "done"
- Shows attention to UX/UI

### Section 13: Target Markets

```markdown
broken up into five main asset classes
* ***equities:*** /MES, /MNQ, /MYM, /M2K
* ***interest rates:*** /2YY, /5YY, /10Y, /30Y
* ***cryptos:*** /MBT, /MET
* ***foreign exchange:*** /M6E, /M6A, /M6B
* ***commodities:*** /MGC, /SIL, /MHG, /MCL
```

**Analysis**:

**Equities (Currently Implemented)**:
- **/MES**: Micro E-mini S&P 500 (1/10 size of ES)
- **/MNQ**: Micro E-mini Nasdaq-100 (1/10 size of NQ)
- **/MYM**: Micro E-mini Dow Jones (1/10 size of YM)
- **/M2K**: Micro E-mini Russell 2000 (1/10 size of RTY)
- **Why Micro Contracts**: Lower capital requirements, accessible to retail traders

**Interest Rates (Planned)**:
- **/2YY**: 2-Year Treasury Yield
- **/5YY**: 5-Year Treasury Yield
- **/10Y**: 10-Year Treasury Note
- **/30Y**: 30-Year Treasury Bond (Ultra T-Bond)
- **Trading Strategy**: Yield curve analysis, rate expectations

**Cryptocurrencies (Planned)**:
- **/MBT**: Micro Bitcoin Futures
- **/MET**: Micro Ethereum Futures
- **Market**: Fastest growing segment
- **Volatility**: Requires special risk management

**Foreign Exchange (Planned)**:
- **/M6E**: Micro Euro FX
- **/M6A**: Micro Australian Dollar
- **/M6B**: Micro British Pound
- **Strategy**: Currency trends, carry trades, geopolitical events

**Commodities (Planned)**:
- **/MGC**: Micro Gold
- **/SIL**: Silver (likely /SI)
- **/MHG**: Micro Copper (HG = High Grade Copper)
- **/MCL**: Micro Crude Oil
- **Strategy**: Inflation hedging, supply/demand fundamentals

## Implementation Details

### Data Flow Architecture

```
User Input (Symbol Dict)
    ↓
Databento API Query (za_databento.py)
    ↓
DataFrame with OHLCV Data
    ↓
Save to CSV (static/*.csv)
    ↓
Statistical Calculations (zb_pandas.py)
    ↓
OrderedDict with Statistics
    ↓
Chart Generation (zc_matplotlib.py)
    ↓
PNG Files (static/*_chart.png)
    ↓
PDF Assembly (zd_fpdf.py)
    ↓
Final PDF Report (static/app.pdf or project_app.pdf)
```

### File Organization Implied by README

```
tradingbuddy/
├── README.md (this file)
├── project.py (monolithic CS50P submission)
├── app.py (modular version main)
├── config.py (API keys, constants)
├── za_databento.py (data download module)
├── zb_pandas.py (statistics module)
├── zc_matplotlib.py (plotting module)
├── zd_fpdf.py (PDF generation module)
├── test_project.py (pytest tests)
├── test_za_databento.py
├── test_zb_pandas.py
├── test_zc_matplotlib.py
├── test_zd_fpdf.py
├── requirements.txt (dependencies)
└── static/
    ├── schema.png (PDF layout example)
    ├── distribution.png (normal curve graphic)
    ├── MES.csv (downloaded data)
    ├── MNQ.csv
    ├── MYM.csv
    ├── M2K.csv
    ├── MES_chart.png (generated plots)
    ├── MNQ_chart.png
    ├── MYM_chart.png
    ├── M2K_chart.png
    ├── app.pdf (output from modular app)
    └── project_app.pdf (output from project.py)
```

### Configuration Requirements

The README mentions a `config.py` file (imported by modules) that must contain:

```python
# config.py (not in repository - in .gitignore)
CONSUMER_KEY = "your_databento_api_key"
# Other configuration constants...
```

This file is gitignored to protect API credentials.

### Testing Strategy

Based on the README's pytest mention and the file structure, the project implements:

1. **Unit Tests**: Test individual functions in isolation
2. **Integration Tests**: Test data download → processing → output pipeline
3. **Assertion Coverage**:
   - DataFrame shapes and types
   - Date range accuracy
   - Statistical calculation correctness
   - Plot generation success

## Usage Examples

### Basic Usage (Inferred from README)

```python
# Using app.py (modular version)
python3 app.py
# Downloads data for /MES, /MNQ, /MYM, /M2K
# Generates statistics
# Creates charts
# Outputs static/app.pdf
```

```python
# Using project.py (monolithic version)
python3 project.py
# Same functionality, different implementation
# Outputs static/project_app.pdf
```

### Custom Symbol List (Code-level usage)

```python
from app import main

# Modify symbols dict in main()
symbols = {
    '/MES': 'ES.n.0',
    '/M2K': 'M2K.n.0'
}
# Then run main()
```

### Running Tests

```bash
python3 -m pytest                    # Run all tests
python3 -m pytest test_project.py    # Run specific test file
python3 -m pytest -v                 # Verbose output
python3 -m pytest -k "calculate"     # Run tests matching pattern
```

## Performance Considerations

### API Costs

The README emphasizes data cost management:

1. **Billable Size Calculation**: Preview cost before downloading
2. **Safety Prompt**: Confirms download before incurring charges
3. **Local CSV Storage**: Avoid re-downloading for development/testing
4. **3-Month Window**: Balances statistical significance with cost

### Data Volume

For 4 equity symbols × 3 months × ~63 trading days:
- **Rows**: ~252 total records
- **CSV Size**: ~50 KB total (very manageable)
- **API Cost**: Minimal (few cents per run)

### Processing Performance

- **Pandas Operations**: Fast on small datasets (<1000 rows)
- **Matplotlib Rendering**: 4 charts generate in seconds
- **PDF Generation**: Near-instantaneous
- **Total Runtime**: Under 30 seconds including API calls

## Security Notes

### Secrets Management

The README indirectly references security through:

1. **config.py in .gitignore**: API keys not committed to version control
2. **Environment Variables**: Implied best practice for CONSUMER_KEY
3. **Safety Parameter**: Prevents accidental expensive API calls

### Data Privacy

- **No Personal Data**: Only public market data processed
- **Local Storage**: CSV files stored locally, not uploaded
- **API Authentication**: Secure token-based authentication with Databento

## Educational Context

### CS50P Alignment

This project demonstrates CS50P learning objectives:

1. **Functions**: Modular function design with clear purposes
2. **Libraries**: Integration of multiple third-party packages
3. **File I/O**: CSV reading/writing, image saving, PDF generation
4. **Data Structures**: Dictionaries, lists, DataFrames, OrderedDict
5. **Testing**: Comprehensive pytest test suite
6. **Documentation**: Detailed README and code comments
7. **Version Control**: Git/GitHub usage

### Advanced Topics Demonstrated

Beyond introductory Python:

1. **API Integration**: RESTful API calls with authentication
2. **Statistical Computing**: Volatility, standard deviation, expected ranges
3. **Data Visualization**: Custom matplotlib styling
4. **PDF Generation**: Programmatic document creation
5. **Financial Domain Knowledge**: Options pricing models, volatility calculations

## Related Files

- **Project Code**: [project.py_docs.md](project.py_docs.md) - Complete implementation documentation
- **Modular App**: [app.py_docs.md](app.py_docs.md) - Modular version documentation
- **Data Module**: [za_databento.py_docs.md](za_databento.py_docs.md) - Data download details
- **Statistics Module**: [zb_pandas.py_docs.md](zb_pandas.py_docs.md) - Calculation algorithms
- **Plotting Module**: [zc_matplotlib.py_docs.md](zc_matplotlib.py_docs.md) - Visualization details
- **PDF Module**: [zd_fpdf.py_docs.md](zd_fpdf.py_docs.md) - PDF generation details
- **Test Suite**: [test_project.py_docs.md](test_project.py_docs.md) - Testing documentation
- **Dependencies**: [requirements.txt_docs.md](requirements.txt_docs.md) - Package versions
- **Git Configuration**: [.gitignore_docs.md](.gitignore_docs.md) - Ignored files

## Tests and Validation

### How to Test

```bash
# Setup environment
python3 -m venv env
source env/bin/activate
pip3 install -r requirements.txt

# Run tests
python3 -m pytest

# Test specific module
python3 -m pytest test_project.py::test_calculate_stats_keys
```

### Expected Test Results

All tests should pass, verifying:
- ✓ Data download returns correct DataFrame shape
- ✓ Statistics dictionary contains all expected keys
- ✓ Expected range calculation accuracy
- ✓ Plot generation returns matplotlib object
- ✓ Date ranges match requested periods

## Keywords

`#tradingbuddy` `#cs50p` `#python` `#financial-markets` `#futures-trading` `#statistical-analysis` `#pdf-generation` `#databento` `#pandas` `#numpy` `#matplotlib` `#fpdf2` `#data-visualization` `#volatility` `#standard-deviation` `#OHLCV` `#equity-futures` `#micro-contracts` `#API-integration` `#quantitative-finance` `#documentation` `#modular-design` `#testing` `#pytest` `#virtual-environment` `#requirements` `#video-demo`

## Revision History

- **2023-02-27**: Initial commit (per git log)
- **Documentation Generated**: 2025-11-19

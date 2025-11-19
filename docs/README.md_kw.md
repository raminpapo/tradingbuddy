# Keyword Index: README.md

## A

### API
**Description**: Application Programming Interface used to fetch financial data from Databento
**Context**: The project uses the Databento API to download OHLCV (Open, High, Low, Close, Volume) data for futures contracts
**Links**: [README.md_docs.md#technology-stack-overview](README.md_docs.md#technology-stack-overview)

### app.py
**Description**: Main application file containing orchestration logic for the modular version of TradingBuddy
**Context**: Imports functions from za_databento, zb_pandas, zc_matplotlib, and zd_fpdf modules
**Links**: [README.md_docs.md#architecture-explanation](README.md_docs.md#architecture-explanation)

### Asset Classes
**Description**: Five major categories of financial instruments: equities, interest rates, cryptos, foreign exchange, and commodities
**Context**: TradingBuddy's roadmap includes expanding support to all five asset classes
**Links**: [README.md_docs.md#market-coverage](README.md_docs.md#market-coverage)

### AWS
**Description**: Amazon Web Services - cloud platform mentioned as potential PDF hosting solution
**Context**: Future feature consideration for hosting generated PDF reports
**Links**: [README.md_docs.md#future-roadmap](README.md_docs.md#future-roadmap)

## C

### config.py
**Description**: Configuration file containing API keys and constants (gitignored for security)
**Context**: Imported by modules to access CONSUMER_KEY for Databento authentication
**Links**: [README.md_docs.md#configuration-requirements](README.md_docs.md#configuration-requirements)

### CS50P
**Description**: CS50's Introduction to Programming with Python - the course for which this project was created
**Context**: Final project submission with specific requirement for single-file implementation
**Links**: [README.md_docs.md#purpose-and-context](README.md_docs.md#purpose-and-context)

### CSV
**Description**: Comma-Separated Values file format used to store downloaded market data
**Context**: Data saved to static/*.csv files for offline processing
**Links**: [README.md_docs.md#data-processing-pipeline](README.md_docs.md#data-processing-pipeline)

## D

### Databento
**Description**: Financial data API provider offering clean, institutional-quality market data
**Context**: Primary data source for the project, provides OHLCV data via Python wrapper
**Links**: [README.md_docs.md#technology-stack-overview](README.md_docs.md#technology-stack-overview), [README.md_docs.md#external-references](README.md_docs.md#external-references)

### Daily Move Standard Deviations
**Description**: Statistical measure of typical daily price movement (1σ, 2σ, 3σ)
**Context**: One of the three key statistics calculated and displayed in PDF reports
**Links**: [README.md_docs.md#summary-statistics](README.md_docs.md#summary-statistics)

## E

### End of Day (EOD)
**Description**: Closing price data recorded at market close each trading day
**Context**: TradingBuddy uses 3 months of EOD closing prices for analysis
**Links**: [README.md_docs.md#data-processing-pipeline](README.md_docs.md#data-processing-pipeline)

### Equities
**Description**: Stock index futures - currently the only implemented asset class
**Context**: /MES, /MNQ, /MYM, /M2K (micro futures for S&P 500, Nasdaq, Dow, Russell 2000)
**Links**: [README.md_docs.md#target-markets](README.md_docs.md#target-markets)

### Expected Range
**Description**: Calculated probability-based price range for future periods (1-5 days)
**Context**: Uses historical volatility to estimate likely price movements
**Links**: [README.md_docs.md#summary-statistics](README.md_docs.md#summary-statistics)

## F

### fpdf2
**Description**: Python library for PDF generation with precise layout control
**Context**: Used to create custom PDF reports with shapes, text, and embedded images
**Links**: [README.md_docs.md#technology-stack-overview](README.md_docs.md#technology-stack-overview)

### Futures Contracts
**Description**: Derivative contracts to buy/sell an asset at a future date
**Context**: Primary financial instruments analyzed by TradingBuddy
**Links**: [README.md_docs.md#core-functionality](README.md_docs.md#core-functionality)

### Future Features
**Description**: Planned enhancements including additional asset classes, AWS hosting, pairs trading, and hedge ratios
**Context**: Roadmap for project expansion beyond current equity focus
**Links**: [README.md_docs.md#future-roadmap](README.md_docs.md#future-roadmap)

## H

### Hedge Ratios
**Description**: Optimal position sizing for risk management between correlated instruments
**Context**: Planned future feature requiring regression analysis (beta calculation)
**Links**: [README.md_docs.md#future-roadmap](README.md_docs.md#future-roadmap)

### High-Low-Close
**Description**: Visual representation showing current price relative to 3-month range
**Context**: Displayed as horizontal line with marked positions in PDF report
**Links**: [README.md_docs.md#summary-statistics](README.md_docs.md#summary-statistics)

### Historical Volatility
**Description**: Annualized standard deviation of returns, measuring price variability
**Context**: Calculated using 252 trading days/year convention
**Links**: [README.md_docs.md#summary-statistics](README.md_docs.md#summary-statistics)

## M

### Mailchimp
**Description**: Email marketing automation platform
**Context**: Potential future integration for automated report distribution
**Links**: [README.md_docs.md#future-roadmap](README.md_docs.md#future-roadmap)

### matplotlib
**Description**: Python plotting library for creating customizable data visualizations
**Context**: Generates time series charts of percentage returns for PDF embedding
**Links**: [README.md_docs.md#technology-stack-overview](README.md_docs.md#technology-stack-overview)

### Micro Contracts
**Description**: Smaller-sized futures contracts (1/10 of standard contracts)
**Context**: Lower capital requirements, more accessible to retail traders
**Links**: [README.md_docs.md#target-markets](README.md_docs.md#target-markets)

### Modular Design
**Description**: Software architecture separating functionality into independent modules
**Context**: Development version uses za_, zb_, zc_, zd_ modules vs. monolithic project.py
**Links**: [README.md_docs.md#architecture-explanation](README.md_docs.md#architecture-explanation)

## N

### numpy
**Description**: Python library for numerical computing and mathematical operations
**Context**: Used alongside pandas for volatility calculations and statistical functions
**Links**: [README.md_docs.md#technology-stack-overview](README.md_docs.md#technology-stack-overview)

### Normal Distribution
**Description**: Statistical probability distribution (bell curve) used for price movement modeling
**Context**: Standard deviation levels based on 68-95-99.7 rule
**Links**: [README.md_docs.md#summary-statistics](README.md_docs.md#summary-statistics)

## O

### OHLCV
**Description**: Open, High, Low, Close, Volume - standard financial data format
**Context**: Data schema requested from Databento API ("ohlcv-1d" for daily bars)
**Links**: [README.md_docs.md#data-processing-pipeline](README.md_docs.md#data-processing-pipeline)

### OrderedDict
**Description**: Python dictionary that maintains insertion order
**Context**: Stores statistics for each symbol, ensuring consistent PDF page ordering
**Links**: [README.md_docs.md#data-processing-pipeline](README.md_docs.md#data-processing-pipeline)

## P

### Pairs Trading
**Description**: Statistical arbitrage strategy trading price relationships between correlated assets
**Context**: Planned future feature for calculating ratios (e.g., /MES vs /MNQ)
**Links**: [README.md_docs.md#future-roadmap](README.md_docs.md#future-roadmap)

### pandas
**Description**: Python data analysis library with DataFrame structures
**Context**: Core library for data manipulation and statistical calculations
**Links**: [README.md_docs.md#technology-stack-overview](README.md_docs.md#technology-stack-overview)

### PDF Report
**Description**: Final output document containing all statistics and visualizations
**Context**: Generated using custom PDF class, saved to static/app.pdf or static/project_app.pdf
**Links**: [README.md_docs.md#core-functionality](README.md_docs.md#core-functionality)

### Percent Return
**Description**: Percentage change in price over 3-month period
**Context**: (Final Close - Initial Close) / Initial Close × 100
**Links**: [README.md_docs.md#summary-statistics](README.md_docs.md#summary-statistics)

### project.py
**Description**: Monolithic file containing entire project in one file per CS50P requirements
**Context**: Duplicates functionality from modular version for course submission
**Links**: [README.md_docs.md#architecture-explanation](README.md_docs.md#architecture-explanation)

### pytest
**Description**: Python testing framework used for unit and integration tests
**Context**: Test files verify data download, calculations, and plot generation
**Links**: [README.md_docs.md#testing](README.md_docs.md#testing)

### Python
**Description**: Programming language used for entire project
**Context**: CS50P focuses on Python programming fundamentals and libraries
**Links**: [README.md_docs.md#purpose-and-context](README.md_docs.md#purpose-and-context)

## R

### requirements.txt
**Description**: File listing all Python package dependencies with versions
**Context**: Generated via pip3 freeze, enables reproducible environment setup
**Links**: [README.md_docs.md#dependency-management](README.md_docs.md#dependency-management)

## S

### Schema
**Description**: Visual layout example of PDF report structure
**Context**: static/schema.png shows how final PDF is organized
**Links**: [README.md_docs.md#visual-schema](README.md_docs.md#visual-schema)

### Smart Symbology
**Description**: Databento notation for auto-rolling futures contracts
**Context**: "ES.n.0" = ES product, front month (n), highest open interest (0)
**Links**: [README.md_docs.md#external-references](README.md_docs.md#external-references), [README.md_docs.md#smart-symbology-importance](README.md_docs.md#smart-symbology-importance)

### Standard Deviation
**Description**: Statistical measure of variability/dispersion from the mean
**Context**: Daily move standard deviations (1σ, 2σ, 3σ) for probability ranges
**Links**: [README.md_docs.md#summary-statistics](README.md_docs.md#summary-statistics)

### static/
**Description**: Directory containing downloaded CSV data, generated charts, and PDF outputs
**Context**: Stores schema.png, distribution.png, *.csv, *_chart.png, and *.pdf files
**Links**: [README.md_docs.md#file-organization-implied-by-readme](README.md_docs.md#file-organization-implied-by-readme)

### Statistics
**Description**: Calculated metrics including close, high, low, return, standard deviations, and expected ranges
**Context**: Comprehensive set of 18 statistics stored in OrderedDict for each symbol
**Links**: [README.md_docs.md#summary-statistics](README.md_docs.md#summary-statistics)

## T

### Trading
**Description**: Buying and selling of financial instruments
**Context**: Project helps traders make informed decisions about which markets to trade
**Links**: [README.md_docs.md#project-background](README.md_docs.md#project-background)

### TradingBuddy
**Description**: Name of the project and PDF report
**Context**: Python application generating statistical reports for futures trading
**Links**: [README.md_docs.md#purpose-and-context](README.md_docs.md#purpose-and-context)

## V

### Video Demo
**Description**: YouTube demonstration of the project
**Context**: https://youtu.be/Ogssa1nArto shows project functionality
**Links**: [README.md_docs.md#project-title-and-links](README.md_docs.md#project-title-and-links)

### Virtual Environment
**Description**: Isolated Python environment for dependency management
**Context**: Created via python3 -m venv env, activated with source env/bin/activate
**Links**: [README.md_docs.md#development-environment-setup](README.md_docs.md#development-environment-setup)

### Visualization
**Description**: Graphical representation of data
**Context**: Matplotlib generates percentage return time series charts embedded in PDF
**Links**: [README.md_docs.md#technology-stack-overview](README.md_docs.md#technology-stack-overview)

### Volatility
**Description**: Measure of price fluctuation intensity
**Context**: Annualized historical volatility calculated as √252 × std(daily_returns)
**Links**: [README.md_docs.md#summary-statistics](README.md_docs.md#summary-statistics)

## Z

### za_databento.py
**Description**: Module handling data download from Databento API
**Context**: First module in processing pipeline (za = first in sequence)
**Links**: [README.md_docs.md#architecture-explanation](README.md_docs.md#architecture-explanation)

### zb_pandas.py
**Description**: Module for statistical calculations using pandas/numpy
**Context**: Second module in processing pipeline
**Links**: [README.md_docs.md#architecture-explanation](README.md_docs.md#architecture-explanation)

### zc_matplotlib.py
**Description**: Module for creating time series visualizations
**Context**: Third module in processing pipeline
**Links**: [README.md_docs.md#architecture-explanation](README.md_docs.md#architecture-explanation)

### zd_fpdf.py
**Description**: Module containing custom PDF class and drawing methods
**Context**: Fourth module in processing pipeline (final output generation)
**Links**: [README.md_docs.md#architecture-explanation](README.md_docs.md#architecture-explanation)

## Symbols

### /M2K
**Description**: Micro E-mini Russell 2000 futures contract
**Context**: Small-cap equity index, one of four equity symbols currently supported
**Links**: [README.md_docs.md#target-markets](README.md_docs.md#target-markets)

### /MES
**Description**: Micro E-mini S&P 500 futures contract
**Context**: Primary equity index, first symbol processed in examples
**Links**: [README.md_docs.md#target-markets](README.md_docs.md#target-markets)

### /MNQ
**Description**: Micro E-mini Nasdaq-100 futures contract
**Context**: Tech-heavy equity index futures
**Links**: [README.md_docs.md#target-markets](README.md_docs.md#target-markets)

### /MYM
**Description**: Micro E-mini Dow Jones Industrial Average futures contract
**Context**: Blue-chip equity index futures
**Links**: [README.md_docs.md#target-markets](README.md_docs.md#target-markets)

## Technical Terms

### 3-Month Period
**Description**: Time window for historical data analysis
**Context**: Balances statistical significance with API cost and recency
**Links**: [README.md_docs.md#data-characteristics](README.md_docs.md#data-characteristics)

### Billable Size
**Description**: Amount of data in bytes that will incur API charges
**Context**: Databento provides preview before download to manage costs
**Links**: [README.md_docs.md#api-costs](README.md_docs.md#api-costs)

### DataFrame
**Description**: Pandas two-dimensional labeled data structure
**Context**: Primary data structure for storing and manipulating OHLCV data
**Links**: [README.md_docs.md#data-processing-pipeline](README.md_docs.md#data-processing-pipeline)

### Safety Parameter
**Description**: Boolean flag requiring user confirmation before data download
**Context**: Prevents accidental API charges, can be disabled for testing
**Links**: [README.md_docs.md#security-notes](README.md_docs.md#security-notes)

---

**Total Unique Keywords**: 65+
**Categories**: Libraries (6), Financial Terms (15), Technical Concepts (20), File/Module Names (10), Symbols (4), Miscellaneous (10+)

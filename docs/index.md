# TradingBuddy Documentation Index

**Repository**: tradingbuddy
**Commit**: 19ef218752ad950d92281e8fe03190cd9fc2721e
**Generated**: 2025-11-19
**Total Files Documented**: 26
**Documentation Files Created**: 52 (26 comprehensive docs + 26 keyword indexes)

---

## Quick Navigation

- [📚 Comprehensive Book](comprehensive_book.md) - Complete project documentation in one file
- [🔑 Global Keywords A-Z](keywords.md) - Master keyword index across all files
- [✅ Verification Report](verification_report.md) - Link validation and quality checks
- [📋 Manifest](manifest.json) - Complete file inventory and checksums

---

## Documentation Structure

This documentation follows a structured format for every file in the repository:

- **{filename}_docs.md** - Comprehensive documentation (3,000-30,000 words)
  - File metadata
  - Original source code/content
  - High-level overview
  - Detailed walkthrough
  - Implementation details
  - Usage examples
  - Related files
  - Keywords

- **{filename}_kw.md** - Keyword index (20-200+ keywords)
  - A-Z organized
  - Descriptions and context
  - Cross-references to docs

---

## Root Directory Files

### Python Application Files

#### Main Application
- [**project.py**](project.py_docs.md) | [keywords](project.py_kw.md)
  - CS50P monolithic submission (entire project in one file)
  - 442 lines | All functions and PDF class

- [**app.py**](app.py_docs.md) | [keywords](app.py_kw.md)
  - Modular version main orchestrator
  - Imports from za_, zb_, zc_, zd_ modules

#### Data Acquisition Module
- [**za_databento.py**](za_databento.py_docs.md) | [keywords](za_databento.py_kw.md)
  - Databento API wrapper
  - Data download with cost transparency
  - Safety prompts and metadata queries

#### Statistical Analysis Module
- [**zb_pandas.py**](zb_pandas.py_docs.md) | [keywords](zb_pandas.py_kw.md)
  - Pandas/numpy calculations
  - expected_range() and calculate_stats() functions
  - 18 statistical metrics

#### Visualization Module
- [**zc_matplotlib.py**](zc_matplotlib.py_docs.md) | [keywords](zc_matplotlib.py_kw.md)
  - Matplotlib chart generation
  - Cumulative return time series plots
  - Custom styling and formatting

#### PDF Generation Module
- [**zd_fpdf.py**](zd_fpdf.py_docs.md) | [keywords](zd_fpdf.py_kw.md)
  - Custom PDF class extending fpdf2
  - draw_circle(), draw_hilo(), draw_sd() methods
  - Coordinate-based layout system

### Test Files

- [**test_project.py**](test_project.py_docs.md) | [keywords](test_project.py_kw.md)
  - 7 active pytest tests
  - Tests entire pipeline from API to calculations

- [**test_za_databento.py**](test_za_databento.py_docs.md) | [keywords](test_za_databento.py_kw.md)
  - 4 commented-out tests for data download
  - API integration testing

- [**test_zb_pandas.py**](test_zb_pandas.py_docs.md) | [keywords](test_zb_pandas.py_kw.md)
  - 2 commented-out tests for calculations
  - Statistical accuracy validation

- [**test_zc_matplotlib.py**](test_zc_matplotlib.py_docs.md) | [keywords](test_zc_matplotlib.py_kw.md)
  - 1 commented-out test for plotting
  - Visualization output verification

- [**test_zd_fpdf.py**](test_zd_fpdf.py_docs.md) | [keywords](test_zd_fpdf.py_kw.md)
  - Empty test file (visual testing challenges)
  - Proposed test strategies documented

### Configuration Files

- [**requirements.txt**](requirements.txt_docs.md) | [keywords](requirements.txt_kw.md)
  - 49 Python package dependencies
  - Exact version specifications
  - Core stack: databento, pandas, numpy, matplotlib, fpdf2, pytest

- [**.gitignore**](.gitignore_docs.md) | [keywords](.gitignore_kw.md)
  - 134 lines of ignore patterns
  - Security (config.py, env vars)
  - Build artifacts and caches
  - IDE and OS files

### Documentation

- [**README.md**](README.md_docs.md) | [keywords](README.md_kw.md)
  - Project overview and documentation
  - CS50P final project
  - Video demo, stack, future features

---

## Static Directory ([static/](static/index.md))

### Market Data (CSV)

- [**MES.csv**](static/MES.csv_docs.md) | [keywords](static/MES.csv_kw.md)
  - Micro E-mini S&P 500 Futures
  - Oct 30, 2022 - Jan 30, 2023 (79 days)
  - OHLCV data, product ID rollover

- [**MNQ.csv**](static/MNQ.csv_docs.md) | [keywords](static/MNQ.csv_kw.md)
  - Micro E-mini Nasdaq-100 Futures
  - Tech-heavy index, higher volatility

- [**MYM.csv**](static/MYM.csv_docs.md) | [keywords](static/MYM.csv_kw.md)
  - Micro E-mini Dow Jones Futures
  - 30 blue-chip companies, price-weighted

- [**M2K.csv**](static/M2K.csv_docs.md) | [keywords](static/M2K.csv_kw.md)
  - Micro Russell 2000 Futures
  - Small-cap index, highest volatility

### Generated Charts (PNG)

- [**MES_chart.png**](static/MES_chart.png_docs.md) | [keywords](static/MES_chart.png_kw.md)
  - S&P 500 cumulative return chart
  - 367×157 pixels, RGBA

- [**MNQ_chart.png**](static/MNQ_chart.png_docs.md) | [keywords](static/MNQ_chart.png_kw.md)
  - Nasdaq-100 cumulative return chart
  - 367×153 pixels, RGBA

- [**MYM_chart.png**](static/MYM_chart.png_docs.md) | [keywords](static/MYM_chart.png_kw.md)
  - Dow Jones cumulative return chart
  - 358×153 pixels, RGBA

- [**M2K_chart.png**](static/M2K_chart.png_docs.md) | [keywords](static/M2K_chart.png_kw.md)
  - Russell 2000 cumulative return chart
  - 367×153 pixels, RGBA

### Static Assets (PNG)

- [**distribution.png**](static/distribution.png_docs.md) | [keywords](static/distribution.png_kw.md)
  - Normal distribution curve graphic
  - 2598×666 pixels, used in PDF reports

- [**schema.png**](static/schema.png_docs.md) | [keywords](static/schema.png_kw.md)
  - PDF layout schematic
  - 320×272 pixels, shows report structure

### PDF Reports

- [**app.pdf**](static/app.pdf_docs.md) | [keywords](static/app.pdf_kw.md)
  - Output from modular app.py version
  - 1 page, landscape format

- [**project_app.pdf**](static/project_app.pdf_docs.md) | [keywords](static/project_app.pdf_kw.md)
  - Output from monolithic project.py
  - CS50P submission artifact

---

## Documentation Categories

### By File Type

| Type | Count | Examples |
|------|-------|----------|
| Python Source | 11 | project.py, app.py, za_databento.py, zb_pandas.py, zc_matplotlib.py, zd_fpdf.py, test_*.py |
| Configuration | 2 | requirements.txt, .gitignore |
| Documentation | 1 | README.md |
| CSV Data | 4 | MES.csv, MNQ.csv, MYM.csv, M2K.csv |
| PNG Images | 6 | *_chart.png, distribution.png, schema.png |
| PDF Reports | 2 | app.pdf, project_app.pdf |
| **Total** | **26** | |

### By Purpose

| Purpose | Files |
|---------|-------|
| **Core Application** | project.py, app.py, za_databento.py, zb_pandas.py, zc_matplotlib.py, zd_fpdf.py |
| **Testing** | test_project.py, test_za_databento.py, test_zb_pandas.py, test_zc_matplotlib.py, test_zd_fpdf.py |
| **Configuration** | requirements.txt, .gitignore, README.md |
| **Data** | MES.csv, MNQ.csv, MYM.csv, M2K.csv |
| **Visualizations** | *_chart.png (×4), distribution.png, schema.png |
| **Output** | app.pdf, project_app.pdf |

---

## Architecture Overview

```
TradingBuddy Data Flow
======================

User Configuration
    ↓
[za_databento.py] → Download OHLCV data from Databento API
    ↓
CSV Files (static/*.csv)
    ↓
[zb_pandas.py] → Calculate statistics (volatility, returns, ranges)
    ↓
Statistics Dictionary (OrderedDict)
    ↓
[zc_matplotlib.py] → Generate percentage return charts
    ↓
PNG Files (static/*_chart.png)
    ↓
[zd_fpdf.py] → Assemble PDF report
    ↓
PDF Output (static/app.pdf or project_app.pdf)
```

---

## Key Concepts

### Market Data
- **Futures Contracts**: /MES, /MNQ, /MYM, /M2K
- **Data Period**: 3 months (Oct-Jan 2023)
- **Granularity**: End-of-day (EOD) OHLCV
- **Source**: Databento GLBX.MDP3 dataset

### Statistics Calculated
1. Current price relative to 3-month high/low
2. Daily move standard deviations (1σ, 2σ, 3σ)
3. 3-month percent return
4. Historical volatility (annualized)
5. Expected price ranges (1-5 day forecasts)

### Technology Stack
- **Data**: databento, pandas, numpy
- **Visualization**: matplotlib
- **PDF**: fpdf2
- **Testing**: pytest
- **Platform**: Python 3.8+

---

## Usage

### Reading Documentation

1. **Start with README.md** - Project overview
2. **Explore Python modules** - Understand data flow
3. **Review test files** - See validation strategies
4. **Check static files** - Examine data and outputs
5. **Use keyword indexes** - Quick reference lookup

### Search by Keyword

Use the [global keywords.md](keywords.md) file to find topics across all documentation. Each keyword links to relevant sections.

### Navigation Pattern

Each documentation file includes:
- Table of contents (for long documents)
- Related files section with links
- Keywords section for quick lookup
- Breadcrumb navigation back to this index

---

## External Resources

- **CS50P Course**: https://github.com/mikeygough/cs50p
- **Video Demo**: https://youtu.be/Ogssa1nArto
- **Databento Docs**: https://docs.databento.com/
- **fpdf2 Docs**: https://pyfpdf.github.io/fpdf2/

---

## Maintenance

### Updating Documentation

When repository files change:

1. Update relevant *_docs.md file
2. Regenerate *_kw.md if new terms added
3. Update manifest.json with new checksums
4. Regenerate comprehensive_book.md
5. Run verification_report.md validation

### Adding New Files

1. Create {filename}_docs.md
2. Create {filename}_kw.md
3. Update this index.md
4. Update folder index (static/index.md if applicable)
5. Update keywords.md with new terms
6. Update manifest.json

---

## Statistics

- **Repository Files**: 26
- **Documentation Files**: 52
- **Total Documentation Words**: ~200,000+
- **Total Keywords**: 1,500+
- **Lines of Source Code**: ~2,500
- **Test Coverage**: 7 active tests

---

## License & Credits

- **Project Author**: mikey (mikey@hey.com)
- **Course**: CS50P (CS50's Introduction to Programming with Python)
- **Submission Date**: 2023-02-27
- **Documentation Generator**: World's Best Repo Book Generator v1.0.0
- **Documentation Generated**: 2025-11-19

---

**[⬆ Back to Top](#tradingbuddy-documentation-index)**

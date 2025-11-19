# Keyword Index: requirements.txt

## A

### aiohttp
**Description**: Asynchronous HTTP client/server framework for asyncio
**Context**: Dependency for databento package for async API operations
**Links**: [requirements.txt_docs.md#httpnetworking-stack](requirements.txt_docs.md#httpnetworking-stack)

### attrs
**Description**: Classes without boilerplate library
**Context**: Dependency for pytest testing framework
**Links**: [requirements.txt_docs.md#testing-stack](requirements.txt_docs.md#testing-stack)

## C

### certifi
**Description**: Mozilla's CA bundle for SSL/TLS verification
**Context**: Ensures secure HTTPS connections to Databento API
**Links**: [requirements.txt_docs.md#httpnetworking-stack](requirements.txt_docs.md#httpnetworking-stack)

### cffi
**Description**: C Foreign Function Interface for Python
**Context**: Dependency for cryptography package (C bindings)
**Links**: [requirements.txt_docs.md#security--cryptography](requirements.txt_docs.md#security--cryptography)

### cryptography
**Description**: Cryptographic recipes and primitives library
**Context**: SSL/TLS support for secure API connections
**Links**: [requirements.txt_docs.md#security--cryptography](requirements.txt_docs.md#security--cryptography)

### cycler
**Description**: Cyclic iterator for matplotlib color/style cycles
**Context**: Matplotlib dependency for plot styling
**Links**: [requirements.txt_docs.md#visualization-stack](requirements.txt_docs.md#visualization-stack)

## D

### databento
**Description**: Official Python client for Databento financial data API
**Context**: Core dependency - downloads OHLCV futures market data
**Links**: [requirements.txt_docs.md#financial-data--analysis-stack](requirements.txt_docs.md#financial-data--analysis-stack)

### dbz-python
**Description**: Databento's binary data format library
**Context**: Decodes DBZ compressed market data format
**Links**: [requirements.txt_docs.md#financial-data--analysis-stack](requirements.txt_docs.md#financial-data--analysis-stack)

### defusedxml
**Description**: Secure XML parsing library
**Context**: Dependency for various packages requiring XML support
**Links**: [requirements.txt_docs.md#data-formats](requirements.txt_docs.md#data-formats)

## E

### exceptiongroup
**Description**: Exception group handling (Python 3.11 backport)
**Context**: Pytest dependency for exception handling
**Links**: [requirements.txt_docs.md#testing-stack](requirements.txt_docs.md#testing-stack)

## F

### fonttools
**Description**: Font manipulation and rendering library
**Context**: Matplotlib dependency for custom font support
**Links**: [requirements.txt_docs.md#visualization-stack](requirements.txt_docs.md#visualization-stack)

### fpdf2
**Description**: PDF generation library (fpdf fork)
**Context**: Core dependency - creates custom PDF reports with shapes, text, images
**Links**: [requirements.txt_docs.md#pdf-generation-stack](requirements.txt_docs.md#pdf-generation-stack)

### frozenlist
**Description**: Immutable list implementation
**Context**: Aiohttp dependency for HTTP operations
**Links**: [requirements.txt_docs.md#httpnetworking-stack](requirements.txt_docs.md#httpnetworking-stack)

## I

### idna
**Description**: Internationalized Domain Names in Applications
**Context**: Unicode domain name support for HTTP requests
**Links**: [requirements.txt_docs.md#httpnetworking-stack](requirements.txt_docs.md#httpnetworking-stack)

### iniconfig
**Description**: INI configuration file parser
**Context**: Pytest configuration file support
**Links**: [requirements.txt_docs.md#testing-stack](requirements.txt_docs.md#testing-stack)

## J

### jellyfish
**Description**: String comparison and fuzzy matching library
**Context**: CS50 lib50 dependency for fuzzy string matching
**Links**: [requirements.txt_docs.md#cs50-specific-dependencies](requirements.txt_docs.md#cs50-specific-dependencies)

## K

### kiwisolver
**Description**: Constraint solving library
**Context**: Matplotlib layout engine dependency
**Links**: [requirements.txt_docs.md#visualization-stack](requirements.txt_docs.md#visualization-stack)

## L

### lib50
**Description**: CS50 library for Python
**Context**: Required for CS50 submission system, provides utilities
**Links**: [requirements.txt_docs.md#cs50-specific-dependencies](requirements.txt_docs.md#cs50-specific-dependencies)

## M

### matplotlib
**Description**: Comprehensive plotting and visualization library
**Context**: Core dependency - generates cumulative return time series charts
**Links**: [requirements.txt_docs.md#visualization-stack](requirements.txt_docs.md#visualization-stack)

### multidict
**Description**: Multi-value dictionary data structure
**Context**: Aiohttp dependency for HTTP headers
**Links**: [requirements.txt_docs.md#httpnetworking-stack](requirements.txt_docs.md#httpnetworking-stack)

## N

### numpy
**Description**: Numerical computing library with array support
**Context**: Core dependency - mathematical operations, statistical functions
**Links**: [requirements.txt_docs.md#financial-data--analysis-stack](requirements.txt_docs.md#financial-data--analysis-stack)

## P

### packaging
**Description**: Package version parsing and comparison utilities
**Context**: Dependency for pip and setuptools
**Links**: [requirements.txt_docs.md#utility-libraries](requirements.txt_docs.md#utility-libraries)

### pandas
**Description**: Data manipulation and analysis library with DataFrame support
**Context**: Core dependency - DataFrame operations, statistical calculations, CSV I/O
**Links**: [requirements.txt_docs.md#financial-data--analysis-stack](requirements.txt_docs.md#financial-data--analysis-stack)

### pexpect
**Description**: Spawn and control programs, expect-style automation
**Context**: submit50 dependency for command-line interactions
**Links**: [requirements.txt_docs.md#cs50-specific-dependencies](requirements.txt_docs.md#cs50-specific-dependencies)

### Pillow
**Description**: Python Imaging Library (PIL fork) for image processing
**Context**: Image format conversion, dependency for matplotlib and fpdf2
**Links**: [requirements.txt_docs.md#visualization-stack](requirements.txt_docs.md#visualization-stack)

### pluggy
**Description**: Plugin system framework
**Context**: Pytest plugin architecture dependency
**Links**: [requirements.txt_docs.md#testing-stack](requirements.txt_docs.md#testing-stack)

### ptyprocess
**Description**: PTY (pseudo-terminal) handling library
**Context**: Pexpect dependency for terminal control
**Links**: [requirements.txt_docs.md#cs50-specific-dependencies](requirements.txt_docs.md#cs50-specific-dependencies)

### pycparser
**Description**: C parser implemented in Python
**Context**: cffi dependency for parsing C declarations
**Links**: [requirements.txt_docs.md#security--cryptography](requirements.txt_docs.md#security--cryptography)

### pyparsing
**Description**: Parser generator library
**Context**: Dependency for matplotlib and packaging
**Links**: [requirements.txt_docs.md#utility-libraries](requirements.txt_docs.md#utility-libraries)

### pytest
**Description**: Python testing framework
**Context**: Core testing dependency - runs all test_*.py files
**Links**: [requirements.txt_docs.md#testing-stack](requirements.txt_docs.md#testing-stack)

### python-dateutil
**Description**: Extensions to Python's datetime module
**Context**: Pandas dependency for date parsing and timezone handling
**Links**: [requirements.txt_docs.md#date--time-handling](requirements.txt_docs.md#date--time-handling)

### pytz
**Description**: World timezone definitions database
**Context**: Pandas dependency for timezone localization and UTC conversions
**Links**: [requirements.txt_docs.md#date--time-handling](requirements.txt_docs.md#date--time-handling)

### PyYAML
**Description**: YAML parser and emitter
**Context**: Configuration file support, has known security vulnerabilities
**Links**: [requirements.txt_docs.md#data-formats](requirements.txt_docs.md#data-formats), [requirements.txt_docs.md#security-considerations](requirements.txt_docs.md#security-considerations)

## R

### requests
**Description**: HTTP library for making API calls
**Context**: Databento dependency for HTTP requests to API
**Links**: [requirements.txt_docs.md#httpnetworking-stack](requirements.txt_docs.md#httpnetworking-stack)

## S

### six
**Description**: Python 2/3 compatibility library
**Context**: Legacy dependency for older packages
**Links**: [requirements.txt_docs.md#utility-libraries](requirements.txt_docs.md#utility-libraries)

### submit50
**Description**: CS50 submission tool
**Context**: Submit project to CS50 grading system
**Links**: [requirements.txt_docs.md#cs50-specific-dependencies](requirements.txt_docs.md#cs50-specific-dependencies)

## T

### termcolor
**Description**: ANSI color formatting for terminal output
**Context**: lib50/submit50 dependency for colored terminal text
**Links**: [requirements.txt_docs.md#cs50-specific-dependencies](requirements.txt_docs.md#cs50-specific-dependencies)

### tomli
**Description**: TOML parser library
**Context**: Pytest dependency for reading pyproject.toml configuration
**Links**: [requirements.txt_docs.md#testing-stack](requirements.txt_docs.md#testing-stack)

## U

### urllib3
**Description**: Low-level HTTP client library
**Context**: Requests dependency for connection pooling and SSL
**Links**: [requirements.txt_docs.md#httpnetworking-stack](requirements.txt_docs.md#httpnetworking-stack)

## Y

### yarl
**Description**: URL parsing library
**Context**: Aiohttp dependency for URL manipulation
**Links**: [requirements.txt_docs.md#httpnetworking-stack](requirements.txt_docs.md#httpnetworking-stack)

## Z

### zstandard
**Description**: Zstandard compression algorithm library
**Context**: Databento dependency for data compression
**Links**: [requirements.txt_docs.md#compression](requirements.txt_docs.md#compression)

## Version-Specific Terms

### ==
**Description**: Exact version specification operator in requirements.txt
**Context**: Ensures reproducible builds by pinning exact package versions
**Links**: [requirements.txt_docs.md#best-practices-demonstrated](requirements.txt_docs.md#best-practices-demonstrated)

### pip3 freeze
**Description**: Command to generate requirements.txt with installed packages
**Context**: Creates snapshot of current environment with exact versions
**Links**: [requirements.txt_docs.md#generation-method](requirements.txt_docs.md#generation-method)

### pip3 install
**Description**: Command to install packages from requirements.txt
**Context**: `pip3 install -r requirements.txt` installs all dependencies
**Links**: [requirements.txt_docs.md#installation-usage](requirements.txt_docs.md#installation-usage)

## System-Specific

### @ file://
**Description**: Local file path specification in requirements.txt
**Context**: Indicates packages installed from local wheel files (macOS system Python)
**Links**: [requirements.txt_docs.md#macos-system-packages-platform-specific](requirements.txt_docs.md#macos-system-packages-platform-specific)

### altgraph
**Description**: Graph manipulation library (macOS system package)
**Context**: Dependency for macOS application bundling tools
**Links**: [requirements.txt_docs.md#macos-system-packages-platform-specific](requirements.txt_docs.md#macos-system-packages-platform-specific)

### future
**Description**: Python 2/3 compatibility (macOS system package)
**Context**: System-level compatibility layer
**Links**: [requirements.txt_docs.md#macos-system-packages-platform-specific](requirements.txt_docs.md#macos-system-packages-platform-specific)

### macholib
**Description**: Mach-O binary manipulation (macOS system package)
**Context**: System library for macOS executable handling
**Links**: [requirements.txt_docs.md#macos-system-packages-platform-specific](requirements.txt_docs.md#macos-system-packages-platform-specific)

## Security Terms

### CVE
**Description**: Common Vulnerabilities and Exposures identifiers
**Context**: Used to track security vulnerabilities in packages
**Links**: [requirements.txt_docs.md#known-vulnerabilities-as-of-2022-2023](requirements.txt_docs.md#known-vulnerabilities-as-of-2022-2023)

### SSL/TLS
**Description**: Secure Sockets Layer / Transport Layer Security protocols
**Context**: Cryptography and certifi packages provide secure HTTPS connections
**Links**: [requirements.txt_docs.md#security--cryptography](requirements.txt_docs.md#security--cryptography)

### pip-audit
**Description**: Tool for scanning Python dependencies for vulnerabilities
**Context**: Recommended for security auditing of installed packages
**Links**: [requirements.txt_docs.md#recommendations](requirements.txt_docs.md#recommendations)

## Concepts

### Dependency Graph
**Description**: Tree structure showing package dependencies and sub-dependencies
**Context**: Visual representation of how packages relate to each other
**Links**: [requirements.txt_docs.md#dependency-graph-simplified](requirements.txt_docs.md#dependency-graph-simplified)

### Reproducible Builds
**Description**: Ability to recreate exact environment using version-pinned dependencies
**Context**: Primary purpose of requirements.txt with exact versions
**Links**: [requirements.txt_docs.md#purpose-and-context](requirements.txt_docs.md#purpose-and-context)

### Virtual Environment
**Description**: Isolated Python environment for dependency management
**Context**: Required context for pip freeze and package installation
**Links**: [requirements.txt_docs.md#initial-setup](requirements.txt_docs.md#initial-setup)

### PyPI
**Description**: Python Package Index - repository for Python packages
**Context**: Source for downloading packages during installation
**Links**: [requirements.txt_docs.md#installation-usage](requirements.txt_docs.md#installation-usage)

---

**Total Keywords**: 55
**Core Dependencies**: 8 (databento, pandas, numpy, matplotlib, fpdf2, pytest, requests, cryptography)
**Sub-Dependencies**: 41
**System Packages**: 3 (macOS-specific)
**CS50 Tools**: 3 (lib50, submit50, pexpect)

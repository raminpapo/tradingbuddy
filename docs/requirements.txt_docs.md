# Documentation: requirements.txt

## File Metadata
- **File Path**: `/requirements.txt`
- **File Type**: Python dependency specification
- **File Size**: 1.4 KB
- **Lines**: 49 lines
- **Purpose**: Specifies exact versions of all Python packages required to run TradingBuddy
- **Package Manager**: pip (Python Package Installer)
- **Generated Via**: `pip3 freeze > requirements.txt`

## Original Source

```text
aiohttp==3.8.3
aiosignal==1.3.1
altgraph @ file:///System/Volumes/Data/SWE/Apps/DT/BuildRoots/BuildRoot2/ActiveBuildRoot/Library/Caches/com.apple.xbs/Sources/python3/python3-124/altgraph-0.17.2-py2.py3-none-any.whl
async-timeout==4.0.2
attrs==22.2.0
certifi==2022.12.7
cffi==1.15.1
charset-normalizer==2.1.1
contourpy==1.0.7
cryptography==38.0.1
cycler==0.11.0
databento==0.6.0
dbz-python==0.2.1
defusedxml==0.7.1
exceptiongroup==1.1.0
fonttools==4.38.0
fpdf2==2.6.1
frozenlist==1.3.3
future @ file:///System/Volumes/Data/SWE/Apps/DT/BuildRoots/BuildRoot2/ActiveBuildRoot/Library/Caches/com.apple.xbs/Sources/python3/python3-124/future-0.18.2-py3-none-any.whl
idna==3.4
iniconfig==2.0.0
jellyfish==0.9.0
kiwisolver==1.4.4
lib50==3.0.4
macholib @ file:///System/Volumes/Data/SWE/Apps/DT/BuildRoots/BuildRoot2/ActiveBuildRoot/Library/Caches/com.apple.xbs/Sources/python3/python3-124/macholib-1.15.2-py2.py3-none-any.whl
matplotlib==3.6.3
multidict==6.0.4
numpy==1.24.1
packaging==23.0
pandas==1.5.2
pexpect==4.8.0
Pillow==9.4.0
pluggy==1.0.0
ptyprocess==0.7.0
pycparser==2.21
pyparsing==3.0.9
pytest==7.2.1
python-dateutil==2.8.2
pytz==2022.7
PyYAML==5.4.1
requests==2.28.1
six==1.16.0
submit50==3.1.1
termcolor==1.1.0
tomli==2.0.1
urllib3==1.26.13
yarl==1.8.2
zstandard==0.19.0
```

## High-Level Overview

### Purpose and Context

The `requirements.txt` file is a standard Python convention for declaring project dependencies. It was generated via `pip3 freeze`, which captures the exact versions of all installed packages in the virtual environment at the time of project submission. This file ensures **reproducible builds** - anyone installing from this requirements file will get identical package versions, avoiding version incompatibility issues.

### Generation Method

Created using the command:
```bash
pip3 freeze > requirements.txt
```

This command:
1. Queries the active virtual environment
2. Lists all installed packages with exact version numbers
3. Outputs in the format: `package==version`
4. Redirects output to requirements.txt file

### Installation Usage

To install all dependencies:
```bash
pip3 install -r requirements.txt
```

This command:
1. Reads the requirements.txt file
2. Downloads each specified package version from PyPI (Python Package Index)
3. Installs into the active virtual environment
4. Resolves any additional sub-dependencies

## Detailed Package Breakdown

### Core Application Dependencies (Required for TradingBuddy)

#### Financial Data & Analysis Stack

**databento==0.6.0**
- **Purpose**: Official Python client for Databento financial data API
- **Usage**: Downloads OHLCV futures market data
- **Key Functions**: `db.Historical()`, `client.timeseries.stream()`, `client.metadata.get_cost()`
- **License**: Proprietary (requires API key)
- **Documentation**: https://docs.databento.com/

**dbz-python==0.2.1**
- **Purpose**: Databento's binary data format library
- **Usage**: Internal dependency for databento package
- **Function**: Decodes DBZ compressed market data format

**pandas==1.5.2**
- **Purpose**: Data manipulation and analysis library
- **Usage**: DataFrame operations, statistical calculations, CSV I/O
- **Key Features**: Time series handling, groupby operations, rolling windows
- **Size**: Large package (~35 MB installed)

**numpy==1.24.1**
- **Purpose**: Numerical computing library (foundation for pandas)
- **Usage**: Mathematical operations, array manipulation, statistical functions
- **Key Functions**: `np.sqrt()`, `np.std()`, array broadcasting
- **Performance**: Compiled C extensions for speed

#### Visualization Stack

**matplotlib==3.6.3**
- **Purpose**: Comprehensive plotting library
- **Usage**: Generate cumulative return time series charts
- **Key Modules**: `pyplot`, `dates`, `ticker`
- **Output**: PNG images embedded in PDF reports

**Pillow==9.4.0**
- **Purpose**: Python Imaging Library (PIL fork)
- **Usage**: Image processing, format conversion
- **Connection**: Dependency for matplotlib and fpdf2
- **Formats**: Supports PNG, JPEG, BMP, GIF, TIFF

**contourpy==1.0.7**
- **Purpose**: Contour calculation library
- **Usage**: Dependency for matplotlib 3.6+

**cycler==0.11.0**
- **Purpose**: Cyclic iterator for matplotlib styles
- **Usage**: Color cycles, line style cycles in plots

**fonttools==4.38.0**
- **Purpose**: Font manipulation library
- **Usage**: Dependency for matplotlib font rendering

**kiwisolver==1.4.4**
- **Purpose**: Constraint solver
- **Usage**: Matplotlib layout engine dependency

#### PDF Generation Stack

**fpdf2==2.6.1**
- **Purpose**: PDF generation library (fpdf fork)
- **Usage**: Create custom PDF reports with shapes, text, and images
- **Key Classes**: `FPDF` (extended by custom `PDF` class)
- **License**: LGPL

#### HTTP/Networking Stack

**requests==2.28.1**
- **Purpose**: HTTP library for making API calls
- **Usage**: Dependency for databento package
- **Features**: Session management, SSL verification, timeout handling

**urllib3==1.26.13**
- **Purpose**: Low-level HTTP library
- **Usage**: Dependency for requests
- **Security**: Connection pooling, SSL/TLS support

**aiohttp==3.8.3**
- **Purpose**: Asynchronous HTTP client/server
- **Usage**: Potential databento async operations

**aiosignal==1.3.1**
- **Purpose**: Callback management for asyncio
- **Usage**: Dependency for aiohttp

**async-timeout==4.0.2**
- **Purpose**: Timeout context manager for asyncio
- **Usage**: Dependency for aiohttp

**frozenlist==1.3.3**
- **Purpose**: Immutable list implementation
- **Usage**: Dependency for aiohttp

**multidict==6.0.4**
- **Purpose**: Multi-value dictionary
- **Usage**: Dependency for aiohttp (HTTP headers)

**yarl==1.8.2**
- **Purpose**: URL parsing library
- **Usage**: Dependency for aiohttp

**idna==3.4**
- **Purpose**: Internationalized Domain Names in Applications
- **Usage**: Unicode domain name support

**charset-normalizer==2.1.1**
- **Purpose**: Character encoding detection
- **Usage**: Dependency for requests

**certifi==2022.12.7**
- **Purpose**: Mozilla's CA bundle for SSL verification
- **Usage**: Ensures secure HTTPS connections

#### Security & Cryptography

**cryptography==38.0.1**
- **Purpose**: Cryptographic recipes and primitives
- **Usage**: SSL/TLS support for API connections
- **Features**: Symmetric/asymmetric encryption, hashing

**cffi==1.15.1**
- **Purpose**: C Foreign Function Interface
- **Usage**: Dependency for cryptography (C bindings)

**pycparser==2.21**
- **Purpose**: C parser in Python
- **Usage**: Dependency for cffi

#### Testing Stack

**pytest==7.2.1**
- **Purpose**: Python testing framework
- **Usage**: Run all test_*.py files
- **Features**: Fixtures, parametrize, assertions, test discovery
- **Command**: `python3 -m pytest`

**pluggy==1.0.0**
- **Purpose**: Plugin system for pytest
- **Usage**: Pytest plugin architecture

**iniconfig==2.0.0**
- **Purpose**: INI file parser
- **Usage**: Pytest configuration files

**exceptiongroup==1.1.0**
- **Purpose**: Exception group handling (Python 3.11 backport)
- **Usage**: Pytest exception handling

**tomli==2.0.1**
- **Purpose**: TOML parser
- **Usage**: Read pyproject.toml configuration files

**attrs==22.2.0**
- **Purpose**: Classes without boilerplate
- **Usage**: Pytest dependency

#### Date & Time Handling

**python-dateutil==2.8.2**
- **Purpose**: Extensions to Python's datetime module
- **Usage**: Pandas date parsing, timezone handling

**pytz==2022.7**
- **Purpose**: World timezone definitions
- **Usage**: Pandas timezone localization, UTC conversions

#### Data Formats

**PyYAML==5.4.1**
- **Purpose**: YAML parser and emitter
- **Usage**: Configuration file support

**defusedxml==0.7.1**
- **Purpose**: Secure XML parsing
- **Usage**: Dependency for various packages

#### Utility Libraries

**packaging==23.0**
- **Purpose**: Package version parsing and comparison
- **Usage**: Dependency for pip, setuptools

**pyparsing==3.0.9**
- **Purpose**: Parser generator
- **Usage**: Dependency for matplotlib, packaging

**six==1.16.0**
- **Purpose**: Python 2/3 compatibility library
- **Usage**: Legacy dependency for older packages

#### Compression

**zstandard==0.19.0**
- **Purpose**: Zstandard compression algorithm
- **Usage**: Databento data compression

### CS50-Specific Dependencies

**lib50==3.0.4**
- **Purpose**: CS50 library for Python
- **Usage**: Likely required for CS50 submission system
- **Features**: SQL database wrapper, terminal I/O utilities

**submit50==3.1.1**
- **Purpose**: CS50 submission tool
- **Usage**: Submit project to CS50 grading system
- **Command**: `submit50 cs50/problems/2022/python/project`

**pexpect==4.8.0**
- **Purpose**: Spawn and control programs, expect-style
- **Usage**: Dependency for submit50 (automate command-line interactions)

**ptyprocess==0.7.0**
- **Purpose**: PTY (pseudo-terminal) handling
- **Usage**: Dependency for pexpect

**termcolor==1.1.0**
- **Purpose**: ANSI color formatting for terminal output
- **Usage**: Dependency for lib50/submit50

**jellyfish==0.9.0**
- **Purpose**: String comparison library
- **Usage**: Dependency for lib50 (fuzzy matching)

### macOS System Packages (Platform-Specific)

These packages are from the macOS system Python installation (note `@ file://` paths):

**altgraph @ file://...**
- **Purpose**: Graph manipulation library
- **Usage**: Dependency for macOS application bundling tools

**future @ file://...**
- **Purpose**: Python 2/3 compatibility
- **Usage**: System-level compatibility layer

**macholib @ file://...**
- **Purpose**: Mach-O binary manipulation (macOS executables)
- **Usage**: System-level library for macOS

**Note**: These `@ file://` entries indicate packages installed from local wheel files rather than PyPI. They're specific to the development machine's macOS system Python.

## Dependency Graph (Simplified)

```
TradingBuddy Application
│
├─ Data Acquisition Layer
│  ├─ databento (API client)
│  │  ├─ dbz-python (data format)
│  │  ├─ aiohttp (async HTTP)
│  │  │  ├─ aiosignal, async-timeout, frozenlist, multidict, yarl
│  │  │  └─ charset-normalizer, idna
│  │  ├─ requests (HTTP)
│  │  │  ├─ urllib3
│  │  │  ├─ certifi (SSL certs)
│  │  │  └─ charset-normalizer, idna
│  │  ├─ cryptography (SSL/TLS)
│  │  │  ├─ cffi
│  │  │  └─ pycparser
│  │  └─ zstandard (compression)
│  │
│  └─ pandas (DataFrame)
│     ├─ numpy (numerical)
│     ├─ python-dateutil (dates)
│     └─ pytz (timezones)
│
├─ Computation Layer
│  ├─ numpy (math operations)
│  └─ pandas (statistics)
│
├─ Visualization Layer
│  └─ matplotlib (plotting)
│     ├─ numpy
│     ├─ Pillow (images)
│     ├─ contourpy, cycler
│     ├─ fonttools (fonts)
│     ├─ kiwisolver (layout)
│     ├─ packaging
│     ├─ pyparsing
│     └─ python-dateutil
│
├─ PDF Generation Layer
│  └─ fpdf2
│     └─ Pillow (image embedding)
│
└─ Development Tools
   ├─ pytest (testing)
   │  ├─ pluggy, iniconfig
   │  ├─ exceptiongroup, attrs
   │  └─ tomli (config)
   │
   └─ CS50 Tools
      ├─ lib50
      └─ submit50
         ├─ pexpect
         │  └─ ptyprocess
         ├─ termcolor
         ├─ jellyfish
         └─ PyYAML, defusedxml, requests
```

## Installation & Usage

### Initial Setup

```bash
# Create virtual environment
python3 -m venv env

# Activate virtual environment
source env/bin/activate  # On Unix/macOS
# OR
env\Scripts\activate     # On Windows

# Install all dependencies
pip3 install -r requirements.txt
```

### Verification

```bash
# Verify installations
pip3 list

# Check specific package version
pip3 show databento

# Test imports
python3 -c "import databento, pandas, matplotlib, fpdf; print('All core packages imported successfully')"
```

### Updating Dependencies

```bash
# Update specific package
pip3 install --upgrade databento

# Regenerate requirements.txt
pip3 freeze > requirements.txt
```

## Package Sizes (Approximate)

| Package Category | Packages | Total Size |
|-----------------|----------|------------|
| Data & Analysis | pandas, numpy, databento | ~45 MB |
| Visualization | matplotlib, Pillow, dependencies | ~30 MB |
| Networking | requests, aiohttp, dependencies | ~5 MB |
| Security | cryptography, dependencies | ~8 MB |
| PDF Generation | fpdf2, Pillow | ~5 MB |
| Testing | pytest, dependencies | ~3 MB |
| CS50 Tools | lib50, submit50 | ~2 MB |
| Other | Remaining packages | ~10 MB |
| **TOTAL** | **49 packages** | **~108 MB** |

## Security Considerations

### Known Vulnerabilities (as of 2022-2023)

**Important**: Some package versions may have known security vulnerabilities:

- **cryptography==38.0.1**: Check CVE database for any advisories
- **urllib3==1.26.13**: Older version, consider updating to 1.26.15+ (CVE-2023-43804)
- **requests==2.28.1**: Generally secure, but newer versions available
- **PyYAML==5.4.1**: Has known deserialization vulnerabilities (CVE-2020-14343), avoid loading untrusted YAML

### Recommendations

1. **Update Regularly**: Run `pip3 list --outdated` to check for updates
2. **Security Scanning**: Use `pip-audit` or `safety` tools:
   ```bash
   pip3 install pip-audit
   pip-audit
   ```
3. **Minimal Permissions**: Run application with minimal required permissions
4. **Virtual Environment**: Always use virtual environments to isolate dependencies

## Platform Compatibility

### macOS Specific

The requirements.txt includes macOS-specific system packages (altgraph, future, macholib) that won't install on Linux/Windows. These are system-level packages and not required for the application to run.

### Cross-Platform Installation

To make requirements.txt cross-platform compatible, remove the `@ file://` entries:

```bash
# Create clean requirements.txt
pip3 freeze | grep -v "@ file://" > requirements.txt
```

### Python Version

The packages were installed with Python 3.x (likely 3.10 or 3.11 based on package versions). Ensure compatibility:

```bash
python3 --version  # Should be 3.8+
```

## Troubleshooting

### Common Issues

**1. Compilation Errors (numpy, cryptography)**

Some packages require C compilers:

```bash
# macOS
xcode-select --install

# Ubuntu/Debian
sudo apt-get install python3-dev build-essential

# Windows
# Install Visual Studio Build Tools
```

**2. Permission Errors**

```bash
# Use virtual environment (recommended)
python3 -m venv env
source env/bin/activate

# OR use --user flag (not recommended)
pip3 install --user -r requirements.txt
```

**3. Network/Proxy Issues**

```bash
# Use trusted PyPI host
pip3 install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt

# Use proxy
pip3 install --proxy http://proxy.server:port -r requirements.txt
```

**4. Version Conflicts**

```bash
# Force reinstall
pip3 install --force-reinstall -r requirements.txt

# Ignore installed packages
pip3 install --ignore-installed -r requirements.txt
```

## Performance Notes

### Installation Time

- **First install**: 5-10 minutes (depending on internet speed)
- **Cached install**: 1-2 minutes (if packages are in pip cache)
- **Largest packages**: numpy, pandas, matplotlib (require compilation on some platforms)

### Runtime Performance

The installed packages are production-ready:

- **numpy**: Optimized BLAS/LAPACK operations
- **pandas**: Fast C-based operations
- **matplotlib**: Hardware-accelerated rendering (where available)

## Related Files

- **Virtual Environment**: [venv configuration](../.gitignore) - env/ directory gitignored
- **Package Usage**: [project.py_docs.md](project.py_docs.md) - Import statements
- **API Authentication**: [config.py](../config.py) - Databento API key (gitignored)
- **Installation Guide**: [README.md_docs.md](README.md_docs.md#development-environment-setup)

## Best Practices Demonstrated

1. **Exact Versions**: Using `==` ensures reproducibility
2. **Virtual Environments**: Requirements generated from isolated environment
3. **Complete Capture**: All dependencies including sub-dependencies
4. **Documentation**: Clear installation instructions in README.md

## Keywords

`#requirements` `#dependencies` `#pip` `#python-packages` `#databento` `#pandas` `#numpy` `#matplotlib` `#fpdf2` `#pytest` `#aiohttp` `#requests` `#cryptography` `#virtual-environment` `#package-management` `#reproducible-builds` `#pypi` `#cs50` `#lib50` `#submit50` `#pillow` `#pytz` `#python-dateutil` `#zstandard` `#SSL` `#HTTPS` `#security` `#cross-platform`

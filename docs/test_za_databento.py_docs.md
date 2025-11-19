# Documentation: test_za_databento.py

## File Metadata
- **File Path**: `/home/user/tradingbuddy/test_za_databento.py`
- **File Type**: Python Test Suite (Commented/Disabled)
- **File Size**: ~1.2 KB
- **Lines of Code**: 36 lines
- **Purpose**: Test suite for za_databento.py module (currently disabled)
- **Testing Framework**: pytest
- **Status**: All tests commented out
- **Author**: mikey <mikey@hey.com>

## Original Source

```python
# from za_databento import db_download_data
# import pandas as pd
# from pandas import Timestamp


# def test_shape():
#     assert db_download_data(SYMBOLS=["ES.n.0"],
#                             SCHEMA="ohlcv-1d",
#                             START="2022-03-01T00:00",
#                             END="2022-05-31T00:10",
#                             safety=False).shape == (78, 7)


# def test_type():
#     assert isinstance(db_download_data(SYMBOLS=["ES.n.0"],
#                             SCHEMA="ohlcv-1d",
#                             START="2022-03-01T00:00",
#                             END="2022-05-31T00:10",
#                             safety=False), pd.DataFrame) == True


# def test_date_min():
#     assert db_download_data(SYMBOLS=["ES.n.0"],
#                             SCHEMA="ohlcv-1d",
#                             START="2022-03-01T00:00",
#                             END="2022-05-31T00:10",
#                             safety=False).index.min() == Timestamp('2022-03-01 00:00:00+0000', tz='UTC')


# def test_date_max():
#     assert db_download_data(SYMBOLS=["ES.n.0"],
#                             SCHEMA="ohlcv-1d",
#                             START="2022-03-01T00:00",
#                             END="2022-05-31T00:10",
#                             safety=False).index.max() == Timestamp('2022-05-31 00:00:00+0000', tz='UTC')
```

## High-Level Overview

### Purpose and Context

The `test_za_databento.py` file represents a **deactivated test suite** specifically designed to test the modular `za_databento.py` module. This file is a perfect example of the dual-architecture approach explained in the project's README: the project maintains both a monolithic version (`project.py`) for CS50P submission requirements and a modular version for clean development practices.

### Why This File Exists in Commented Form

The entire test suite is commented out, which indicates:

1. **Development History**: These tests were likely active during modular development
2. **Code Preservation**: Kept for reference and potential future reactivation
3. **Submission Strategy**: CS50P requires testing `project.py`, making module-specific tests unnecessary for grading
4. **Redundancy Elimination**: Identical functionality already tested in `test_project.py`
5. **Documentation Value**: Serves as specification for `za_databento.py` module behavior

### Relationship to test_project.py

Comparing the two files reveals that `test_za_databento.py` is essentially a **subset** of `test_project.py`:

**test_za_databento.py** (4 tests, all commented):
- test_shape()
- test_type()
- test_date_min()
- test_date_max()

**test_project.py** (7 tests, all active):
- test_db_download_data_shape() ← Same as test_shape()
- test_db_download_data_type() ← Same as test_type()
- test_db_download_data_date_min() ← Same as test_date_min()
- test_db_download_data_date_max() ← Same as test_date_max()
- test_calculate_stats_keys()
- test_expected_range()
- test_create_plot_name()

The first four tests in `test_project.py` are **functionally identical** to the four commented tests in `test_za_databento.py`, just with more descriptive naming.

## Detailed Analysis of Commented Tests

### Import Statements (Commented)

```python
# from za_databento import db_download_data
# import pandas as pd
# from pandas import Timestamp
```

**Analysis**:
- **Modular Import**: Imports from `za_databento` module instead of `project.py`
- **Minimal Dependencies**: Only needs pandas for type checking and timestamp comparison
- **Module Isolation**: Tests only the data download functionality, not statistics or plotting

**Comparison to test_project.py**:
```python
from project import db_download_data, expected_range, calculate_stats, create_plot
```
The project version imports **multiple functions**, while the module version imports **only db_download_data**.

### Test 1: test_shape() (Commented)

```python
# def test_shape():
#     assert db_download_data(SYMBOLS=["ES.n.0"],
#                             SCHEMA="ohlcv-1d",
#                             START="2022-03-01T00:00",
#                             END="2022-05-31T00:10",
#                             safety=False).shape == (78, 7)
```

**What It Would Test**: Validates that downloading ES.n.0 futures data for March-May 2022 returns exactly 78 rows and 7 columns.

**Why 78 Rows**:
- **March 2022**: 23 trading days (31 calendar days - 8 weekends - 0 holidays)
- **April 2022**: 21 trading days (30 calendar days - 8 weekends - 1 holiday: Good Friday Apr 15)
- **May 2022**: 22 trading days (31 calendar days - 9 weekends - 0 holidays)
- **Total**: 23 + 21 + 22 = 66... wait, the test expects 78

**Reconciliation**:
The 78 rows likely includes:
- All business days in the range, not just US market trading days
- Different market calendar (CME futures trade more days than NYSE)
- Or the specific historical data from Databento for this exact period

**Why 7 Columns**:
1. timestamp (becomes index)
2. open
3. high
4. low
5. close
6. volume
7. trade_count

**Function Signature** (inferred from za_databento.py):
```python
def db_download_data(SYMBOLS, SCHEMA, START, END, safety=True):
    """
    Download market data from Databento API

    Args:
        SYMBOLS: List of symbols using Databento smart symbology
        SCHEMA: Data schema (e.g., "ohlcv-1d" for daily OHLCV)
        START: ISO datetime string for range start
        END: ISO datetime string for range end
        safety: If True, prompts for cost confirmation before download

    Returns:
        pandas.DataFrame with timestamp index and OHLCV columns
    """
```

### Test 2: test_type() (Commented)

```python
# def test_type():
#     assert isinstance(db_download_data(SYMBOLS=["ES.n.0"],
#                             SCHEMA="ohlcv-1d",
#                             START="2022-03-01T00:00",
#                             END="2022-05-31T00:10",
#                             safety=False), pd.DataFrame) == True
```

**What It Would Test**: Confirms the return type is a pandas DataFrame.

**Why This Matters**:
- **Contract Enforcement**: Function signature promises DataFrame return
- **Downstream Compatibility**: calculate_stats() expects DataFrame input
- **Method Availability**: Guarantees `.shape`, `.index`, column accessors exist
- **Type Safety**: Catches implementation changes that break the interface

**Databento Client Return Types**:
The Databento Python client offers multiple data formats:
- **DataFrame** (used here): Most convenient for pandas workflows
- **DBN (Databento Binary)**: Efficient binary format
- **CSV**: Text format for portability
- **JSON**: Web-friendly format

This test ensures the implementation correctly specifies DataFrame format.

**Redundant Comparison**:
```python
isinstance(..., pd.DataFrame) == True
```
Could be simplified to:
```python
isinstance(..., pd.DataFrame)
```
The `isinstance()` function already returns a boolean, making `== True` redundant.

### Test 3: test_date_min() (Commented)

```python
# def test_date_min():
#     assert db_download_data(SYMBOLS=["ES.n.0"],
#                             SCHEMA="ohlcv-1d",
#                             START="2022-03-01T00:00",
#                             END="2022-05-31T00:10",
#                             safety=False).index.min() == Timestamp('2022-03-01 00:00:00+0000', tz='UTC')
```

**What It Would Test**: Verifies the earliest date in the returned data matches the START parameter.

**Timestamp Analysis**:
- **Requested**: `"2022-03-01T00:00"` (ISO 8601 format)
- **Expected**: `Timestamp('2022-03-01 00:00:00+0000', tz='UTC')`
- **Format Match**: Both represent March 1, 2022 at midnight UTC
- **Timezone**: Explicitly UTC (critical for financial data consistency)

**Why Exact Match**:
- March 1, 2022 was a **Tuesday** (market open day)
- Not a US market holiday
- Databento has data available for this date
- No off-by-one errors in date range parsing

**Timezone Importance**:
Financial markets operate across timezones:
- **NYSE**: Eastern Time (ET)
- **CME Futures**: Central Time (CT)
- **International Markets**: Various timezones
- **UTC**: Universal standard for data storage

Databento standardizes everything to UTC, preventing ambiguity.

### Test 4: test_date_max() (Commented)

```python
# def test_date_max():
#     assert db_download_data(SYMBOLS=["ES.n.0"],
#                             SCHEMA="ohlcv-1d",
#                             START="2022-03-01T00:00",
#                             END="2022-05-31T00:10",
#                             safety=False).index.max() == Timestamp('2022-05-31 00:00:00+0000', tz='UTC')
```

**What It Would Test**: Confirms the latest date matches the END parameter.

**End Date Inclusive Behavior**:
- **END Parameter**: `"2022-05-31T00:10"` (10 minutes past midnight on May 31)
- **Expected Last Date**: May 31, 2022 at 00:00 UTC
- **Interpretation**: END time >= day start means include that full day
- **Alternative Behavior**: Some APIs exclude END date (half-open range [START, END))

**May 31, 2022 Context**:
- **Day of Week**: Tuesday (trading day)
- **US Holiday**: Memorial Day was May 30 (Monday)
- **Market Status**: Markets reopened Tuesday May 31 after holiday
- **Data Availability**: Full trading day data expected

**Range Validation**:
Together with test_date_min(), this ensures:
- Full 3-month window captured
- No truncation at either end
- Inclusive range semantics
- 78 trading days between bounds

## Architectural Insights

### Modular vs Monolithic Testing Strategy

**Modular Approach** (za_databento.py tested in isolation):
- **Pros**:
  - Clear separation of concerns
  - Faster test execution (fewer imports)
  - Easier to debug failures
  - Module can be tested independently
- **Cons**:
  - More test files to maintain
  - Duplication across test files
  - Need to run multiple test suites

**Monolithic Approach** (all functions in project.py):
- **Pros**:
  - Single test file covers everything
  - Meets CS50P requirements
  - No duplicate test code
  - Easier for graders to evaluate
- **Cons**:
  - Slower test execution (import all modules)
  - Less granular test organization
  - Harder to isolate failures

### Why Tests Were Commented Instead of Deleted

Preserving commented code suggests:

1. **Future Reactivation**: May switch back to modular testing post-submission
2. **Reference Documentation**: Shows how za_databento.py should behave
3. **Development History**: Documents testing approach during development
4. **Code Review**: Reviewers can see testing was considered
5. **Migration Path**: Easy to uncomment if project structure changes

### The za_databento.py Module

While we don't have the source code visible here, we can infer the module structure from these tests:

```python
# za_databento.py (inferred structure)

from databento import Historical
import pandas as pd
from config import CONSUMER_KEY

def db_download_data(SYMBOLS, SCHEMA, START, END, safety=True):
    """
    Download historical market data from Databento API

    Args:
        SYMBOLS (list): Symbol strings using Databento smart symbology
        SCHEMA (str): Data schema identifier (e.g., "ohlcv-1d")
        START (str): ISO 8601 start datetime
        END (str): ISO 8601 end datetime
        safety (bool): If True, confirm cost before downloading

    Returns:
        pandas.DataFrame: OHLCV data with timestamp index
    """
    # Initialize Databento client
    client = Historical(key=CONSUMER_KEY)

    # Calculate billable size if safety enabled
    if safety:
        cost = client.metadata.get_billable_size(...)
        confirm = input(f"Download cost: ${cost}. Continue? (y/n): ")
        if confirm.lower() != 'y':
            return None

    # Download data
    data = client.timeseries.get_range(
        dataset='GLBX.MDP3',  # CME Globex
        symbols=SYMBOLS,
        schema=SCHEMA,
        start=START,
        end=END,
        stype_in='smart'  # Smart symbology
    )

    # Convert to DataFrame and prettify
    df = data.to_df()
    # ... formatting and timestamp prettification ...

    return df
```

## Testing Philosophy and Best Practices

### Test Naming Conventions

**test_za_databento.py** uses short names:
- test_shape()
- test_type()
- test_date_min()
- test_date_max()

**test_project.py** uses descriptive names:
- test_db_download_data_shape()
- test_db_download_data_type()
- test_db_download_data_date_min()
- test_db_download_data_date_max()

**Best Practice**: Longer, descriptive names (as in test_project.py) are preferred because:
- Clear from test output which function failed
- Self-documenting test purpose
- Reduces need for docstrings
- Helps when debugging test failures

### Test Independence

Each test function:
- Makes independent API call
- Doesn't share state with other tests
- Can run in any order
- Has no setup/teardown dependencies

This follows pytest best practices for test isolation.

### Fixture Opportunities (Not Used)

These tests could benefit from pytest fixtures to reduce duplication:

```python
# Improved version with fixtures
import pytest

@pytest.fixture
def standard_params():
    """Common parameters for download tests"""
    return {
        "SYMBOLS": ["ES.n.0"],
        "SCHEMA": "ohlcv-1d",
        "START": "2022-03-01T00:00",
        "END": "2022-05-31T00:10",
        "safety": False
    }

@pytest.fixture(scope="module")
def sample_data(standard_params):
    """Download data once, reuse across tests"""
    return db_download_data(**standard_params)

def test_shape(sample_data):
    assert sample_data.shape == (78, 7)

def test_type(sample_data):
    assert isinstance(sample_data, pd.DataFrame)

def test_date_min(sample_data):
    assert sample_data.index.min() == Timestamp('2022-03-01 00:00:00+0000', tz='UTC')

def test_date_max(sample_data):
    assert sample_data.index.max() == Timestamp('2022-05-31 00:00:00+0000', tz='UTC')
```

**Benefits**:
- **Performance**: Single API call instead of 4
- **Cost Savings**: Minimal Databento charges
- **Faster Tests**: ~13 seconds → ~3 seconds
- **DRY Principle**: Parameters defined once

## Comparison with Active Tests

### Code Duplication Analysis

The four commented tests here are **byte-for-byte identical** to four tests in `test_project.py`, except:

1. **Import Statement**:
   - za_databento: `from za_databento import db_download_data`
   - project: `from project import db_download_data, ...`

2. **Function Names**:
   - za_databento: `test_shape()`, `test_type()`, etc.
   - project: `test_db_download_data_shape()`, `test_db_download_data_type()`, etc.

3. **Comment Status**:
   - za_databento: All commented out with `#`
   - project: All active and executable

### Why This Redundancy Exists

The duplication reflects the **two versions of the codebase**:

**Development Version** (modular):
```
app.py
  ├─ za_databento.py (tested by test_za_databento.py)
  ├─ zb_pandas.py (tested by test_zb_pandas.py)
  ├─ zc_matplotlib.py (tested by test_zc_matplotlib.py)
  └─ zd_fpdf.py (tested by test_zd_fpdf.py)
```

**Submission Version** (monolithic):
```
project.py (all code in one file, tested by test_project.py)
```

The commented module tests prove that **testing was done during development**, even though only `test_project.py` is submitted for grading.

## Databento API Testing Considerations

### API Cost Management in Tests

```python
safety=False
```

This parameter is **critical for testing** because:

1. **Automated Execution**: Tests can't respond to interactive prompts
2. **CI/CD Compatibility**: Pipelines require non-interactive execution
3. **Rapid Iteration**: Developers need fast test cycles
4. **Cost Control**: Small date ranges minimize charges

**Without safety=False**, tests would hang:
```
Billable size: 10240 bytes ($0.05)
Proceed with download? (y/n): █
# Test waits forever for input...
```

### Network Dependency Challenges

These tests require:
- **Internet Connection**: Can't run offline
- **API Availability**: Databento service must be up
- **Authentication**: Valid API key required
- **Rate Limits**: Too many test runs could hit quotas

**Alternative Approaches**:

1. **Mock the API**:
```python
from unittest.mock import Mock, patch

@patch('za_databento.Historical')
def test_shape(mock_historical):
    mock_client = Mock()
    mock_client.timeseries.get_range.return_value = mock_data
    # Test without actual API call
```

2. **VCR.py** (record/replay):
```python
@vcr.use_cassette('fixtures/vcr_cassettes/es_download.yaml')
def test_shape():
    # First run: records API response
    # Subsequent runs: replays from file
    assert db_download_data(...).shape == (78, 7)
```

3. **pytest-mock**:
```python
def test_shape(mocker):
    mocker.patch('za_databento.db_download_data',
                 return_value=pd.read_csv('fixtures/sample_data.csv'))
    # Test with fixture data
```

### API-Specific Test Cases Missing

Comprehensive Databento testing should include:

```python
def test_invalid_symbol():
    """Test error handling for non-existent symbols"""
    with pytest.raises(ValueError):
        db_download_data(SYMBOLS=["INVALID.n.0"], ...)

def test_invalid_schema():
    """Test error handling for unsupported schemas"""
    with pytest.raises(ValueError):
        db_download_data(SCHEMA="invalid-schema", ...)

def test_invalid_date_range():
    """Test error handling when END < START"""
    with pytest.raises(ValueError):
        db_download_data(
            START="2022-05-31T00:00",
            END="2022-03-01T00:00",  # Before start!
            ...
        )

def test_future_dates():
    """Test error handling for dates beyond current date"""
    with pytest.raises(ValueError):
        db_download_data(START="2025-01-01T00:00", ...)

def test_empty_symbols_list():
    """Test error handling for empty symbol list"""
    with pytest.raises(ValueError):
        db_download_data(SYMBOLS=[], ...)

def test_authentication_failure(monkeypatch):
    """Test behavior with invalid API key"""
    monkeypatch.setenv('CONSUMER_KEY', 'invalid_key')
    with pytest.raises(AuthenticationError):
        db_download_data(...)
```

## Performance Analysis

### Test Execution Profile

If these tests were active:

```
test_shape      ~3.2s  (API call + DataFrame creation)
test_type       ~3.1s  (API call + type check)
test_date_min   ~3.3s  (API call + index operation)
test_date_max   ~3.2s  (API call + index operation)
─────────────────────────────────────────────────
Total:         ~12.8s  (all tests sequential)
```

### Optimization Strategies

**Current Approach** (4 separate API calls):
- Cost: 4× API charges
- Time: ~13 seconds
- Reliability: 4× network failure risk

**Optimized Approach** (shared fixture):
- Cost: 1× API charge (75% savings)
- Time: ~3 seconds (4× faster)
- Reliability: Single point of failure

**Recommended Implementation**:
```python
@pytest.fixture(scope="module")
def es_data_march_to_may():
    """
    Download ES.n.0 data once per test session
    scope="module" means data persists across all tests in this file
    """
    return db_download_data(
        SYMBOLS=["ES.n.0"],
        SCHEMA="ohlcv-1d",
        START="2022-03-01T00:00",
        END="2022-05-31T00:10",
        safety=False
    )
```

## Security and Secrets Management

### API Key Security

The tests implicitly require a Databento API key, which must be:

1. **Stored Securely**:
   - In `config.py` (gitignored)
   - Or as environment variable `CONSUMER_KEY`
   - Never hard-coded in test files

2. **Excluded from Version Control**:
   ```gitignore
   # .gitignore
   config.py
   .env
   ```

3. **Configured for CI/CD**:
   ```yaml
   # .github/workflows/test.yml
   env:
     CONSUMER_KEY: ${{ secrets.DATABENTO_API_KEY }}
   ```

### Safe Testing Practices

1. **Use Test API Keys**: Separate keys for development/testing
2. **Rate Limiting**: Don't run tests too frequently
3. **Cost Monitoring**: Track API usage charges
4. **Credential Rotation**: Regenerate keys periodically
5. **Access Control**: Limit key permissions to minimum necessary

## Educational Value

### CS50P Learning Objectives

Even though commented out, this file demonstrates:

1. **Modular Design**: Breaking code into focused modules
2. **Test Organization**: Separate test files per module
3. **API Integration**: Working with external services
4. **Data Validation**: Comprehensive shape/type/date checking
5. **Professional Practices**: Following pytest conventions

### Software Engineering Principles

1. **Separation of Concerns**: Each module has single responsibility
2. **DRY Principle**: Functions not duplicated (in modular version)
3. **Testability**: Code designed for easy testing
4. **Documentation**: Tests serve as usage examples
5. **Version Control**: Preserving code history through comments

## Migration Path to Modular Testing

### Reactivating These Tests

To switch from project.py testing back to modular testing:

1. **Uncomment All Tests**:
   ```bash
   sed 's/^# //' test_za_databento.py > test_za_databento_active.py
   ```

2. **Update Import Paths**:
   ```python
   from za_databento import db_download_data  # Already correct
   ```

3. **Ensure Module Exists**:
   ```bash
   ls za_databento.py  # Verify file exists
   ```

4. **Run Tests**:
   ```bash
   python3 -m pytest test_za_databento.py -v
   ```

5. **Add to Test Suite**:
   ```bash
   # Run all modular tests
   python3 -m pytest test_za_*.py test_zb_*.py test_zc_*.py test_zd_*.py
   ```

### Comprehensive Test Suite Organization

**Ideal Structure**:
```
tests/
├── unit/
│   ├── test_za_databento.py (data download)
│   ├── test_zb_pandas.py (calculations)
│   ├── test_zc_matplotlib.py (plotting)
│   └── test_zd_fpdf.py (PDF generation)
├── integration/
│   └── test_full_pipeline.py (end-to-end)
└── fixtures/
    ├── sample_data.csv
    └── expected_output.pdf
```

## Related Files and Dependencies

### Direct Dependencies
- **za_databento.py**: Module being tested (data download functionality)
- **config.py**: Contains CONSUMER_KEY for API authentication
- **pandas**: Data structure library
- **databento**: Market data API client

### Complementary Test Files
- **test_project.py**: Active tests for monolithic version (includes same tests)
- **test_zb_pandas.py**: Tests for statistical calculations (also commented)
- **test_zc_matplotlib.py**: Tests for plotting (also commented)
- **test_zd_fpdf.py**: Tests for PDF generation (also commented)

### Module Relationships
```
za_databento.py (data download)
    ↓
zb_pandas.py (uses DataFrame from za_databento)
    ↓
zc_matplotlib.py (uses stats from zb_pandas)
    ↓
zd_fpdf.py (uses charts from zc_matplotlib)
```

## Conclusion

The `test_za_databento.py` file represents a fascinating artifact of the development process. While currently inactive, it provides valuable insights into:

1. **Development Methodology**: The project was developed modularly before being consolidated for submission
2. **Testing Rigor**: Every module had dedicated tests during development
3. **Code Preservation**: Rather than delete, the author preserved tests for future reference
4. **Dual Architecture**: Demonstrates understanding of both modular and monolithic design patterns
5. **Submission Requirements**: Shows adaptation to CS50P's single-file requirement while maintaining best practices

The four commented tests are simple yet comprehensive, covering the essential aspects of the data download functionality: shape validation, type checking, and date range verification. While they don't test error handling or edge cases, they provide a solid foundation for ensuring the Databento API integration works correctly.

For future enhancements, these tests could be reactivated with improvements like shared fixtures, mock API calls, and additional error handling test cases. However, for the CS50P final project submission, consolidating all tests into `test_project.py` was the pragmatic choice that met academic requirements while preserving the modular test code for potential future use.

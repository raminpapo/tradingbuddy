# Documentation: test_zc_matplotlib.py

## File Metadata
- **File Path**: `/home/user/tradingbuddy/test_zc_matplotlib.py`
- **File Type**: Python Test Suite (Commented/Disabled)
- **File Size**: ~0.3 KB
- **Lines of Code**: 10 lines
- **Purpose**: Test suite for zc_matplotlib.py module (currently disabled)
- **Testing Framework**: pytest
- **Status**: All tests commented out
- **Author**: mikey <mikey@hey.com>
- **Test Coverage**: Chart generation and visualization

## Original Source

```python
# from zc_matplotlib import create_plot
# import pandas as pd
# import matplotlib.pyplot as plt

# # read test data
# df = pd.read_csv('static/MES.csv')

# def test_create_plot_name():
#     assert create_plot(df).__name__ == 'matplotlib.pyplot'
```

## High-Level Overview

### Purpose and Context

The `test_zc_matplotlib.py` file represents the **deactivated test suite** for the `zc_matplotlib.py` module, which handles all data visualization for the TradingBuddy application. This module generates the percentage return charts that are embedded in the final PDF reports, providing visual representation of market performance over the 3-month analysis period.

### Module Functionality Being Tested

The `zc_matplotlib.py` module is responsible for:

1. **Chart Generation**: Creating matplotlib plots showing cumulative returns
2. **Custom Styling**: Applying consistent visual styling (fonts, colors, layout)
3. **File Output**: Saving charts as PNG images to the static directory
4. **Data Visualization**: Converting numerical price data into intuitive visual representations

### Why This File Exists in Commented Form

Following the same pattern as `test_za_databento.py` and `test_zb_pandas.py`, this file reflects the **modular development approach**:

1. **Active Development**: Tests were functional during zc_matplotlib.py module development
2. **Consolidation**: Functionality merged into project.py for CS50P submission
3. **Test Migration**: Identical test copied to test_project.py in active form
4. **Preservation**: Commented version retained as module specification

### Relationship to test_project.py

The single commented test in `test_zc_matplotlib.py` corresponds to an active test in `test_project.py`:

**test_zc_matplotlib.py** (1 test, commented):
- test_create_plot_name()

**test_project.py** (7 tests, active):
- test_db_download_data_shape()
- test_db_download_data_type()
- test_db_download_data_date_min()
- test_db_download_data_date_max()
- test_calculate_stats_keys()
- test_expected_range()
- **test_create_plot_name()** ← Identical to matplotlib version

The test is **byte-for-byte identical** between the two files.

## Detailed Analysis of Commented Test

### Import Statements (Commented)

```python
# from zc_matplotlib import create_plot
# import pandas as pd
# import matplotlib.pyplot as plt
```

**Analysis**:
- **Modular Import**: Imports from `zc_matplotlib` module instead of `project.py`
- **Single Function**: Tests only the `create_plot()` function
- **Full Stack**: Requires both pandas (for DataFrame) and matplotlib (for comparison)

**Comparison to test_project.py**:
```python
from project import db_download_data, expected_range, calculate_stats, create_plot
import pandas as pd
from pandas import Timestamp
import matplotlib.pyplot as plt
```
The project version imports **all functions**, while the module version imports **only create_plot**.

### Test Fixture Setup (Commented)

```python
# # read test data
# df = pd.read_csv('static/MES.csv')
```

**Purpose**: Loads pre-downloaded MES (Micro E-mini S&P 500) market data for testing chart generation.

**Why Use CSV Fixture**:
1. **Fast Execution**: CSV read is milliseconds vs. API call seconds
2. **Offline Testing**: No internet connection required
3. **Reproducible Charts**: Same data produces identical visualizations
4. **Cost-Free**: No Databento API charges
5. **Shared Fixture**: Same CSV used across all test files

**Expected DataFrame Structure**:
```python
# df.head()
#                              open     high      low    close  volume  trade_count
# timestamp
# 2022-03-01 00:00:00+00:00  4386.75  4401.50  4357.25  4373.94  892156   425890
# 2022-03-02 00:00:00+00:00  4373.94  4389.25  4363.00  4384.63  745892   398234
# ...
```

**Required for Plotting**:
- **'close' column**: Price data for time series
- **datetime index**: X-axis timestamps
- **Multiple rows**: Sufficient data points for meaningful chart

### Test: test_create_plot_name() (Commented)

```python
# def test_create_plot_name():
#     assert create_plot(df).__name__ == 'matplotlib.pyplot'
```

**What It Would Test**: Validates that create_plot() returns the matplotlib.pyplot module.

**Unusual Testing Approach**:

This test is **not typical** for plotting validation. Let's analyze why:

**What It Actually Tests**:
- `create_plot(df)` executes without crashing
- The return value has a `__name__` attribute
- That `__name__` equals `'matplotlib.pyplot'`

**Inferred Implementation**:
```python
# zc_matplotlib.py
import matplotlib.pyplot as plt

def create_plot(df, symbol="MES"):
    """Generate and save cumulative return chart"""

    # Calculate cumulative returns
    returns = df['close'].pct_change()
    cumulative = (1 + returns).cumprod() - 1

    # Create figure
    plt.figure(figsize=(10, 6))
    plt.plot(df.index, cumulative * 100)  # Convert to percentage

    # Styling
    plt.title(f'{symbol} Cumulative Return')
    plt.xlabel('Date')
    plt.ylabel('Return (%)')
    plt.grid(True, alpha=0.3)

    # Save to file
    plt.savefig(f'static/{symbol}_chart.png', dpi=300, bbox_inches='tight')
    plt.close()

    # Return plt module (unusual!)
    return plt
```

**Why Return `plt`**:
- Allows test to verify matplotlib was imported and used
- Simple success indicator (function completed)
- Not standard practice (usually returns Figure or Axes object)

**Better Return Values**:

```python
# Option 1: Return Figure object
def create_plot(df, symbol="MES"):
    fig, ax = plt.subplots(figsize=(10, 6))
    # ... plotting code ...
    plt.savefig(f'static/{symbol}_chart.png')
    return fig  # Return Figure object

# Test would be:
def test_create_plot_type():
    fig = create_plot(df)
    assert isinstance(fig, plt.Figure)


# Option 2: Return file path
def create_plot(df, symbol="MES"):
    # ... plotting code ...
    filepath = f'static/{symbol}_chart.png'
    plt.savefig(filepath)
    plt.close()
    return filepath  # Return saved file path

# Test would be:
def test_create_plot_saves_file():
    filepath = create_plot(df)
    assert os.path.exists(filepath)
    assert os.path.getsize(filepath) > 1000  # Non-empty file


# Option 3: Return None (side-effect function)
def create_plot(df, symbol="MES"):
    # ... plotting code ...
    plt.savefig(f'static/{symbol}_chart.png')
    plt.close()
    # No return statement

# Test would be:
def test_create_plot_generates_file():
    create_plot(df, symbol="TEST")
    assert os.path.exists('static/TEST_chart.png')
```

**What This Test Doesn't Validate**:

The test is extremely limited in scope. It doesn't check:

1. **File Creation**: Does the PNG file actually get saved?
2. **File Quality**: Is the image readable and non-corrupted?
3. **Data Accuracy**: Does the chart correctly represent the data?
4. **Visual Correctness**: Are axes labeled? Is the title correct?
5. **Styling**: Are custom fonts, colors applied?
6. **Dimensions**: Is the image the right size?
7. **Format**: Is it actually a PNG file?
8. **Content**: Does the plot contain the expected data points?

**Why Such a Weak Test**:

Testing visualizations is inherently challenging:

1. **Subjectivity**: What makes a "good" chart?
2. **Pixel Comparison**: Brittle (fonts, antialiasing vary by system)
3. **Binary Files**: PNG images hard to assert against
4. **Visual Inspection**: Often requires human review
5. **Environment Differences**: Charts may render differently on different systems

**Industry Standard Approaches**:

```python
# Approach 1: Test file creation
def test_create_plot_saves_file():
    if os.path.exists('static/TEST_chart.png'):
        os.remove('static/TEST_chart.png')

    create_plot(df, symbol="TEST")

    assert os.path.exists('static/TEST_chart.png')
    assert os.path.getsize('static/TEST_chart.png') > 5000  # Reasonable file size


# Approach 2: Test plot object properties
def test_create_plot_structure():
    fig = create_plot(df)

    assert len(fig.axes) == 1, "Should have one subplot"
    ax = fig.axes[0]

    assert len(ax.lines) == 1, "Should have one line plot"
    assert ax.get_xlabel() == 'Date', "X-axis label incorrect"
    assert 'Return' in ax.get_ylabel(), "Y-axis label missing 'Return'"


# Approach 3: Test data in plot
def test_create_plot_data():
    fig = create_plot(df)
    ax = fig.axes[0]
    line = ax.lines[0]

    # Check number of data points
    xdata, ydata = line.get_data()
    assert len(xdata) == len(df), "Wrong number of data points"


# Approach 4: Visual regression testing (advanced)
import matplotlib.testing.decorators as mpl_test

@mpl_test.image_comparison(baseline_images=['mes_chart'],
                            extensions=['png'])
def test_create_plot_visual():
    """Compare generated chart to baseline image"""
    create_plot(df)
    # Test framework compares output to reference image
```

## The zc_matplotlib.py Module (Inferred Structure)

While we don't have the source code visible, we can infer the module structure from the test and project context:

```python
# zc_matplotlib.py (inferred implementation)

import matplotlib.pyplot as plt
import matplotlib
import pandas as pd

# Configure matplotlib for consistent output
matplotlib.use('Agg')  # Non-interactive backend
plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = 10


def create_plot(df, symbol="MES"):
    """
    Generate cumulative return chart from OHLCV DataFrame

    Args:
        df: pandas DataFrame with 'close' column and datetime index
        symbol: Symbol name for title and filename (default: "MES")

    Returns:
        matplotlib.pyplot module (for test compatibility)

    Side Effects:
        Saves PNG file to static/{symbol}_chart.png
    """

    # Calculate cumulative percentage returns
    returns = df['close'].pct_change()
    cumulative_returns = (1 + returns).cumprod() - 1

    # Create figure with specific dimensions
    fig, ax = plt.subplots(figsize=(8, 4.5))

    # Plot cumulative returns as percentage
    ax.plot(df.index, cumulative_returns * 100,
            color='#2E86AB',  # Custom blue color
            linewidth=2)

    # Styling
    ax.set_title(f'{symbol} - 3 Month Cumulative Return',
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Date', fontsize=11)
    ax.set_ylabel('Cumulative Return (%)', fontsize=11)

    # Grid for readability
    ax.grid(True, alpha=0.3, linestyle='--')

    # Remove top and right spines (cleaner look)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    # Add horizontal line at y=0
    ax.axhline(y=0, color='black', linewidth=0.8, alpha=0.5)

    # Format dates on x-axis
    fig.autofmt_xdate()  # Rotate and align date labels

    # Tight layout to prevent label cutoff
    plt.tight_layout()

    # Save to file
    output_path = f'static/{symbol}_chart.png'
    plt.savefig(output_path, dpi=300, bbox_inches='tight')

    # Close figure to free memory
    plt.close(fig)

    # Return pyplot module (for test compatibility)
    return plt
```

**Key Features**:

1. **Cumulative Returns**: Shows total return from start date
2. **Percentage Format**: Multiplies by 100 for readability
3. **Custom Styling**: Colors, fonts, line thickness
4. **Clean Design**: Removes unnecessary chart elements
5. **High DPI**: 300 DPI for print-quality output
6. **Memory Management**: Closes figure after saving

## Visualization Best Practices

### What Makes a Good Financial Chart

The create_plot() function should produce charts with:

1. **Clear Title**: Symbol and time period indicated
2. **Labeled Axes**: Date on X, Return % on Y
3. **Readable Scale**: Appropriate tick marks and labels
4. **Zero Line**: Horizontal line at y=0 for reference
5. **Grid**: Helps read values from chart
6. **Professional Styling**: Clean, uncluttered design
7. **High Resolution**: 300 DPI for crisp PDF embedding
8. **Consistent Branding**: Same fonts/colors across all charts

### Cumulative Return Calculation

**Why Cumulative Returns**:

```python
# Daily returns
daily_returns = df['close'].pct_change()
# [0.002, -0.015, 0.008, -0.003, ...]

# Cumulative returns (compounded)
cumulative = (1 + daily_returns).cumprod() - 1
# Converts: [0.002, -0.013, -0.005, -0.008, ...]

# As percentage
cumulative_pct = cumulative * 100
# [-0.2%, -1.3%, -0.5%, -0.8%, ...]
```

**Why Not Simple Sum**:
- Returns compound multiplicatively, not additively
- `(1.02) × (0.98) ≠ 1.00` (compounding effect)
- Cumulative product handles this correctly

**Interpretation**:
- **+5%**: Market up 5% from start date
- **-3%**: Market down 3% from start date
- **0%**: Market unchanged

### Chart Styling Considerations

**Font Choice (Arial)**:
- Sans-serif font for digital readability
- Widely available across systems
- Professional appearance
- Embeds cleanly in PDFs

**Color Selection**:
- **Blue tones**: Professional, trustworthy
- **High contrast**: Easy to read when printed
- **Single color**: Focus on data, not decoration

**Size and Resolution**:
- **Figure size**: 8×4.5 inches (landscape orientation)
- **DPI**: 300 (print quality)
- **File size**: ~100-200 KB per chart
- **Format**: PNG (supports transparency, good compression)

## Testing Challenges for Visualization Code

### Why Plotting is Hard to Test

1. **Platform Dependency**:
   - Font rendering varies by OS
   - Antialiasing differs
   - Color profiles vary

2. **Binary Output**:
   - PNG files are binary
   - Can't use text-based assertions
   - Pixel-perfect comparison is brittle

3. **Non-Determinism**:
   - Timestamps may include milliseconds
   - Random elements (if any)
   - Version differences in matplotlib

4. **Subjective Quality**:
   - What's "correct" for a chart?
   - Visual appeal is subjective
   - Hard to quantify in tests

### Improved Testing Strategy

**Minimal Test** (current approach):
```python
def test_create_plot_name():
    assert create_plot(df).__name__ == 'matplotlib.pyplot'
```
**Pros**: Simple, fast, won't break
**Cons**: Tests almost nothing

**Better Test Suite**:

```python
import os
import matplotlib.pyplot as plt
from PIL import Image  # For image validation

def test_create_plot_generates_file():
    """Test that PNG file is created"""
    output_file = 'static/TEST_chart.png'

    # Clean up if exists
    if os.path.exists(output_file):
        os.remove(output_file)

    # Generate chart
    create_plot(df, symbol="TEST")

    # Verify file exists
    assert os.path.exists(output_file), "Chart file not created"

    # Verify file is non-empty
    assert os.path.getsize(output_file) > 5000, "Chart file too small"

    # Cleanup
    os.remove(output_file)


def test_create_plot_valid_png():
    """Test that output is a valid PNG image"""
    output_file = 'static/TEST_chart.png'

    create_plot(df, symbol="TEST")

    # Try to open as image
    try:
        img = Image.open(output_file)
        assert img.format == 'PNG', "File is not PNG format"
        assert img.size[0] > 500, "Image width too small"
        assert img.size[1] > 300, "Image height too small"
    finally:
        os.remove(output_file)


def test_create_plot_data_points():
    """Test that chart contains correct number of data points"""
    # Create plot but don't close figure
    # (Requires modifying create_plot to return Figure)

    fig = plt.figure()
    ax = fig.add_subplot(111)

    # Simplified version of create_plot
    returns = df['close'].pct_change()
    cumulative = (1 + returns).cumprod() - 1
    ax.plot(df.index, cumulative * 100)

    # Get plotted data
    line = ax.lines[0]
    xdata, ydata = line.get_data()

    # Verify data points
    assert len(xdata) == len(df), "Wrong number of X data points"
    assert len(ydata) == len(df), "Wrong number of Y data points"

    plt.close(fig)


def test_create_plot_no_crash():
    """Test that create_plot doesn't raise exceptions"""
    try:
        create_plot(df)
    except Exception as e:
        pytest.fail(f"create_plot raised exception: {e}")


def test_create_plot_return_type():
    """Test return value is matplotlib.pyplot module"""
    result = create_plot(df)
    assert hasattr(result, '__name__')
    assert result.__name__ == 'matplotlib.pyplot'
```

### Visual Regression Testing (Advanced)

```python
# Using matplotlib's built-in testing tools
import matplotlib.testing.decorators as mpl_test

@mpl_test.image_comparison(
    baseline_images=['mes_cumulative_return'],
    extensions=['png'],
    tol=10  # Tolerance for pixel differences
)
def test_create_plot_visual_regression():
    """
    Compare generated chart to baseline reference image

    First run: Generates baseline in baseline_images/
    Subsequent runs: Compares against baseline
    """
    create_plot(df, symbol="MES")
```

**How It Works**:
1. First test run generates "baseline" image
2. Developer manually verifies baseline is correct
3. Future runs compare new output to baseline
4. Test fails if images differ beyond tolerance

## Performance Considerations

### Execution Time

If this test were active:

```
test_create_plot_name    ~500ms  (CSV read + plot generation + file I/O)
```

**Breakdown**:
- CSV read: ~10ms
- Return calculation: ~5ms
- Plot generation: ~300ms (matplotlib overhead)
- File save: ~100ms (PNG encoding)
- Cleanup: ~10ms

**Compared to Other Tests**:
- API tests: ~3000ms (6× slower due to network)
- Calculation tests: ~50ms (10× faster, pure math)
- Plot tests: ~500ms (middle ground)

### Memory Usage

Matplotlib figures can consume significant memory:

```python
# Single chart
- Figure object: ~5 MB in memory
- Saved PNG: ~100 KB on disk

# Multiple charts (4 symbols)
- Peak memory: ~20 MB
- Total disk: ~400 KB

# Why plt.close() is important
- Releases figure memory
- Prevents memory leak in loops
- Critical for batch processing
```

**Best Practice**:
```python
for symbol in symbols:
    fig = create_plot(df, symbol)
    plt.savefig(f'{symbol}_chart.png')
    plt.close(fig)  # Free memory!
```

## Integration with Broader Application

### Data Flow Pipeline

```
1. db_download_data()       (za_databento.py)
        ↓
   DataFrame with OHLCV

2. calculate_stats(df)      (zb_pandas.py)
        ↓
   Statistics dictionary

3. create_plot(df)          (zc_matplotlib.py) ← TESTED HERE
        ↓
   PNG chart file (static/{symbol}_chart.png)

4. generate_pdf(stats)      (zd_fpdf.py)
        ↓
   Embeds PNG charts in PDF report
```

### How Charts Are Used in PDF

```python
# zd_fpdf.py (inferred usage)

class PDF(FPDF):
    def add_symbol_page(self, symbol, stats):
        self.add_page()

        # Display statistics
        self.cell(text=f"{symbol}: {stats['close']}")
        # ... more stats ...

        # Embed chart
        chart_path = f'static/{symbol}_chart.png'
        if os.path.exists(chart_path):
            self.image(chart_path, x=10, y=100, w=190)
            # x=10mm, y=100mm, w=190mm width
```

**Chart Purpose in PDF**:
- Visual complement to numerical statistics
- Shows return trajectory over time
- Helps identify trends and volatility patterns
- Makes report more engaging and professional

## Educational Value

### CS50P Concepts Demonstrated

1. **Library Integration**: Using matplotlib for visualization
2. **File I/O**: Saving images to disk
3. **Data Transformation**: Converting prices to returns
4. **Module Design**: Focused, single-responsibility function
5. **Testing**: Validating visual output programmatically

### Data Visualization Principles

1. **Data-Ink Ratio**: Maximize information, minimize decoration
2. **Chart Selection**: Time series → line chart
3. **Color Theory**: Professional, high-contrast colors
4. **Typography**: Readable fonts and sizes
5. **Layout**: Proper spacing, alignment, labeling

### Financial Charting

1. **Cumulative Returns**: Industry-standard performance metric
2. **Time Series**: Appropriate for financial data
3. **Benchmark Comparison**: Can overlay multiple series
4. **Reference Lines**: Zero line shows break-even

## Related Files and Dependencies

### Direct Dependencies
- **zc_matplotlib.py**: Module being tested (chart generation)
- **static/MES.csv**: Test fixture with sample data
- **matplotlib**: Plotting library
- **pandas**: DataFrame for data handling

### Upstream Dependencies
- **za_databento.py**: Provides OHLCV DataFrame
- **zb_pandas.py**: Could provide stats for annotation

### Downstream Dependencies
- **zd_fpdf.py**: Embeds generated PNG charts in PDF
- **PDF Report**: Final output includes these visualizations

### Complementary Test Files
- **test_project.py**: Contains identical test in active form
- **test_za_databento.py**: Tests data download (commented)
- **test_zb_pandas.py**: Tests calculations (commented)
- **test_zd_fpdf.py**: Tests PDF generation (commented)

## Conclusion

The `test_zc_matplotlib.py` file, though containing only a single commented test, represents testing for a critical visual component of the TradingBuddy application. The test validates the most basic requirement: that the `create_plot()` function executes without crashing and returns the expected matplotlib module.

While this minimal test approach is pragmatic given the challenges of automated visual testing, it leaves significant validation gaps:

1. **File Creation**: Doesn't verify PNG is actually saved
2. **Visual Correctness**: Doesn't check chart appearance
3. **Data Accuracy**: Doesn't validate plotted values
4. **Styling**: Doesn't confirm fonts, colors, layout

For production use, the test suite should be enhanced with:
- File existence and size checks
- PNG format validation
- Data point count verification
- Basic structural assertions (axes, labels, title)

The commented state of this file reflects the same dual-architecture pattern seen across all test files: active modular testing during development, consolidated into `test_project.py` for CS50P submission. The preservation of this commented code serves as valuable documentation of the module's expected behavior and provides a foundation for future test enhancement if the modular architecture is restored.

Despite its simplicity, the test demonstrates awareness that even hard-to-test components like visualization code should have some automated validation, even if that validation is minimal. This represents a pragmatic balance between perfect test coverage and practical development constraints.

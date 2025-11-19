# Documentation: zd_fpdf.py

## File Metadata
- **File Path**: `/home/user/tradingbuddy/zd_fpdf.py`
- **File Type**: Python Module - PDF Generation Layer
- **File Size**: ~4.2 KB
- **Lines of Code**: 156 lines
- **Purpose**: Custom PDF class with specialized drawing methods for financial reports
- **Last Modified**: 2023-02-27 (per git history)
- **Author**: mikey <mikey@hey.com>
- **Dependencies**: fpdf (FPDF class), numpy

## Original Source

```python
from fpdf import FPDF
import numpy as np


class PDF(FPDF):
    def __init__(self):
        super().__init__(orientation='L')
        self.add_page()
        self.set_margin(0)


    def draw_circle(self, xpos, ypos, rad=25, symbol='', name=''):
        '''
        draws a filled circle of radius rad at xpos, ypos
        xpos: abscissa of upper-left bounding box
        ypos: ordinate of upper-left bounding box
        rad: radius of circle. for example, 25
        symbol: product symbol. for example '/MES'
        name: product name. for example, 'Micro S&P'
        '''

        # draw circle
        self.set_line_width(1)
        self.set_draw_color(240)
        self.set_fill_color(r=83, g=167, b=219)
        self.circle(x=xpos, y=ypos, r=rad, style='F')

        # add text annotation
        self.set_font('Arial', 'B', 16)
        self.set_xy(xpos, ypos)
        self.cell(w=rad, h=rad-2, txt='{}'.format(symbol), align='C')

        self.set_font('Arial', '', 14)
        self.set_xy(xpos, ypos*2.85)
        self.cell(w=rad, h=rad-2, txt='{}'.format(name), align='C')


    def draw_hilo(self, high, low, close,
              x_start, y_start,
              x_end, y_end):
        '''
        draws a high-low-close line with circle at the most recent close price
        high: underlying high price
        low: underlying low price
        x_start: abscissa of first point
        y_start: ordinate of first point
        x_end: abscissa of second point
        y_end: ordinate of second point
        '''

        # draw line
        self.set_line_width(1)
        self.set_draw_color(r=112, g=112, b=112)
        self.line(x1=x_start, y1=y_start,
                 x2=x_end, y2=y_end)

        # calculate close position
        length = x_end - x_start
        high_low = high - low
        close_low = close - low
        circle_x_position = x_start + ((close_low / high_low) * length)

        # draw circle at close position
        self.draw_circle(xpos=circle_x_position, ypos=y_start-1.5, rad=3)

        # add annotations
        self.set_font('Arial', '', 12)

        # draw low text
        self.set_xy(x_start - self.get_string_width('{:,.0f}'.format(low)) - 2,
                   y_start-8)
        self.cell(h=10, txt='{:,.0f}'.format(low), align='L')
        self.set_xy(x_start - self.get_string_width('Low') - 2, y_start-2)
        self.cell(h=10, txt='Low', align='L')

        # draw high text
        self.set_xy(x_end, y_end-8)
        self.cell(h=10, txt='{:,.0f}'.format(high), align='L')
        self.set_xy(x_end, y_end-2)
        self.cell(h=10, txt='High', align='L')

        # draw close text
        self.set_font('Arial', '', 14)
        self.set_xy(circle_x_position - (self.get_string_width('{:,.0f}'.format(close)) / 2),       y_end-12)
        self.cell(h=10, txt='{:,.0f}'.format(close), align='C')


    def draw_sd(self, xpos, ypos, sd):
        '''
        plots a normal distribution with one, two and three standard deviation movement values.
        xpos: x position
        ypos: y position
        sd: float standard deviation value
        '''

        # plot the standard curve
        self.image('static/distribution.png', x=xpos, y=ypos,
                  h=30, w=100)

        # add annotations
        self.set_font('Arial', '', 12)

        # write lows
        sd_one_len = self.get_string_width(str(int(sd)))
        sd_two_len = self.get_string_width(str(int(sd * 2.0)))
        sd_three_len = self.get_string_width(str(int(sd * 3.0)))

        # low 3
        self.set_xy(xpos*1.05, ypos+28)
        self.cell(h=10, txt='{:,.0f}'.format(int(sd * 3.0)), align='L')

        # low 2
        self.set_xy(xpos*1.19, ypos+28)
        self.cell(h=10, txt='{:,.0f}'.format(int(sd * 2.0)), align='L')

        # low 1
        self.set_xy(xpos*1.35, ypos+28)
        self.cell(h=10, txt='{:,.0f}'.format(int(sd)), align='L')

        # write highs
        # high 1
        self.set_xy(xpos*1.53, ypos+28)
        self.cell(h=10, txt='{:,.0f}'.format(int(sd)), align='L')

        # high 2
        self.set_xy(xpos*1.66, ypos+28)
        self.cell(h=10, txt='{:,.0f}'.format(int(sd * 2.0)), align='L')

        # high 3
        self.set_xy(xpos*1.80, ypos+28)
        self.cell(h=10, txt='{:,.0f}'.format(int(sd * 3.0)), align='L')


def main():
    # create pdf
    pdf = PDF()

    # draw sd
    pdf.draw_sd(xpos=105, ypos=7, sd=25)

    # draw circle
    pdf.draw_circle(xpos=10, ypos=10, symbol='/ES')

    # high low close
    pdf.draw_hilo(high=100, low=10, close=79,
              x_start=55, y_start=22,
              x_end=100, y_end=22)

    # add chart
    pdf.image('static/MES_chart.png', x=190, y=8,
    h=30, w=100)


if __name__ == '__main__':
    main()
```

## High-Level Overview

### Purpose and Context

The `zd_fpdf.py` module serves as the **PDF generation layer** for TradingBuddy, providing a custom PDF class with specialized drawing methods for creating professional financial reports. This module extends the fpdf2 library with domain-specific functionality tailored to visualizing trading statistics.

**Core Responsibilities**:
1. **PDF Initialization**: Configure landscape orientation and page settings
2. **Visual Elements**: Draw circles, lines, and text with precise positioning
3. **Data Visualization**: Embed charts and statistical graphics
4. **Text Formatting**: Display numbers with thousand separators and proper alignment

### fpdf2 Library Overview

**What is fpdf2?**
- Pure Python PDF generation library (no external dependencies)
- Fork of original PyFPDF with active maintenance
- Creates PDFs programmatically without templates
- Supports shapes, text, images, colors, fonts

**Why fpdf2 for This Project?**
1. **Precise Control**: Millimeter-level positioning for complex layouts
2. **Lightweight**: No heavyweight dependencies (vs. ReportLab)
3. **Simple API**: Easy to learn and use
4. **Custom Classes**: Extendable for domain-specific needs
5. **No Templating**: Generate dynamic content programmatically

### PDF Class Architecture

**Inheritance Structure**:
```
FPDF (from fpdf library)
  ↓
PDF (custom class in zd_fpdf.py)
  ↓
  Methods:
  - __init__(): Constructor with landscape setup
  - draw_circle(): Symbol identification circles
  - draw_hilo(): High-low-close price lines
  - draw_sd(): Standard deviation annotations
  + All inherited FPDF methods
```

**Design Pattern**: Composition of simple drawing primitives
- Each method does one thing well
- Methods can be combined for complex layouts
- Separation of data (from app.py) and presentation (this module)

### Custom Drawing Methods

**Method 1: draw_circle(xpos, ypos, rad, symbol, name)**
- **Purpose**: Draw filled circle with centered symbol label
- **Use Case**: Symbol identification at left margin
- **Visual**: Blue circle with white text (e.g., "/MES")

**Method 2: draw_hilo(high, low, close, x_start, y_start, x_end, y_end)**
- **Purpose**: Draw line showing price range with current position
- **Use Case**: Visualize current price relative to 3-month high/low
- **Visual**: Horizontal gray line with circular marker at close price

**Method 3: draw_sd(xpos, ypos, sd)**
- **Purpose**: Display normal distribution with standard deviation values
- **Use Case**: Show expected daily price movement probabilities
- **Visual**: Embedded distribution image with annotated values

## Detailed Walkthrough

### Section 1: Import Block (Lines 1-2)

```python
from fpdf import FPDF
import numpy as np
```

**Line 1: fpdf Library**
```python
from fpdf import FPDF
```
- Imports base FPDF class
- **Installation**: `pip install fpdf2` (not `fpdf` - that's outdated version)
- **Version**: Assumes fpdf2 >= 2.0
- **Alternative**: `from fpdf2 import FPDF` (explicit version)

**Line 2: numpy**
```python
import numpy as np
```
- **Interesting**: Imported but never used in this module!
- Likely leftover from development
- Can be safely removed

### Section 2: PDF Class Definition (Lines 5-9)

```python
class PDF(FPDF):
    def __init__(self):
        super().__init__(orientation='L')
        self.add_page()
        self.set_margin(0)
```

**Analysis**:

**Line 5: Class Declaration**
```python
class PDF(FPDF):
```
- Inherits all FPDF methods and properties
- **Custom Extensions**: Adds draw_circle, draw_hilo, draw_sd methods
- **Name**: Simple "PDF" name works because module is zd_fpdf.py

**Line 6-7: Constructor**
```python
def __init__(self):
    super().__init__(orientation='L')
```
- Calls parent constructor with landscape orientation
- **'L'**: Landscape (wide) vs 'P' for Portrait (tall)
- **Default size**: A4 (297mm × 210mm in landscape)
- **Units**: Millimeters (fpdf2 default)

**Line 8: Add First Page**
```python
self.add_page()
```
- Creates initial page automatically
- **Convenience**: Users don't need to call add_page() separately
- **Single Page**: This project only needs one page
- **Alternative**: Could add pages in app.py instead

**Line 9: Remove Margins**
```python
self.set_margin(0)
```
- Sets all margins (top, right, bottom, left) to 0mm
- **Why**: Allows precise positioning from (0,0) origin
- **Trade-off**: Must manually manage content bounds
- **Safety**: Risk of content being cut off at page edges

### Section 3: draw_circle Method (Lines 12-35)

#### Docstring (Lines 13-20)

```python
'''
draws a filled circle of radius rad at xpos, ypos
xpos: abscissa of upper-left bounding box
ypos: ordinate of upper-left bounding box
rad: radius of circle. for example, 25
symbol: product symbol. for example '/MES'
name: product name. for example, 'Micro S&P'
'''
```

**Analysis**:
- Clear parameter descriptions
- **Geometric note**: (xpos, ypos) is upper-left of bounding box, not circle center
- Examples provided for clarity
- **name parameter**: Currently unused in practice (always passed as '')

#### Circle Drawing (Lines 22-26)

```python
# draw circle
self.set_line_width(1)
self.set_draw_color(240)
self.set_fill_color(r=83, g=167, b=219)
self.circle(x=xpos, y=ypos, r=rad, style='F')
```

**Line 23: Line Width**
```python
self.set_line_width(1)
```
- 1mm border width
- **Note**: With style='F' (filled), border color doesn't matter
- May be redundant but doesn't hurt

**Line 24: Border Color**
```python
self.set_draw_color(240)
```
- Grayscale 240 (very light gray, almost white)
- **Single argument**: Grayscale mode (0=black, 255=white)
- Not visible with filled style

**Line 25: Fill Color**
```python
self.set_fill_color(r=83, g=167, b=219)
```
- **RGB**: (83, 167, 219) = Light blue
- **Hex equivalent**: #53A7DB
- **Brand color**: Matches chart line color
- **Visual effect**: Professional, trustworthy appearance

**Line 26: Draw Circle**
```python
self.circle(x=xpos, y=ypos, r=rad, style='F')
```
- **x, y**: Upper-left corner of bounding box
- **r**: Radius (e.g., 25mm for symbol circles, 3mm for close marker)
- **style='F'**: Filled (alternatives: 'D'=draw outline, 'FD'=both)

#### Symbol Text (Lines 28-31)

```python
# add text annotation
self.set_font('Arial', 'B', 16)
self.set_xy(xpos, ypos)
self.cell(w=rad, h=rad-2, txt='{}'.format(symbol), align='C')
```

**Line 29: Font Setup**
- Family: Arial (standard sans-serif)
- Style: 'B' (Bold)
- Size: 16pt (large, prominent)

**Line 30: Position**
- (xpos, ypos): Upper-left of bounding box
- **Note**: Text will be centered within cell, not at this exact point

**Line 31: Text Cell**
- **w=rad**: Cell width equals radius (e.g., 25mm)
- **h=rad-2**: Height slightly less than radius
- **txt**: Symbol string (e.g., "/MES")
- **align='C'**: Center horizontally within cell
- **Result**: Text appears centered in circle

#### Name Text (Lines 33-35)

```python
self.set_font('Arial', '', 14)
self.set_xy(xpos, ypos*2.85)
self.cell(w=rad, h=rad-2, txt='{}'.format(name), align='C')
```

**Line 33: Font Change**
- Style: '' (Regular, not bold)
- Size: 14pt (smaller than symbol)

**Line 34: Position Calculation**
- **ypos*2.85**: Mysterious multiplier!
- **Example**: If ypos=10, text at y=28.5
- **Purpose**: Position below circle
- **Problem**: Formula doesn't scale properly
  - For ypos=40: 40*2.85 = 114 (way too far down)
  - For ypos=10: 10*2.85 = 28.5 (reasonable)
- **Better formula**: `ypos + rad*2 + 5` (below circle + offset)

**Line 35: Name Display**
- Currently always empty string ('')
- **Potential use**: "Micro S&P", "Micro Nasdaq", etc.
- Not implemented in app.py

### Section 4: draw_hilo Method (Lines 38-85)

#### Docstring (Lines 39-49)

**Parameters**:
- **high, low, close**: Price values (e.g., 4285, 3935, 4123)
- **x_start, y_start**: Left endpoint coordinates
- **x_end, y_end**: Right endpoint coordinates

**Visual**: Horizontal line with price labels and circle marker

#### Line Drawing (Lines 51-55)

```python
# draw line
self.set_line_width(1)
self.set_draw_color(r=112, g=112, b=112)
self.line(x1=x_start, y1=y_start,
         x2=x_end, y2=y_end)
```

**Line 52-53: Styling**
- Width: 1mm
- Color: Medium gray RGB(112, 112, 112) = #707070
- **Consistent**: Matches chart reference elements

**Line 54-55: Draw Line**
- Horizontal line (y_start == y_end)
- Example: (55, 52) to (100, 52) = 45mm long line

#### Close Position Calculation (Lines 57-61)

```python
# calculate close position
length = x_end - x_start
high_low = high - low
close_low = close - low
circle_x_position = x_start + ((close_low / high_low) * length)
```

**Mathematical Mapping**:
```
Price range: [low, high]
Line range: [x_start, x_end]

Formula: x = x_start + ((price - low) / (high - low)) × length

Example:
high = 4285
low = 3935
close = 4123
range = 4285 - 3935 = 350 points
close_position = (4123 - 3935) / 350 = 188 / 350 = 0.537 (53.7%)

x_start = 55mm
x_end = 100mm
length = 45mm
circle_x = 55 + (0.537 × 45) = 55 + 24.17 = 79.17mm
```

**Result**: Circle positioned proportionally along line

#### Close Price Marker (Line 63-64)

```python
# draw circle at close position
self.draw_circle(xpos=circle_x_position, ypos=y_start-1.5, rad=3)
```

- **Recursive call**: Uses own draw_circle method
- **rad=3**: Small 3mm radius (vs 25mm for symbols)
- **ypos offset**: -1.5mm above line for better visibility
- **No text**: symbol='' and name='' (defaults)

#### Price Annotations (Lines 66-85)

**Low Price Labels (Lines 70-74)**:
```python
# draw low text
self.set_xy(x_start - self.get_string_width('{:,.0f}'.format(low)) - 2,
           y_start-8)
self.cell(h=10, txt='{:,.0f}'.format(low), align='L')
self.set_xy(x_start - self.get_string_width('Low') - 2, y_start-2)
self.cell(h=10, txt='Low', align='L')
```

**Positioning Logic**:
- `get_string_width()`: Calculate text width in mm
- `x_start - width - 2`: Position text to left of line start
- Two labels: Price value above "Low" label
- **Formatting**: `{:,.0f}` adds thousand separators (3,935 not 3935)

**High Price Labels (Lines 76-80)**: Similar to low, but right-aligned

**Close Price Label (Lines 82-85)**:
```python
# draw close text
self.set_font('Arial', '', 14)
self.set_xy(circle_x_position - (self.get_string_width('{:,.0f}'.format(close)) / 2), y_end-12)
self.cell(h=10, txt='{:,.0f}'.format(close), align='C')
```

- **Larger font**: 14pt (vs 12pt for high/low)
- **Center aligned**: Positioned above circle marker
- **Offset**: -12mm above line (higher than high/low labels)

### Section 5: draw_sd Method (Lines 88-131)

#### Docstring (Lines 89-94)

**Purpose**: Overlay standard deviation values on normal distribution image

**Parameters**:
- **xpos, ypos**: Upper-left position for image
- **sd**: One standard deviation value (e.g., 45 points)

#### Image Embedding (Lines 96-98)

```python
# plot the standard curve
self.image('static/distribution.png', x=xpos, y=ypos,
          h=30, w=100)
```

**Image**: Pre-created normal distribution curve PNG
- **Assumption**: File exists at static/distribution.png
- **Dimensions**: 100mm wide × 30mm tall
- **Content**: Bell curve with shaded regions

**No Error Handling**: Crashes if image missing

#### Text Positioning Calculations (Lines 103-106)

```python
# write lows
sd_one_len = self.get_string_width(str(int(sd)))
sd_two_len = self.get_string_width(str(int(sd * 2.0)))
sd_three_len = self.get_string_width(str(int(sd * 3.0)))
```

**Calculated but never used**:
- These variables compute text widths
- Presumably for centering text under curve peaks
- **Actually**: Positions are hardcoded with xpos multipliers
- **Code smell**: Dead code that should be removed

#### Standard Deviation Annotations (Lines 108-131)

**Pattern**: 6 text labels (3 negative SDs, 3 positive SDs)

**Positioning Formula**: `xpos * multiplier`
- **Problem**: Scales with xpos instead of being offset-based
- **Example multipliers**: 1.05, 1.19, 1.35 (left side), 1.53, 1.66, 1.80 (right side)

**Label Examples**:
```python
# If sd=45, displays:
# Left:  -135, -90, -45
# Right:  +45, +90, +135
```

**Formatting**: `{:,.0f}` with thousand separators

**Better Approach**: Use absolute positioning
```python
self.set_xy(xpos + 5, ypos + 28)   # Fixed offset from image position
```

### Section 6: Main Function (Lines 134-156)

**Purpose**: Testing and demonstration

**Test Elements**:
1. **PDF creation**: Instantiate custom PDF class
2. **draw_sd**: Standard deviation at (105, 7)
3. **draw_circle**: Symbol circle at (10, 10)
4. **draw_hilo**: Price line from (55, 22) to (100, 22)
5. **image**: Embed chart at (190, 8)

**Missing**: No `pdf.output('test.pdf')` call
- PDF created but not saved
- To test: Add `pdf.output('test.pdf')` before end

## Implementation Details

### Coordinate System

**Origin**: Top-left corner (0, 0)
**Units**: Millimeters
**X-axis**: Left to right (0 to 297 for A4 landscape)
**Y-axis**: Top to bottom (0 to 210 for A4 landscape)

```
(0,0) ────────────────────────────────────────── (297,0)
  │                                                  │
  │          PDF Content Area                       │
  │          (297mm × 210mm)                        │
  │                                                  │
(0,210) ──────────────────────────────────────── (297,210)
```

### Text Rendering

**Font Loading**: Arial is built-in (no external font files needed)

**Font Styles**:
- Regular: `self.set_font('Arial', '', size)`
- Bold: `self.set_font('Arial', 'B', size)`
- Italic: `self.set_font('Arial', 'I', size)`
- Bold Italic: `self.set_font('Arial', 'BI', size)`

**Text Positioning**:
- `set_xy(x, y)`: Set cursor position
- `cell(w, h, txt, align)`: Draw text in rectangular cell
- `multi_cell()`: Text with automatic line breaks

### Color Management

**Color Models Supported**:
1. **Grayscale**: Single value 0-255
2. **RGB**: Three values (r, g, b) each 0-255

**Color Types**:
- `set_draw_color()`: Shapes and lines
- `set_fill_color()`: Shape interiors
- `set_text_color()`: Text (set in app.py, not this module)

**Brand Colors**:
- Blue: RGB(83, 167, 219) #53A7DB
- Gray: RGB(112, 112, 112) #707070

### Number Formatting

**Thousand Separators**: `{:,.0f}.format(value)`
```python
4123 → "4,123"
10500 → "10,500"
```

**Precision Control**: `.0f` for whole numbers
- Alternative: `.2f` for 2 decimals (4123.75)

## Usage Examples

### Create Simple PDF

```python
from zd_fpdf import PDF

pdf = PDF()
pdf.draw_circle(xpos=10, ypos=10, rad=25, symbol='/MES')
pdf.output('output.pdf')
```

### Full Report Page

```python
pdf = PDF()

# Symbol circle
pdf.draw_circle(xpos=10, ypos=40, symbol='/MES')

# Price range
pdf.draw_hilo(high=4285, low=3935, close=4123,
              x_start=55, y_start=52,
              x_end=100, y_end=52)

# Standard deviation
pdf.draw_sd(xpos=105, ypos=37, sd=45)

# Chart
pdf.image('static/MES_chart.png', x=208, y=39, h=35, w=85)

pdf.output('report.pdf')
```

### Multiple Symbols

```python
pdf = PDF()
ypos = 40

for symbol_data in symbols:
    pdf.draw_circle(xpos=10, ypos=ypos, symbol=symbol_data['symbol'])
    pdf.draw_hilo(high=symbol_data['high'], low=symbol_data['low'],
                  close=symbol_data['close'],
                  x_start=55, y_start=ypos+12,
                  x_end=100, y_end=ypos+12)
    pdf.draw_sd(xpos=105, ypos=ypos+7, sd=symbol_data['one_sd'])
    pdf.image(f"static/{symbol_data['symbol']}_chart.png",
              x=208, y=ypos-1, h=35, w=85)
    ypos += 40  # Next symbol

pdf.output('multi_symbol_report.pdf')
```

## Related Files

- **Main Application**: [app.py_docs.md](app.py_docs.md) - Uses PDF class for report generation
- **Statistics Module**: [zb_pandas.py_docs.md](zb_pandas.py_docs.md) - Provides data for annotations
- **Visualization Module**: [zc_matplotlib.py_docs.md](zc_matplotlib.py_docs.md) - Creates embedded charts
- **Project Overview**: [README.md_docs.md](README.md_docs.md) - PDF generation architecture

## Tests and Validation

### Visual Inspection

- [ ] Circles are blue and filled
- [ ] Symbol text is white, bold, centered
- [ ] High-low line is gray and horizontal
- [ ] Close marker is positioned correctly
- [ ] Price labels have thousand separators
- [ ] Standard deviation values are symmetric
- [ ] All text is Arial font

### Unit Tests

```python
def test_pdf_initialization():
    """Verify PDF creates in landscape mode"""
    pdf = PDF()
    assert pdf.orientation == 'L'
    assert pdf.page == 1  # Page automatically added

def test_draw_circle_creates_elements():
    """Verify circle method adds content"""
    pdf = PDF()
    initial_len = len(pdf.pages[0])
    pdf.draw_circle(xpos=10, ypos=10, symbol='/MES')
    assert len(pdf.pages[0]) > initial_len
```

## Keywords

`#zd_fpdf.py` `#PDF-generation` `#fpdf2-library` `#custom-PDF-class` `#landscape-orientation` `#drawing-methods` `#circle-drawing` `#line-drawing` `#text-positioning` `#color-management` `#image-embedding` `#financial-reports` `#coordinate-system` `#font-styling` `#number-formatting` `#normal-distribution` `#price-visualization` `#brand-colors` `#millimeter-units` `#programmatic-PDF`

## Revision History

- **2023-02-27**: Initial implementation (per git log)
- **Documentation Generated**: 2025-11-19

# Keyword Index: zd_fpdf.py

## A

### add_page()
**Description**: FPDF method creating new page in PDF document
**Context**: Called in __init__() to create initial page automatically
**Links**: [zd_fpdf.py_docs.md#add-first-page](zd_fpdf.py_docs.md#add-first-page)

### Arial Font
**Description**: Standard sans-serif font used for all text in PDF
**Context**: Set with self.set_font('Arial', style, size) in various methods
**Links**: [zd_fpdf.py_docs.md#font-loading](zd_fpdf.py_docs.md#font-loading)

## B

### Brand Colors
**Description**: Standardized color palette for visual consistency
**Context**: Light blue RGB(83,167,219) for circles, gray RGB(112,112,112) for lines
**Links**: [zd_fpdf.py_docs.md#brand-colors](zd_fpdf.py_docs.md#brand-colors)

## C

### cell()
**Description**: FPDF method drawing text in rectangular cell
**Context**: Used for symbol labels, price annotations, and SD values
**Links**: [zd_fpdf.py_docs.md#text-positioning](zd_fpdf.py_docs.md#text-positioning)

### circle()
**Description**: FPDF method drawing circular shape
**Context**: Called with style='F' for filled circles, used for symbols and markers
**Links**: [zd_fpdf.py_docs.md#draw-circle](zd_fpdf.py_docs.md#draw-circle)

### close price marker
**Description**: Small blue circle indicating current price on high-low line
**Context**: Positioned proportionally using mathematical mapping formula
**Links**: [zd_fpdf.py_docs.md#close-position-calculation](zd_fpdf.py_docs.md#close-position-calculation)

### Color Management
**Description**: System for setting stroke, fill, and text colors
**Context**: set_draw_color(), set_fill_color(), set_text_color() methods
**Links**: [zd_fpdf.py_docs.md#color-management](zd_fpdf.py_docs.md#color-management)

### Coordinate System
**Description**: Millimeter-based positioning with origin at top-left
**Context**: X-axis (0-297mm), Y-axis (0-210mm) for A4 landscape
**Links**: [zd_fpdf.py_docs.md#coordinate-system](zd_fpdf.py_docs.md#coordinate-system)

## D

### draw_circle()
**Description**: Custom method drawing filled circle with optional text labels
**Context**: Creates symbol identification circles and close price markers
**Links**: [zd_fpdf.py_docs.md#draw-circle-method](zd_fpdf.py_docs.md#draw-circle-method)

### draw_hilo()
**Description**: Custom method drawing high-low-close price visualization
**Context**: Horizontal line with proportionally-positioned close marker and annotations
**Links**: [zd_fpdf.py_docs.md#draw-hilo-method](zd_fpdf.py_docs.md#draw-hilo-method)

### draw_sd()
**Description**: Custom method displaying normal distribution with SD annotations
**Context**: Embeds distribution.png and overlays 6 text labels (-3σ to +3σ)
**Links**: [zd_fpdf.py_docs.md#draw-sd-method](zd_fpdf.py_docs.md#draw-sd-method)

## F

### FPDF base class
**Description**: fpdf2 library class providing PDF generation functionality
**Context**: Parent class for custom PDF class with extended methods
**Links**: [zd_fpdf.py_docs.md#fpdf2-library-overview](zd_fpdf.py_docs.md#fpdf2-library-overview)

### fpdf2
**Description**: Pure Python PDF generation library
**Context**: Provides base FPDF class and all standard PDF operations
**Links**: [zd_fpdf.py_docs.md#fpdf2-library-overview](zd_fpdf.py_docs.md#fpdf2-library-overview)

## G

### get_string_width()
**Description**: FPDF method calculating text width in millimeters
**Context**: Used for right-aligning text and centering labels
**Links**: [zd_fpdf.py_docs.md#positioning-logic](zd_fpdf.py_docs.md#positioning-logic)

## I

### image()
**Description**: FPDF method embedding PNG/JPG images in PDF
**Context**: Used for distribution.png and chart images
**Links**: [zd_fpdf.py_docs.md#image-embedding](zd_fpdf.py_docs.md#image-embedding)

### __init__()
**Description**: Constructor configuring PDF with landscape orientation and zero margins
**Context**: Calls super().__init__(), add_page(), set_margin(0)
**Links**: [zd_fpdf.py_docs.md#constructor](zd_fpdf.py_docs.md#constructor)

## L

### Landscape Orientation
**Description**: Wide page layout (297mm × 210mm)
**Context**: Set via orientation='L' parameter in super().__init__()
**Links**: [zd_fpdf.py_docs.md#constructor](zd_fpdf.py_docs.md#constructor)

### line()
**Description**: FPDF method drawing straight line between two points
**Context**: Creates horizontal high-low price range line
**Links**: [zd_fpdf.py_docs.md#line-drawing](zd_fpdf.py_docs.md#line-drawing)

## M

### Millimeter Units
**Description**: Default measurement system for PDF coordinates and dimensions
**Context**: All x, y, width, height values in mm (e.g., xpos=105 means 105mm from left)
**Links**: [zd_fpdf.py_docs.md#coordinate-system](zd_fpdf.py_docs.md#coordinate-system)

## N

### Normal Distribution
**Description**: Bell curve image embedded with standard deviation annotations
**Context**: Pre-created static/distribution.png shown via draw_sd() method
**Links**: [zd_fpdf.py_docs.md#image-embedding](zd_fpdf.py_docs.md#image-embedding)

### Number Formatting
**Description**: Thousand separator formatting for price display
**Context**: {:,.0f}.format() produces "4,123" instead of "4123"
**Links**: [zd_fpdf.py_docs.md#number-formatting](zd_fpdf.py_docs.md#number-formatting)

## O

### output()
**Description**: FPDF method saving PDF to file
**Context**: Called in app.py as pdf.output('static/app.pdf')
**Links**: [zd_fpdf.py_docs.md#create-simple-pdf](zd_fpdf.py_docs.md#create-simple-pdf)

## P

### PDF class
**Description**: Custom class extending FPDF with specialized drawing methods
**Context**: Adds draw_circle, draw_hilo, draw_sd for financial visualizations
**Links**: [zd_fpdf.py_docs.md#pdf-class-architecture](zd_fpdf.py_docs.md#pdf-class-architecture)

### Price Annotations
**Description**: Text labels showing high, low, and close price values
**Context**: Positioned around high-low line with thousand separators
**Links**: [zd_fpdf.py_docs.md#price-annotations](zd_fpdf.py_docs.md#price-annotations)

### Proportional Positioning
**Description**: Mathematical mapping of price values to line positions
**Context**: Formula: x = x_start + ((price - low) / (high - low)) × length
**Links**: [zd_fpdf.py_docs.md#mathematical-mapping](zd_fpdf.py_docs.md#mathematical-mapping)

## R

### RGB Color
**Description**: Color specification using Red, Green, Blue values (0-255)
**Context**: Blue (83,167,219), Gray (112,112,112) for brand consistency
**Links**: [zd_fpdf.py_docs.md#color-models-supported](zd_fpdf.py_docs.md#color-models-supported)

## S

### set_draw_color()
**Description**: FPDF method setting color for shapes and lines
**Context**: Used for circle borders and horizontal lines
**Links**: [zd_fpdf.py_docs.md#color-types](zd_fpdf.py_docs.md#color-types)

### set_fill_color()
**Description**: FPDF method setting color for shape interiors
**Context**: Sets blue fill for symbol circles
**Links**: [zd_fpdf.py_docs.md#color-types](zd_fpdf.py_docs.md#color-types)

### set_font()
**Description**: FPDF method configuring font family, style, and size
**Context**: Arial Regular/Bold in various sizes (12pt, 14pt, 16pt)
**Links**: [zd_fpdf.py_docs.md#font-styles](zd_fpdf.py_docs.md#font-styles)

### set_line_width()
**Description**: FPDF method setting stroke width for shapes and lines
**Context**: 1mm width for circles and lines
**Links**: [zd_fpdf.py_docs.md#line-width](zd_fpdf.py_docs.md#line-width)

### set_margin()
**Description**: FPDF method configuring page margins
**Context**: Set to 0 for precise positioning control
**Links**: [zd_fpdf.py_docs.md#remove-margins](zd_fpdf.py_docs.md#remove-margins)

### set_xy()
**Description**: FPDF method positioning cursor at specific coordinates
**Context**: Used before cell() calls to place text precisely
**Links**: [zd_fpdf.py_docs.md#text-positioning](zd_fpdf.py_docs.md#text-positioning)

### Standard Deviation Annotations
**Description**: Six text labels showing ±1σ, ±2σ, ±3σ values
**Context**: Positioned over normal distribution image in draw_sd()
**Links**: [zd_fpdf.py_docs.md#standard-deviation-annotations](zd_fpdf.py_docs.md#standard-deviation-annotations)

### super().__init__()
**Description**: Call to parent class constructor
**Context**: Initializes FPDF with landscape orientation parameter
**Links**: [zd_fpdf.py_docs.md#constructor](zd_fpdf.py_docs.md#constructor)

### Symbol Circle
**Description**: Large blue filled circle with centered symbol text
**Context**: 25mm radius, displays "/MES", "/MNQ", etc.
**Links**: [zd_fpdf.py_docs.md#symbol-text](zd_fpdf.py_docs.md#symbol-text)

## T

### Text Rendering
**Description**: System for displaying formatted text in PDF
**Context**: Combines set_font(), set_xy(), and cell() methods
**Links**: [zd_fpdf.py_docs.md#text-rendering](zd_fpdf.py_docs.md#text-rendering)

### Thousand Separators
**Description**: Comma formatting for large numbers
**Context**: {:,.0f} format string produces "4,123" from 4123
**Links**: [zd_fpdf.py_docs.md#thousand-separators](zd_fpdf.py_docs.md#thousand-separators)

## Z

### zd_fpdf.py
**Description**: PDF generation module in TradingBuddy pipeline
**Context**: Fourth module (zd), creates final report output
**Links**: [zd_fpdf.py_docs.md#file-metadata](zd_fpdf.py_docs.md#file-metadata)

---

**Total Unique Keywords**: 40
**Categories**: FPDF Methods (15), Custom Methods (3), Concepts (8), Formatting (5), Visual Elements (5), Configuration (4)

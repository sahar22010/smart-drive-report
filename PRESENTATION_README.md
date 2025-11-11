# PowerPoint Presentation Generator - Riot Control Company Readiness

This Python script converts the VBA PowerPoint macro to Python, creating professional presentations with doughnut charts showing readiness percentages for riot control companies.

## Features

✅ **5 Slides** - One for each riot control company  
✅ **Arabic Text Support** - Proper RTL (Right-to-Left) text rendering  
✅ **Doughnut Charts** - Visual representation with 7 categories per company  
✅ **Military Color Scheme** - Olive, sand, green, yellow, charcoal, and red colors  
✅ **Performance Badges** - Top-1, Gap-1, and Action items displayed at the bottom  
✅ **Professional Layout** - Clean, modern design suitable for military presentations  

## Categories Tracked

1. **السائق** (Driver)
2. **المشغّل** (Operator)
3. **الرامي** (Shooter)
4. **العربة** (Vehicle)
5. **السلاح** (Weapon)
6. **الاتصالات** (Communications)
7. **النظام** (System)

## Installation

```bash
# Install required packages
pip install python-pptx arabic-reshaper python-bidi Pillow matplotlib numpy
```

Or use the requirements file:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Simply run the script:

```bash
python3 create_presentation.py
```

This will generate a file named `riot_control_readiness.pptx` in the current directory.

### Customizing Data

To modify the data for each company, edit the `company_data` array in the script:

```python
company_data = [
    [13.49, 11.11, 12.28, 11.3, 10.11, 11.3, 8.3],  # Company 1
    [12.5, 13.2, 11.8, 10.5, 12.1, 11.9, 9.5],      # Company 2
    [14.1, 10.8, 13.5, 12.2, 11.5, 10.7, 8.9],      # Company 3
    [11.9, 12.4, 11.2, 13.1, 10.8, 12.5, 9.2],      # Company 4
    [13.2, 11.5, 12.9, 11.7, 11.9, 10.9, 8.7]       # Company 5
]
```

Each inner array contains 7 values corresponding to the 7 categories (Driver, Operator, Shooter, Vehicle, Weapon, Communications, System).

### Customizing Colors

To change the military color scheme, modify the `colors` array:

```python
colors = [
    (90/255, 70/255, 50/255),      # Olive
    (138/255, 122/255, 92/255),    # Sand
    (194/255, 176/255, 141/255),   # Light sand
    (46/255, 125/255, 50/255),     # Green
    (249/255, 168/255, 37/255),    # Yellow
    (30/255, 30/255, 30/255),      # Charcoal
    (179/255, 58/255, 58/255)      # Red
]
```

### Customizing Titles

To change the slide titles, modify the `titles` array:

```python
titles = [
    "نسبة جاهزية سرية مكافحة الشغب الأولى",
    "نسبة جاهزية سرية مكافحة الشغب الثانية",
    "نسبة جاهزية سرية مكافحة الشغب الثالثة",
    "نسبة جاهزية سرية مكافحة الشغب الرابعة",
    "نسبة جاهزية سرية مكافحة الشغب الخامسة"
]
```

## Output

The script generates a PowerPoint presentation with:

- **Slide 1-5**: Each slide contains:
  - Arabic title centered at the top
  - Doughnut chart showing the 7 category percentages
  - Three badges at the bottom:
    - **Top-1** (Green): Highest performing category
    - **Gap-1** (Red): Lowest performing category
    - **Action** (Orange): 30-day action plan

## Technical Details

### Libraries Used

- **python-pptx**: PowerPoint file generation
- **matplotlib**: Chart creation
- **arabic-reshaper**: Arabic text reshaping for proper display
- **python-bidi**: Bidirectional text support (RTL)
- **Pillow**: Image processing
- **numpy**: Numerical operations

### Chart Specifications

- **Type**: Doughnut chart (pie chart with hole)
- **Hole Size**: 35% of chart radius
- **Labels**: Arabic text with proper RTL rendering
- **Percentages**: Displayed with 2 decimal places
- **Colors**: Military-themed color palette

### Slide Dimensions

- **Width**: 10 inches
- **Height**: 7.5 inches
- **Layout**: Custom blank layout with positioned elements

## Comparison with VBA Version

| Feature | VBA Version | Python Version |
|---------|-------------|----------------|
| Platform | Windows/PowerPoint | Cross-platform |
| Dependencies | Microsoft Office | Python libraries |
| 3D Effects | Native 3D support | 2D charts (can be enhanced) |
| Arabic Support | Built-in | arabic-reshaper + bidi |
| Automation | Requires PowerPoint | Standalone script |
| Customization | VBA code | Python code |

## Troubleshooting

### Arabic Text Not Displaying Correctly

Make sure you have installed both `arabic-reshaper` and `python-bidi`:

```bash
pip install arabic-reshaper python-bidi
```

### Charts Not Appearing

Ensure matplotlib is installed and working:

```bash
pip install matplotlib
python3 -c "import matplotlib.pyplot as plt; print('OK')"
```

### Font Issues

The script uses DejaVu Sans font. If you encounter font issues, you can modify the font family in the script:

```python
matplotlib.rcParams['font.family'] = 'Arial'  # or another font
```

## Future Enhancements

- [ ] Add 3D chart effects similar to VBA version
- [ ] Support for custom action text per company
- [ ] Export to PDF format
- [ ] Interactive web dashboard
- [ ] Automated data import from Excel/CSV
- [ ] Comparison charts across companies
- [ ] Historical trend analysis

## License

This script is provided as-is for military and organizational use.

## Author

Converted from VBA to Python for cross-platform compatibility and automation.

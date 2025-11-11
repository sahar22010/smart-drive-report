# 📊 PowerPoint Presentation Generator - VBA to Python Conversion

> **Convert VBA PowerPoint macros to Python for cross-platform automation**

This project successfully converts a VBA PowerPoint macro to Python, enabling automated generation of professional presentations with doughnut charts showing riot control company readiness percentages.

## 🎯 Features

- ✅ **5 Slides** with Arabic titles and RTL text support
- ✅ **Doughnut Charts** with 7 categories per company
- ✅ **Military Color Scheme** (olive, sand, green, yellow, charcoal, red)
- ✅ **Performance Badges** (Top-1, Gap-1, Action items)
- ✅ **CSV Import** for easy data management
- ✅ **Cross-Platform** (Windows, macOS, Linux)
- ✅ **No Office Required** - generates .pptx files directly

## 📁 Project Files

### Core Scripts
- **`create_presentation.py`** - Main presentation generator with hardcoded data
- **`create_from_csv.py`** - Generate presentations from CSV files
- **`example_custom_data.py`** - Examples showing different customization methods

### Data Files
- **`data_template.csv`** - CSV template for your data

### Documentation
- **`QUICK_START.md`** - Get started in 3 steps
- **`PRESENTATION_README.md`** - Comprehensive documentation
- **`CONVERSION_SUMMARY.md`** - Detailed conversion information
- **`README_POWERPOINT.md`** - This file

### Generated Output
- **`riot_control_readiness.pptx`** - Main presentation (5 slides)
- **`presentation_from_csv.pptx`** - CSV-generated presentation
- **`example_*.pptx`** - Example presentations

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install python-pptx arabic-reshaper python-bidi Pillow matplotlib numpy
```

### 2. Choose Your Method

#### Method A: Use Hardcoded Data

```bash
python3 create_presentation.py
```

#### Method B: Use CSV Data (Recommended)

1. Edit `data_template.csv` with your data
2. Run:
```bash
python3 create_from_csv.py data_template.csv
```

#### Method C: See Examples

```bash
python3 example_custom_data.py
```

### 3. Open Your Presentation

```bash
# The .pptx file will be in the current directory
open riot_control_readiness.pptx  # macOS
xdg-open riot_control_readiness.pptx  # Linux
start riot_control_readiness.pptx  # Windows
```

## 📊 Data Format

### CSV Format

```csv
Company,السائق,المشغّل,الرامي,العربة,السلاح,الاتصالات,النظام
السرية الأولى,13.49,11.11,12.28,11.3,10.11,11.3,8.3
السرية الثانية,12.5,13.2,11.8,10.5,12.1,11.9,9.5
```

### Categories

1. **السائق** (Driver)
2. **المشغّل** (Operator)
3. **الرامي** (Shooter)
4. **العربة** (Vehicle)
5. **السلاح** (Weapon)
6. **الاتصالات** (Communications)
7. **النظام** (System)

## 🎨 Customization

### Change Colors

Edit the `colors` array in the script:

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

### Change Titles

Edit the `titles` array:

```python
titles = [
    "نسبة جاهزية سرية مكافحة الشغب الأولى",
    "نسبة جاهزية سرية مكافحة الشغب الثانية",
    # Add more titles...
]
```

### Change Action Text

```python
action_text = "Action 30 يوم: دعم قطع غيار النظام + تدريب SOP"
```

## 📖 Usage Examples

### Example 1: Basic Usage

```bash
python3 create_presentation.py
# Output: riot_control_readiness.pptx
```

### Example 2: From CSV

```bash
python3 create_from_csv.py data_template.csv my_presentation.pptx
# Output: my_presentation.pptx
```

### Example 3: Custom CSV

```bash
# Create your own CSV file
cat > my_data.csv << EOF
Company,السائق,المشغّل,الرامي,العربة,السلاح,الاتصالات,النظام
الوحدة الأولى,15.2,13.8,14.5,12.9,13.1,14.2,10.8
الوحدة الثانية,16.1,14.5,15.2,13.7,14.3,15.1,11.5
EOF

python3 create_from_csv.py my_data.csv
# Output: presentation_from_csv.pptx
```

### Example 4: Programmatic Usage

```python
from create_from_csv import create_presentation_from_csv

# Generate presentation from CSV
create_presentation_from_csv(
    csv_file="data_template.csv",
    output_file="custom_output.pptx"
)
```

## 🔧 Advanced Usage

### Import as Module

```python
from create_presentation import create_custom_presentation

titles = ["عنوان 1", "عنوان 2"]
labels = ["السائق", "المشغّل", "الرامي", "العربة", "السلاح", "الاتصالات", "النظام"]
data = [
    [13.49, 11.11, 12.28, 11.3, 10.11, 11.3, 8.3],
    [12.5, 13.2, 11.8, 10.5, 12.1, 11.9, 9.5]
]
colors = [(0.35, 0.27, 0.20), (0.54, 0.48, 0.36), ...]

create_custom_presentation(data, titles, labels, colors, "output.pptx")
```

### Batch Processing

```python
import glob
import os

# Process all CSV files in a directory
for csv_file in glob.glob("data/*.csv"):
    output_name = os.path.basename(csv_file).replace('.csv', '.pptx')
    create_presentation_from_csv(csv_file, output_name)
```

## 📊 Output Specifications

### Slide Layout
- **Dimensions**: 10" × 7.5"
- **Title**: Centered, 32pt, bold, navy blue (#003366)
- **Chart**: 7" wide, centered
- **Badges**: 3 rounded rectangles at bottom

### Chart Specifications
- **Type**: Doughnut chart (35% hole)
- **Size**: 8" × 8" at 150 DPI
- **Labels**: Arabic with RTL rendering
- **Percentages**: 2 decimal places

### Badge Colors
- **Top-1**: Green (#2E7D32) - Highest performer
- **Gap-1**: Red (#B33A3A) - Lowest performer
- **Action**: Orange (#F9A825) - Action item

## 🆚 VBA vs Python Comparison

| Feature | VBA | Python |
|---------|-----|--------|
| Platform | Windows only | Cross-platform |
| Dependencies | Microsoft Office | Python + libraries |
| Automation | Limited | Excellent |
| Data Sources | Manual/Excel | CSV, DB, API, etc. |
| Version Control | Difficult | Easy (Git) |
| Scalability | Limited | Excellent |
| Cost | Office license | Free (open source) |

## 🐛 Troubleshooting

### Issue: Module not found

```bash
# Install missing dependencies
pip install python-pptx arabic-reshaper python-bidi Pillow matplotlib numpy
```

### Issue: Arabic text displays incorrectly

```bash
# Ensure Arabic support libraries are installed
pip install arabic-reshaper python-bidi
```

### Issue: Charts not appearing

```bash
# Verify matplotlib installation
python3 -c "import matplotlib; print('OK')"
pip install matplotlib
```

### Issue: CSV file not found

```bash
# Check file path
ls -la data_template.csv

# Use absolute path
python3 create_from_csv.py /full/path/to/data.csv
```

## 📚 Documentation

- **Quick Start**: See `QUICK_START.md`
- **Full Documentation**: See `PRESENTATION_README.md`
- **Conversion Details**: See `CONVERSION_SUMMARY.md`

## 🎓 Learning Resources

### Python-PPTX
- [Official Documentation](https://python-pptx.readthedocs.io/)
- [GitHub Repository](https://github.com/scanny/python-pptx)

### Matplotlib
- [Official Documentation](https://matplotlib.org/)
- [Gallery](https://matplotlib.org/stable/gallery/index.html)

### Arabic Text Processing
- [arabic-reshaper](https://github.com/mpcabd/python-arabic-reshaper)
- [python-bidi](https://github.com/MeirKriheli/python-bidi)

## 🚀 Next Steps

1. ✅ Install dependencies
2. ✅ Run basic example
3. ✅ Test with your own data
4. 📝 Customize colors and styling
5. 🔄 Set up automation
6. 📊 Integrate with data sources

## 💡 Use Cases

### 1. Regular Reporting
```bash
# Set up cron job for weekly reports
0 9 * * 1 cd /path/to/project && python3 create_from_csv.py weekly_data.csv
```

### 2. Database Integration
```python
import psycopg2
import csv

# Fetch data from database
conn = psycopg2.connect("dbname=mydb user=myuser")
cur = conn.execute("SELECT * FROM readiness_data")

# Write to CSV
with open('db_data.csv', 'w') as f:
    writer = csv.writer(f)
    writer.writerow([desc[0] for desc in cur.description])
    writer.writerows(cur.fetchall())

# Generate presentation
create_presentation_from_csv('db_data.csv', 'db_report.pptx')
```

### 3. API Integration
```python
import requests
import json

# Fetch data from API
response = requests.get('https://api.example.com/readiness')
data = response.json()

# Convert to CSV format
# ... (conversion logic)

# Generate presentation
create_presentation_from_csv('api_data.csv', 'api_report.pptx')
```

## 🤝 Contributing

Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## 📄 License

This project is provided as-is for military and organizational use.

## 👤 Author

Converted from VBA to Python for cross-platform compatibility and automation.

## 🙏 Acknowledgments

- Original VBA macro author
- python-pptx library maintainers
- matplotlib community
- Arabic text processing library authors

---

## 📞 Support

For questions or issues:
1. Check the documentation files
2. Review the example scripts
3. Examine the source code
4. Test with the provided templates

---

**Last Updated**: November 11, 2025  
**Python Version**: 3.9+  
**Status**: ✅ Production Ready

---

## Quick Command Reference

```bash
# Install dependencies
pip install -r requirements.txt

# Generate from hardcoded data
python3 create_presentation.py

# Generate from CSV
python3 create_from_csv.py data_template.csv

# Run examples
python3 example_custom_data.py

# Check installation
python3 -c "import pptx, matplotlib, arabic_reshaper; print('✅ OK')"

# List generated files
ls -lh *.pptx
```

---

**🎉 Ready to create amazing presentations!**

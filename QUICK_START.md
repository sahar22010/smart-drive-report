# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies

```bash
pip install python-pptx arabic-reshaper python-bidi Pillow matplotlib numpy
```

Or use the requirements file:

```bash
pip install -r requirements.txt
```

### Step 2: Run the Script

```bash
python3 create_presentation.py
```

### Step 3: Open the Presentation

```bash
# The file will be created in the current directory
open riot_control_readiness.pptx  # macOS
xdg-open riot_control_readiness.pptx  # Linux
start riot_control_readiness.pptx  # Windows
```

---

## 📝 Customize Your Data

### Edit the Data in `create_presentation.py`

Find this section in the script:

```python
company_data = [
    [13.49, 11.11, 12.28, 11.3, 10.11, 11.3, 8.3],  # Company 1
    [12.5, 13.2, 11.8, 10.5, 12.1, 11.9, 9.5],      # Company 2
    [14.1, 10.8, 13.5, 12.2, 11.5, 10.7, 8.9],      # Company 3
    [11.9, 12.4, 11.2, 13.1, 10.8, 12.5, 9.2],      # Company 4
    [13.2, 11.5, 12.9, 11.7, 11.9, 10.9, 8.7]       # Company 5
]
```

Replace the numbers with your own data. Each row represents one company, and each column represents:

1. السائق (Driver)
2. المشغّل (Operator)
3. الرامي (Shooter)
4. العربة (Vehicle)
5. السلاح (Weapon)
6. الاتصالات (Communications)
7. النظام (System)

---

## 🎨 Change Colors

Find the `colors` array:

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

Change the RGB values (0-255 range, divided by 255).

---

## 📊 Run Examples

See different customization options:

```bash
python3 example_custom_data.py
```

This will generate 3 example presentations:
- `example_1_original.pptx` - Original VBA data
- `example_2_custom.pptx` - Custom values and colors
- `example_3_structured.pptx` - Data from structured format

---

## 🔧 Common Customizations

### Change Number of Companies

```python
# Add or remove companies from the data array
company_data = [
    [13.49, 11.11, 12.28, 11.3, 10.11, 11.3, 8.3],  # Company 1
    [12.5, 13.2, 11.8, 10.5, 12.1, 11.9, 9.5],      # Company 2
    # Add more companies here...
]

# Add or remove titles
titles = [
    "نسبة جاهزية سرية مكافحة الشغب الأولى",
    "نسبة جاهزية سرية مكافحة الشغب الثانية",
    # Add more titles here...
]
```

### Change Category Labels

```python
labels = [
    "السائق",      # Driver
    "المشغّل",     # Operator
    "الرامي",      # Shooter
    "العربة",      # Vehicle
    "السلاح",      # Weapon
    "الاتصالات",   # Communications
    "النظام"       # System
]
```

### Change Action Text

Find this line in the script:

```python
action_text = "Action 30 يوم: دعم قطع غيار النظام + تدريب SOP"
```

Replace with your own action text.

---

## 📁 File Structure

```
/vercel/sandbox/
├── create_presentation.py          # Main script
├── example_custom_data.py          # Examples
├── requirements.txt                # Dependencies
├── PRESENTATION_README.md          # Full documentation
├── QUICK_START.md                  # This file
├── CONVERSION_SUMMARY.md           # Conversion details
└── riot_control_readiness.pptx     # Generated output
```

---

## ❓ Troubleshooting

### Problem: "No module named 'matplotlib'"

**Solution:**
```bash
pip install matplotlib
```

### Problem: "No module named 'arabic_reshaper'"

**Solution:**
```bash
pip install arabic-reshaper python-bidi
```

### Problem: Arabic text displays incorrectly

**Solution:**
1. Ensure `arabic-reshaper` and `python-bidi` are installed
2. Check that your system has Arabic fonts installed
3. Try using a different font in the script

### Problem: Charts not appearing

**Solution:**
1. Verify matplotlib is installed: `python3 -c "import matplotlib; print('OK')"`
2. Check that Pillow is installed: `pip install Pillow`
3. Ensure you have write permissions in the current directory

---

## 📚 Learn More

- **Full Documentation**: See `PRESENTATION_README.md`
- **Conversion Details**: See `CONVERSION_SUMMARY.md`
- **Examples**: Run `python3 example_custom_data.py`

---

## 🎯 Quick Reference

### Generate Presentation
```bash
python3 create_presentation.py
```

### Install All Dependencies
```bash
pip install -r requirements.txt
```

### Run All Examples
```bash
python3 example_custom_data.py
```

### Check Installation
```bash
python3 -c "import pptx, matplotlib, arabic_reshaper; print('✅ All dependencies installed')"
```

---

## 💡 Tips

1. **Backup your data**: Keep a copy of your original data before modifying
2. **Test with small datasets**: Start with 1-2 companies before generating all slides
3. **Use version control**: Track changes to your data and scripts with Git
4. **Automate**: Set up cron jobs or scheduled tasks for regular report generation
5. **Validate data**: Ensure percentages are reasonable (typically 0-100%)

---

## 🚀 Next Steps

1. ✅ Install dependencies
2. ✅ Run the basic script
3. ✅ Open and verify the output
4. 📝 Customize with your own data
5. 🎨 Adjust colors and styling
6. 🔄 Set up automation (optional)
7. 📊 Integrate with your data sources (optional)

---

**Need Help?** Check the full documentation in `PRESENTATION_README.md`

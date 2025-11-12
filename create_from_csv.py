#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Create PowerPoint Presentation from CSV Data

This script reads data from a CSV file and generates a PowerPoint presentation.
CSV format:
    Company,السائق,المشغّل,الرامي,العربة,السلاح,الاتصالات,النظام
    السرية الأولى,13.49,11.11,12.28,11.3,10.11,11.3,8.3
    ...
"""

import csv
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import matplotlib.pyplot as plt
import matplotlib
import numpy as np
from io import BytesIO
import arabic_reshaper
from bidi.algorithm import get_display

# Configure matplotlib for Arabic text support
matplotlib.rcParams['font.family'] = 'DejaVu Sans'

def reshape_arabic(text):
    """Reshape Arabic text for proper display"""
    reshaped_text = arabic_reshaper.reshape(text)
    bidi_text = get_display(reshaped_text)
    return bidi_text

def create_doughnut_chart(values, labels, colors, title):
    """Create a doughnut chart with military colors"""
    fig, ax = plt.subplots(figsize=(8, 8), facecolor='white')
    
    # Reshape Arabic labels
    display_labels = [reshape_arabic(label) for label in labels]
    
    # Create doughnut chart
    wedges, texts, autotexts = ax.pie(
        values,
        labels=display_labels,
        colors=colors,
        autopct='%1.2f%%',
        startangle=90,
        pctdistance=0.85,
        wedgeprops=dict(width=0.35, edgecolor='white', linewidth=2)
    )
    
    # Style the percentage text
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(12)
        autotext.set_weight('bold')
    
    # Style the labels
    for text in texts:
        text.set_fontsize(14)
        text.set_weight('bold')
    
    ax.axis('equal')
    
    # Save to BytesIO
    img_stream = BytesIO()
    plt.tight_layout()
    plt.savefig(img_stream, format='png', dpi=150, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    img_stream.seek(0)
    
    return img_stream

def add_rounded_rectangle_text(slide, left, top, width, height, text, bg_color):
    """Add a rounded rectangle text box to the slide"""
    shape = slide.shapes.add_shape(
        1,  # msoShapeRoundedRectangle
        Inches(left),
        Inches(top),
        Inches(width),
        Inches(height)
    )
    
    fill = shape.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(*bg_color)
    
    text_frame = shape.text_frame
    text_frame.text = text
    text_frame.word_wrap = True
    
    paragraph = text_frame.paragraphs[0]
    paragraph.alignment = PP_ALIGN.CENTER
    paragraph.font.size = Pt(14)
    paragraph.font.bold = True
    paragraph.font.color.rgb = RGBColor(255, 255, 255)
    
    line = shape.line
    line.fill.background()
    
    return shape

def load_data_from_csv(csv_file):
    """
    Load company data from CSV file
    
    Args:
        csv_file: Path to CSV file
    
    Returns:
        tuple: (company_names, labels, data)
    """
    company_names = []
    data = []
    labels = []
    
    try:
        with open(csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            # Get labels from header (skip 'Company' column)
            labels = [col for col in reader.fieldnames if col != 'Company']
            
            # Read data rows
            for row in reader:
                company_names.append(row['Company'])
                row_data = [float(row[label]) for label in labels]
                data.append(row_data)
        
        print(f"✅ Loaded data for {len(company_names)} companies")
        print(f"📊 Categories: {', '.join(labels)}")
        
        return company_names, labels, data
    
    except FileNotFoundError:
        print(f"❌ Error: File '{csv_file}' not found")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error reading CSV: {str(e)}")
        sys.exit(1)

def create_presentation_from_csv(csv_file, output_file="presentation_from_csv.pptx"):
    """
    Create PowerPoint presentation from CSV data
    
    Args:
        csv_file: Path to CSV file
        output_file: Output PowerPoint filename
    """
    # Load data from CSV
    company_names, labels, company_data = load_data_from_csv(csv_file)
    
    # Create presentation
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Military colors (RGB tuples)
    colors = [
        (90/255, 70/255, 50/255),      # Olive
        (138/255, 122/255, 92/255),    # Sand
        (194/255, 176/255, 141/255),   # Light sand
        (46/255, 125/255, 50/255),     # Green
        (249/255, 168/255, 37/255),    # Yellow
        (30/255, 30/255, 30/255),      # Charcoal
        (179/255, 58/255, 58/255)      # Red
    ]
    
    # Create slides
    for i, (company_name, values) in enumerate(zip(company_names, company_data)):
        # Add blank slide
        slide_layout = prs.slide_layouts[6]  # Blank layout
        slide = prs.slides.add_slide(slide_layout)
        
        # Create title with company name
        title_text = f"نسبة جاهزية {company_name}"
        
        # Add title
        title_box = slide.shapes.add_textbox(
            Inches(0.5),
            Inches(0.3),
            Inches(9),
            Inches(0.8)
        )
        text_frame = title_box.text_frame
        text_frame.text = reshape_arabic(title_text)
        
        # Format title
        paragraph = text_frame.paragraphs[0]
        paragraph.alignment = PP_ALIGN.CENTER
        paragraph.font.size = Pt(32)
        paragraph.font.bold = True
        paragraph.font.color.rgb = RGBColor(0, 51, 102)
        
        # Create and add doughnut chart
        chart_img = create_doughnut_chart(values, labels, colors, title_text)
        
        # Add chart image to slide
        left = Inches(1.5)
        top = Inches(1.5)
        pic = slide.shapes.add_picture(chart_img, left, top, width=Inches(7))
        
        # Calculate statistics for badges
        max_val = max(values)
        min_val = min(values)
        max_idx = values.index(max_val)
        min_idx = values.index(min_val)
        
        # Add badges at the bottom
        if sum(values) > 0:
            # Top-1 badge (highest performer)
            top1_text = f"Top-1: {labels[max_idx]} {max_val:.2f}%"
            add_rounded_rectangle_text(
                slide, 0.5, 6.3, 2.8, 0.6,
                reshape_arabic(top1_text),
                (46, 125, 50)  # Green
            )
            
            # Gap-1 badge (lowest performer)
            gap1_text = f"Gap-1: {labels[min_idx]} {min_val:.2f}%"
            add_rounded_rectangle_text(
                slide, 3.5, 6.3, 2.8, 0.6,
                reshape_arabic(gap1_text),
                (179, 58, 58)  # Red
            )
            
            # Action badge
            action_text = "Action 30 يوم: دعم قطع غيار النظام + تدريب SOP"
            add_rounded_rectangle_text(
                slide, 6.5, 6.3, 3.2, 0.6,
                reshape_arabic(action_text),
                (249, 168, 37)  # Yellow/Orange
            )
    
    # Save presentation
    prs.save(output_file)
    print(f"✅ Presentation created successfully: {output_file}")
    print(f"📊 Generated {len(prs.slides)} slides")
    
    return output_file

def main():
    """Main function"""
    # Check command line arguments
    if len(sys.argv) > 1:
        csv_file = sys.argv[1]
    else:
        csv_file = "data_template.csv"
    
    # Check if output filename is provided
    if len(sys.argv) > 2:
        output_file = sys.argv[2]
    else:
        output_file = "presentation_from_csv.pptx"
    
    print("=" * 60)
    print("PowerPoint Presentation Generator from CSV")
    print("=" * 60)
    print(f"📁 Input CSV: {csv_file}")
    print(f"📄 Output PPTX: {output_file}")
    print()
    
    # Create presentation
    create_presentation_from_csv(csv_file, output_file)
    
    print()
    print("=" * 60)
    print("✅ Done!")
    print("=" * 60)

if __name__ == "__main__":
    main()

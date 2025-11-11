#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Example: How to customize the presentation data

This example shows how to:
1. Load data from a CSV file
2. Customize colors and titles
3. Generate the presentation with your own data
"""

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

def create_custom_presentation(company_data, titles, labels, colors, output_file="custom_presentation.pptx"):
    """
    Create a custom presentation with your own data
    
    Args:
        company_data: List of lists containing percentage data for each company
        titles: List of slide titles (Arabic)
        labels: List of category labels (Arabic)
        colors: List of RGB color tuples for the chart
        output_file: Output filename
    """
    # Create presentation
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Create slides
    for i, (data, title) in enumerate(zip(company_data, titles)):
        # Add blank slide
        slide_layout = prs.slide_layouts[6]  # Blank layout
        slide = prs.slides.add_slide(slide_layout)
        
        # Add title
        title_box = slide.shapes.add_textbox(
            Inches(0.5),
            Inches(0.3),
            Inches(9),
            Inches(0.8)
        )
        text_frame = title_box.text_frame
        text_frame.text = reshape_arabic(title)
        
        paragraph = text_frame.paragraphs[0]
        paragraph.alignment = PP_ALIGN.CENTER
        paragraph.font.size = Pt(32)
        paragraph.font.bold = True
        paragraph.font.color.rgb = RGBColor(0, 51, 102)
        
        # Create and add doughnut chart
        chart_img = create_doughnut_chart(data, labels, colors, title)
        
        left = Inches(1.5)
        top = Inches(1.5)
        pic = slide.shapes.add_picture(chart_img, left, top, width=Inches(7))
        
        # Calculate statistics for badges
        max_val = max(data)
        min_val = min(data)
        max_idx = data.index(max_val)
        min_idx = data.index(min_val)
        
        # Add badges at the bottom
        if sum(data) > 0:
            # Top-1 badge
            top1_text = f"Top-1: {labels[max_idx]} {max_val:.2f}%"
            add_rounded_rectangle_text(
                slide, 0.5, 6.3, 2.8, 0.6,
                reshape_arabic(top1_text),
                (46, 125, 50)  # Green
            )
            
            # Gap-1 badge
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
    print(f"✅ Custom presentation created: {output_file}")
    print(f"📊 Generated {len(prs.slides)} slides")
    
    return output_file


# ============================================================================
# EXAMPLE 1: Using the original data
# ============================================================================
def example_1_original_data():
    """Example 1: Create presentation with original VBA data"""
    
    titles = [
        "نسبة جاهزية سرية مكافحة الشغب الأولى",
        "نسبة جاهزية سرية مكافحة الشغب الثانية",
        "نسبة جاهزية سرية مكافحة الشغب الثالثة",
        "نسبة جاهزية سرية مكافحة الشغب الرابعة",
        "نسبة جاهزية سرية مكافحة الشغب الخامسة"
    ]
    
    labels = [
        "السائق",      # Driver
        "المشغّل",     # Operator
        "الرامي",      # Shooter
        "العربة",      # Vehicle
        "السلاح",      # Weapon
        "الاتصالات",   # Communications
        "النظام"       # System
    ]
    
    company_data = [
        [13.49, 11.11, 12.28, 11.3, 10.11, 11.3, 8.3],  # Company 1
        [12.5, 13.2, 11.8, 10.5, 12.1, 11.9, 9.5],      # Company 2
        [14.1, 10.8, 13.5, 12.2, 11.5, 10.7, 8.9],      # Company 3
        [11.9, 12.4, 11.2, 13.1, 10.8, 12.5, 9.2],      # Company 4
        [13.2, 11.5, 12.9, 11.7, 11.9, 10.9, 8.7]       # Company 5
    ]
    
    colors = [
        (90/255, 70/255, 50/255),      # Olive
        (138/255, 122/255, 92/255),    # Sand
        (194/255, 176/255, 141/255),   # Light sand
        (46/255, 125/255, 50/255),     # Green
        (249/255, 168/255, 37/255),    # Yellow
        (30/255, 30/255, 30/255),      # Charcoal
        (179/255, 58/255, 58/255)      # Red
    ]
    
    create_custom_presentation(
        company_data, 
        titles, 
        labels, 
        colors, 
        "example_1_original.pptx"
    )


# ============================================================================
# EXAMPLE 2: Custom data with different values
# ============================================================================
def example_2_custom_values():
    """Example 2: Create presentation with custom values"""
    
    titles = [
        "تقرير الجاهزية - الوحدة الأولى",
        "تقرير الجاهزية - الوحدة الثانية",
        "تقرير الجاهزية - الوحدة الثالثة"
    ]
    
    labels = [
        "السائق",
        "المشغّل",
        "الرامي",
        "العربة",
        "السلاح",
        "الاتصالات",
        "النظام"
    ]
    
    # Custom data - higher readiness percentages
    company_data = [
        [18.5, 16.2, 17.8, 15.5, 14.2, 16.9, 12.5],  # Unit 1
        [17.2, 15.8, 16.5, 14.8, 15.1, 15.7, 11.9],  # Unit 2
        [19.1, 17.5, 18.2, 16.3, 15.8, 17.2, 13.1]   # Unit 3
    ]
    
    # Different color scheme - more vibrant
    colors = [
        (0.2, 0.4, 0.6),   # Blue
        (0.8, 0.3, 0.3),   # Red
        (0.3, 0.7, 0.3),   # Green
        (0.9, 0.6, 0.1),   # Orange
        (0.6, 0.3, 0.7),   # Purple
        (0.3, 0.5, 0.5),   # Teal
        (0.7, 0.5, 0.3)    # Brown
    ]
    
    create_custom_presentation(
        company_data, 
        titles, 
        labels, 
        colors, 
        "example_2_custom.pptx"
    )


# ============================================================================
# EXAMPLE 3: Load data from Python lists (simulating CSV import)
# ============================================================================
def example_3_from_data_structure():
    """Example 3: Load data from a structured format"""
    
    # Simulate data that might come from a database or CSV
    raw_data = {
        "companies": [
            {
                "name": "السرية الأولى - القطاع الشمالي",
                "metrics": {
                    "السائق": 15.2,
                    "المشغّل": 13.8,
                    "الرامي": 14.5,
                    "العربة": 12.9,
                    "السلاح": 13.1,
                    "الاتصالات": 14.2,
                    "النظام": 10.8
                }
            },
            {
                "name": "السرية الثانية - القطاع الجنوبي",
                "metrics": {
                    "السائق": 16.1,
                    "المشغّل": 14.5,
                    "الرامي": 15.2,
                    "العربة": 13.7,
                    "السلاح": 14.3,
                    "الاتصالات": 15.1,
                    "النظام": 11.5
                }
            }
        ]
    }
    
    # Extract data
    titles = [company["name"] for company in raw_data["companies"]]
    labels = list(raw_data["companies"][0]["metrics"].keys())
    company_data = [
        list(company["metrics"].values()) 
        for company in raw_data["companies"]
    ]
    
    colors = [
        (90/255, 70/255, 50/255),
        (138/255, 122/255, 92/255),
        (194/255, 176/255, 141/255),
        (46/255, 125/255, 50/255),
        (249/255, 168/255, 37/255),
        (30/255, 30/255, 30/255),
        (179/255, 58/255, 58/255)
    ]
    
    create_custom_presentation(
        company_data, 
        titles, 
        labels, 
        colors, 
        "example_3_structured.pptx"
    )


# ============================================================================
# Main execution
# ============================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("PowerPoint Presentation Generator - Examples")
    print("=" * 60)
    print()
    
    print("Running Example 1: Original VBA data...")
    example_1_original_data()
    print()
    
    print("Running Example 2: Custom values with different colors...")
    example_2_custom_values()
    print()
    
    print("Running Example 3: Data from structured format...")
    example_3_from_data_structure()
    print()
    
    print("=" * 60)
    print("✅ All examples completed successfully!")
    print("=" * 60)
    print()
    print("Generated files:")
    print("  - example_1_original.pptx")
    print("  - example_2_custom.pptx")
    print("  - example_3_structured.pptx")

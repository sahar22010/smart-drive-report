#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PowerPoint Presentation Generator for Riot Control Company Readiness
Converts VBA macro to Python using python-pptx and matplotlib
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
    """
    Create a doughnut chart with military colors
    
    Args:
        values: List of percentage values
        labels: List of category labels
        colors: List of RGB color tuples
        title: Chart title
    
    Returns:
        BytesIO object containing the chart image
    """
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
    
    # Equal aspect ratio ensures circular shape
    ax.axis('equal')
    
    # Save to BytesIO
    img_stream = BytesIO()
    plt.tight_layout()
    plt.savefig(img_stream, format='png', dpi=150, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    img_stream.seek(0)
    
    return img_stream

def add_rounded_rectangle_text(slide, left, top, width, height, text, bg_color):
    """
    Add a rounded rectangle text box to the slide
    
    Args:
        slide: PowerPoint slide object
        left, top, width, height: Position and size in inches
        text: Text content
        bg_color: Background RGB color tuple
    """
    shape = slide.shapes.add_shape(
        1,  # msoShapeRoundedRectangle
        Inches(left),
        Inches(top),
        Inches(width),
        Inches(height)
    )
    
    # Set fill color
    fill = shape.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(*bg_color)
    
    # Set text
    text_frame = shape.text_frame
    text_frame.text = text
    text_frame.word_wrap = True
    
    # Format text
    paragraph = text_frame.paragraphs[0]
    paragraph.alignment = PP_ALIGN.CENTER
    paragraph.font.size = Pt(14)
    paragraph.font.bold = True
    paragraph.font.color.rgb = RGBColor(255, 255, 255)
    
    # Remove border
    line = shape.line
    line.fill.background()
    
    return shape

def create_presentation():
    """
    Main function to create the PowerPoint presentation
    """
    # Create presentation
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide titles (Arabic)
    titles = [
        "نسبة جاهزية سرية مكافحة الشغب الأولى",
        "نسبة جاهزية سرية مكافحة الشغب الثانية",
        "نسبة جاهزية سرية مكافحة الشغب الثالثة",
        "نسبة جاهزية سرية مكافحة الشغب الرابعة",
        "نسبة جاهزية سرية مكافحة الشغب الخامسة"
    ]
    
    # Category labels (Arabic)
    labels = [
        "السائق",      # Driver
        "المشغّل",     # Operator
        "الرامي",      # Shooter
        "العربة",      # Vehicle
        "السلاح",      # Weapon
        "الاتصالات",   # Communications
        "النظام"       # System
    ]
    
    # Data for all 5 companies (7 categories each)
    # Company 1 has actual data, others can be filled in
    company_data = [
        [13.49, 11.11, 12.28, 11.3, 10.11, 11.3, 8.3],  # Company 1
        [12.5, 13.2, 11.8, 10.5, 12.1, 11.9, 9.5],      # Company 2 (example data)
        [14.1, 10.8, 13.5, 12.2, 11.5, 10.7, 8.9],      # Company 3 (example data)
        [11.9, 12.4, 11.2, 13.1, 10.8, 12.5, 9.2],      # Company 4 (example data)
        [13.2, 11.5, 12.9, 11.7, 11.9, 10.9, 8.7]       # Company 5 (example data)
    ]
    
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
    for i in range(5):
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
        text_frame.text = reshape_arabic(titles[i])
        
        # Format title
        paragraph = text_frame.paragraphs[0]
        paragraph.alignment = PP_ALIGN.CENTER
        paragraph.font.size = Pt(32)
        paragraph.font.bold = True
        paragraph.font.color.rgb = RGBColor(0, 51, 102)
        
        # Create and add doughnut chart
        values = company_data[i]
        chart_img = create_doughnut_chart(values, labels, colors, titles[i])
        
        # Add chart image to slide
        left = Inches(1.5)
        top = Inches(1.5)
        pic = slide.shapes.add_picture(chart_img, left, top, width=Inches(7))
        
        # Calculate statistics for badges
        max_val = max(values)
        min_val = min(values)
        max_idx = values.index(max_val)
        min_idx = values.index(min_val)
        
        # Add badges at the bottom (only for slides with data)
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
    output_file = "riot_control_readiness.pptx"
    prs.save(output_file)
    print(f"✅ Presentation created successfully: {output_file}")
    print(f"📊 Generated {len(prs.slides)} slides with doughnut charts")
    
    return output_file

if __name__ == "__main__":
    create_presentation()

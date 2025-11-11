#!/usr/bin/env python3
"""
Riot Control Readiness Charts Generator
Converts VBA PowerPoint code to Python using python-pptx
Creates 5 slides with doughnut charts showing readiness percentages for riot control companies
"""

from pptx import Presentation
from pptx.chart.data import ChartData
from pptx.enum.chart import XL_CHART_TYPE
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import sys

def create_riot_control_presentation():
    """Create PowerPoint presentation with riot control readiness charts"""

    # Create presentation
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # Slide titles (Arabic - Right-to-Left)
    titles = [
        "نسبة جاهزية سرية مكافحة الشغب الأولى",
        "نسبة جاهزية سرية مكافحة الشغب الثانية",
        "نسبة جاهزية سرية مكافحة الشغب الثالثة",
        "نسبة جاهزية سرية مكافحة الشغب الرابعة",
        "نسبة جاهزية سرية مكافحة الشغب الخامسة"
    ]

    # Element labels (Arabic)
    labels = ["السائق", "المشغّل", "الرامي", "العربة", "السلاح", "الاتصالات", "النظام"]

    # Data for each company (7 elements per company)
    # EDIT HERE: Fill in values for companies 2-5 or leave as 0 to fill later
    values = [
        [13.49, 11.11, 12.28, 11.3, 10.11, 11.3, 8.3],  # Company 1
        [0, 0, 0, 0, 0, 0, 0],  # Company 2 - fill later
        [0, 0, 0, 0, 0, 0, 0],  # Company 3 - fill later
        [0, 0, 0, 0, 0, 0, 0],  # Company 4 - fill later
        [0, 0, 0, 0, 0, 0, 0]   # Company 5 - fill later
    ]

    # Military colors (olive/sandy/green/yellow/charcoal/red)
    colors = [
        RGBColor(90, 70, 50),      # Olive
        RGBColor(138, 122, 92),    # Sandy brown
        RGBColor(194, 176, 141),   # Light sandy
        RGBColor(46, 125, 50),     # Military green
        RGBColor(249, 168, 37),    # Golden yellow
        RGBColor(30, 30, 30),      # Charcoal
        RGBColor(179, 58, 58)      # Military red
    ]

    # Create 5 slides
    for i in range(5):
        # Add slide with title only layout
        slide_layout = prs.slide_layouts[5]  # Blank layout
        slide = prs.slides.add_slide(slide_layout)

        # Add title
        left = Inches(0.5)
        top = Inches(0.3)
        width = Inches(9)
        height = Inches(0.8)

        title_box = slide.shapes.add_textbox(left, top, width, height)
        title_frame = title_box.text_frame
        title_frame.text = titles[i]

        # Format title (Right-to-left for Arabic)
        title_para = title_frame.paragraphs[0]
        title_para.alignment = PP_ALIGN.RIGHT
        title_para.font.size = Pt(32)
        title_para.font.bold = True

        # Add doughnut chart
        chart_data = ChartData()
        chart_data.categories = labels

        # Add data series
        chart_data.add_series('النسبة', tuple(values[i]))

        # Create chart
        x, y, cx, cy = Inches(3.5), Inches(1.2), Inches(5.2), Inches(4.0)
        chart = slide.shapes.add_chart(
            XL_CHART_TYPE.DOUGHNUT, x, y, cx, cy, chart_data
        ).chart

        # Format chart
        chart.has_legend = False

        # Set doughnut hole size (approximation - python-pptx has limited support)
        # Note: Full VBA 3D effects are not available in python-pptx
        try:
            chart.plots[0].has_data_labels = True
            data_labels = chart.plots[0].data_labels
            data_labels.show_value = True
            data_labels.number_format = '0.00"%"'
        except Exception as e:
            print(f"Warning: Could not fully format data labels: {e}")

        # Apply colors to chart series
        try:
            series = chart.series[0]
            for idx, point in enumerate(series.points):
                if idx < len(colors):
                    point.format.fill.solid()
                    point.format.fill.fore_color.rgb = colors[idx]
        except Exception as e:
            print(f"Warning: Could not apply colors: {e}")

        # Add bottom badges (only for company 1 if it has data)
        if i == 0 and sum(values[i]) > 0:
            # Find max and min values
            max_val = max(values[i])
            min_val = min(values[i])
            max_idx = values[i].index(max_val)
            min_idx = values[i].index(min_val)

            # Add three badges
            badge_configs = [
                (0.6, f"Top-1: {labels[max_idx]} {max_val:.2f}%", RGBColor(46, 125, 50)),
                (3.2, f"Gap-1: {labels[min_idx]} {min_val:.2f}%", RGBColor(249, 168, 37)),
                (5.8, f"Action 30 يوم: دعم قطع غيار النظام + تدريب SOP", RGBColor(30, 30, 30))
            ]

            for left_pos, text, bg_color in badge_configs:
                badge = slide.shapes.add_textbox(
                    Inches(left_pos),
                    Inches(5.9),
                    Inches(2.5) if left_pos < 5 else Inches(2.9),
                    Inches(0.48)
                )

                # Format badge
                badge.fill.solid()
                badge.fill.fore_color.rgb = bg_color
                badge.line.color.rgb = RGBColor(255, 255, 255)
                badge.line.width = Pt(1)

                # Add text
                text_frame = badge.text_frame
                text_frame.text = text
                text_frame.margin_left = Inches(0.1)
                text_frame.margin_right = Inches(0.1)

                para = text_frame.paragraphs[0]
                para.alignment = PP_ALIGN.CENTER
                para.font.size = Pt(10)
                para.font.bold = True
                para.font.color.rgb = RGBColor(255, 255, 255)

        else:
            # Add note for other companies
            note = slide.shapes.add_textbox(
                Inches(0.6),
                Inches(5.9),
                Inches(8.1),
                Inches(0.48)
            )

            note.fill.solid()
            note.fill.fore_color.rgb = RGBColor(100, 100, 100)
            note.line.color.rgb = RGBColor(255, 255, 255)
            note.line.width = Pt(1)

            text_frame = note.text_frame
            text_frame.text = "البيانات غير متوفرة - يرجى التحديث"

            para = text_frame.paragraphs[0]
            para.alignment = PP_ALIGN.CENTER
            para.font.size = Pt(12)
            para.font.bold = True
            para.font.color.rgb = RGBColor(255, 255, 255)

    # Save presentation
    output_file = 'riot_control_readiness.pptx'
    prs.save(output_file)
    print(f"✓ Presentation created successfully: {output_file}")
    print(f"✓ Created {len(prs.slides)} slides")
    return output_file

if __name__ == "__main__":
    try:
        create_riot_control_presentation()
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

#!/usr/bin/env python3
"""
Inspect PowerPoint presentation
"""
from pptx import Presentation

def inspect_presentation(filename):
    """Inspect and display PowerPoint presentation details"""
    prs = Presentation(filename)

    print(f"📊 PowerPoint Presentation: {filename}")
    print(f"=" * 70)
    print(f"Slide dimensions: {prs.slide_width.inches:.2f}\" x {prs.slide_height.inches:.2f}\"")
    print(f"Total slides: {len(prs.slides)}")
    print()

    for idx, slide in enumerate(prs.slides, 1):
        print(f"\n{'─' * 70}")
        print(f"Slide {idx}:")
        print(f"{'─' * 70}")

        # Get title if exists
        if slide.shapes.title:
            try:
                print(f"Title: {slide.shapes.title.text}")
            except:
                print("Title: [Cannot read title]")

        # List all shapes
        print(f"\nShapes on this slide ({len(slide.shapes)}):")
        for shape_idx, shape in enumerate(slide.shapes, 1):
            shape_type = shape.shape_type
            print(f"  {shape_idx}. {shape.name} - Type: {shape_type}")

            # If it's a text box, show text
            if hasattr(shape, "text") and shape.text:
                text_preview = shape.text[:50] + "..." if len(shape.text) > 50 else shape.text
                print(f"     Text: {text_preview}")

            # If it's a chart
            if hasattr(shape, "has_chart") and shape.has_chart:
                chart = shape.chart
                print(f"     Chart Type: {chart.chart_type}")
                print(f"     Has Legend: {chart.has_legend}")
                if hasattr(chart, 'series') and len(chart.series) > 0:
                    print(f"     Series count: {len(chart.series)}")

if __name__ == "__main__":
    inspect_presentation('riot_control_readiness.pptx')

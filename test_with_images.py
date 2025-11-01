#!/usr/bin/env python3
"""
Test script for PDF merge with image support
Creates sample PDFs and images, then tests merging
"""

import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor

def create_sample_pdf(filename: str, content: str, color: str = "#000000"):
    """Create a simple test PDF with colored text"""
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter

    c.setFillColor(HexColor(color))
    c.setFont("Helvetica-Bold", 24)
    c.drawString(100, height - 100, content)

    c.setFont("Helvetica", 14)
    c.drawString(100, height - 150, f"This is a test PDF: {filename}")
    c.drawString(100, height - 180, "Created for PDF merge testing")

    c.setStrokeColor(HexColor(color))
    c.rect(50, 50, width - 100, height - 100, stroke=1, fill=0)

    c.save()
    print(f"✓ Created PDF: {filename}")

def create_sample_image(filename: str, text: str, color: tuple, size: tuple = (800, 600)):
    """Create a sample image with text"""
    img = Image.new('RGB', size, color='white')
    draw = ImageDraw.Draw(img)

    draw.rectangle([20, 20, size[0]-20, size[1]-20], outline=color, width=3)

    try:
        from PIL import ImageFont
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 48)
    except:
        font = ImageFont.load_default()

    text_bbox = draw.textbbox((0, 0), text, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    text_x = (size[0] - text_width) // 2
    text_y = (size[1] - text_height) // 2

    draw.text((text_x, text_y), text, fill=color, font=font)

    draw.text((50, 50), f"Image: {filename}", fill='gray')
    draw.text((50, 80), f"Size: {size[0]}x{size[1]}", fill='gray')

    img.save(filename)
    print(f"✓ Created image: {filename}")

def run_tests():
    """Run comprehensive tests"""
    print("\n" + "="*60)
    print("   PDF & Image Merge Tool - Test Suite")
    print("="*60 + "\n")

    test_dir = Path("test_files")
    test_dir.mkdir(exist_ok=True)

    print("Creating test files...")
    print("-" * 40)

    create_sample_pdf(str(test_dir / "invoice1.pdf"), "Invoice #001", "#0066CC")
    create_sample_pdf(str(test_dir / "invoice2.pdf"), "Invoice #002", "#CC0000")

    create_sample_image(str(test_dir / "chart1.png"), "Sales Chart", (0, 102, 204), (1024, 768))
    create_sample_image(str(test_dir / "chart2.png"), "Revenue Chart", (204, 0, 0), (800, 600))

    create_sample_image(str(test_dir / "logo.jpg"), "Company Logo", (0, 153, 0), (400, 200))

    print("\n" + "="*60)
    print("TEST 1: Basic PDF Merge")
    print("-" * 40)
    cmd = [
        sys.executable, "pdf_merge.py",
        str(test_dir / "invoice1.pdf"),
        str(test_dir / "invoice2.pdf"),
        "-o", str(test_dir / "output_pdfs_only.pdf")
    ]
    result = subprocess.run(cmd, cwd=".", capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print(result.stderr)

    print("\n" + "="*60)
    print("TEST 2: Merge Images Only (PNG to PDF)")
    print("-" * 40)
    cmd = [
        sys.executable, "pdf_merge_with_images.py",
        str(test_dir / "chart1.png"),
        str(test_dir / "chart2.png"),
        str(test_dir / "logo.jpg"),
        "--page-size", "fit",
        "-o", str(test_dir / "output_images_only.pdf")
    ]
    result = subprocess.run(cmd, cwd=".", capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print(result.stderr)

    print("\n" + "="*60)
    print("TEST 3: Mix PDFs and Images")
    print("-" * 40)
    cmd = [
        sys.executable, "pdf_merge_with_images.py",
        str(test_dir / "logo.jpg"),
        str(test_dir / "invoice1.pdf"),
        str(test_dir / "chart1.png"),
        str(test_dir / "invoice2.pdf"),
        str(test_dir / "chart2.png"),
        "--page-size", "letter",
        "--title", "Complete Report with Charts",
        "--author", "Test User",
        "-o", str(test_dir / "output_mixed.pdf")
    ]
    result = subprocess.run(cmd, cwd=".", capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print(result.stderr)

    print("\n" + "="*60)
    print("TEST 4: Compressed Output for Email")
    print("-" * 40)
    cmd = [
        sys.executable, "pdf_merge_with_images.py",
        str(test_dir / "logo.jpg"),
        str(test_dir / "invoice1.pdf"),
        str(test_dir / "chart1.png"),
        "--compress",
        "--page-size", "a4",
        "-o", str(test_dir / "output_email_ready.pdf")
    ]
    result = subprocess.run(cmd, cwd=".", capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print(result.stderr)

    print("\n" + "="*60)
    print("✓ TESTS COMPLETE!")
    print("="*60)
    print(f"\nOutput files created in '{test_dir}/' directory:")
    print("-" * 40)

    for pdf_file in test_dir.glob("output_*.pdf"):
        size_mb = pdf_file.stat().st_size / (1024 * 1024)
        print(f"  • {pdf_file.name} ({size_mb:.2f} MB)")

    print("\nYou can now open these PDFs to verify the merge quality!")

if __name__ == "__main__":
    run_tests()
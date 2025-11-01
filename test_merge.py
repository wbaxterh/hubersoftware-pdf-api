#!/usr/bin/env python3
"""
Test script to verify PDF merge functionality
Creates sample PDFs and tests merging
"""

from pypdf import PdfWriter
from pathlib import Path
import subprocess
import sys

def create_sample_pdf(filename: str, content: str, pages: int = 1):
    """Create a simple test PDF with text"""
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter

    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter

    for page_num in range(1, pages + 1):
        c.drawString(100, height - 100, f"Document: {content}")
        c.drawString(100, height - 130, f"Page {page_num} of {pages}")
        c.drawString(100, height - 200, "This is a test PDF for merging")
        c.drawString(100, height - 230, f"File: {filename}")

        if page_num < pages:
            c.showPage()

    c.save()
    print(f"Created test PDF: {filename} ({pages} pages)")

def run_basic_tests():
    """Run basic merge tests"""
    print("\n=== Running Basic PDF Merge Tests ===\n")

    try:
        from reportlab.pdfgen import canvas
    except ImportError:
        print("Note: Install reportlab to generate test PDFs:")
        print("  pip install reportlab")
        print("\nYou can still use the tool with existing PDF files.")
        return

    test_dir = Path("test_pdfs")
    test_dir.mkdir(exist_ok=True)

    create_sample_pdf(test_dir / "test1.pdf", "First Document", 3)
    create_sample_pdf(test_dir / "test2.pdf", "Second Document", 2)
    create_sample_pdf(test_dir / "test3.pdf", "Third Document", 4)

    print("\n--- Test 1: Basic Merge ---")
    cmd = [
        sys.executable, "pdf_merge.py",
        str(test_dir / "test1.pdf"),
        str(test_dir / "test2.pdf"),
        str(test_dir / "test3.pdf"),
        "-o", str(test_dir / "merged_basic.pdf")
    ]
    subprocess.run(cmd)

    print("\n--- Test 2: Merge with Compression ---")
    cmd = [
        sys.executable, "pdf_merge.py",
        str(test_dir / "test1.pdf"),
        str(test_dir / "test2.pdf"),
        "--compress",
        "-o", str(test_dir / "merged_compressed.pdf")
    ]
    subprocess.run(cmd)

    print("\n--- Test 3: Merge with Metadata ---")
    cmd = [
        sys.executable, "pdf_merge.py",
        str(test_dir / "test1.pdf"),
        str(test_dir / "test2.pdf"),
        "--title", "Test Report",
        "--author", "Test User",
        "-o", str(test_dir / "merged_metadata.pdf")
    ]
    subprocess.run(cmd)

    print("\n--- Test 4: Advanced Merge with Bookmarks ---")
    cmd = [
        sys.executable, "pdf_merge_advanced.py",
        str(test_dir / "test1.pdf"),
        str(test_dir / "test2.pdf"),
        str(test_dir / "test3.pdf"),
        "--optimization", "maximum",
        "--report",
        "-o", str(test_dir / "merged_advanced.pdf")
    ]
    subprocess.run(cmd)

    print(f"\n✓ Tests complete! Check the '{test_dir}' directory for output files.")

if __name__ == "__main__":
    run_basic_tests()
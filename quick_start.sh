#!/bin/bash

# Quick start script for PDF Merge Tool

echo "PDF Merge Tool - Quick Start Setup"
echo "==================================="
echo ""

# Check Python version
echo "Checking Python installation..."
python3 --version

# Install dependencies
echo ""
echo "Installing required packages..."
pip install -r requirements.txt

echo ""
echo "Installation complete!"
echo ""
echo "==================================="
echo "USAGE EXAMPLES:"
echo ""
echo "1. Basic merge:"
echo "   python pdf_merge.py file1.pdf file2.pdf -o output.pdf"
echo ""
echo "2. Merge with compression (for email):"
echo "   python pdf_merge.py *.pdf --compress -o email_ready.pdf"
echo ""
echo "3. Advanced merge with optimization:"
echo "   python pdf_merge_advanced.py *.pdf --optimization maximum -o final.pdf"
echo ""
echo "4. Run test suite:"
echo "   python test_merge.py"
echo ""
echo "For more options, use --help:"
echo "   python pdf_merge.py --help"
echo "   python pdf_merge_advanced.py --help"
echo ""
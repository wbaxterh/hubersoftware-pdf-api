# 🚀 Quick Start Guide

## Setup (30 seconds)

1. **Open Terminal** and navigate to this directory:
   ```bash
   cd /Users/weshuber/Documents/HuberSoftware/pdfmergetool
   ```

2. **Create virtual environment and install packages:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install pypdf click colorama Pillow reportlab
   ```

3. **Test everything works:**
   ```bash
   python test_with_images.py
   ```

## ✅ You're Ready!

Now you have **3 tools** available:

### 1. **Basic PDF Merger** (`pdf_merge.py`)
```bash
# Merge PDFs only
python pdf_merge.py file1.pdf file2.pdf -o combined.pdf
```

### 2. **Advanced PDF Merger** (`pdf_merge_advanced.py`)
```bash
# With bookmarks and optimization
python pdf_merge_advanced.py *.pdf --optimization maximum -o final.pdf
```

### 3. **PDF + Image Merger** (`pdf_merge_with_images.py`) ⭐ **NEW!**
```bash
# Mix PDFs and images (PNG, JPG, etc.)
python pdf_merge_with_images.py logo.png invoice.pdf chart.jpg -o report.pdf
```

## 📧 For Email-Ready PDFs

**Smallest file size for customers:**
```bash
python pdf_merge_with_images.py *.pdf *.png --compress --page-size a4 -o customer_report.pdf
```

**With professional metadata:**
```bash
python pdf_merge_with_images.py *.pdf *.png \
    --title "Monthly Report - October 2025" \
    --author "Your Company" \
    --compress \
    -o monthly_report.pdf
```

## 🖼️ Image Features

- **Supports:** PNG, JPG, JPEG, GIF, BMP, TIFF, WEBP
- **Page sizes:** `letter`, `a4`, `legal`, `fit` (original image size)
- **Auto-conversion:** Images become PDF pages automatically

## 📂 File Examples

After running the test, check `test_files/` for example outputs:
- `output_mixed.pdf` - PDFs + images combined
- `output_email_ready.pdf` - Compressed for email
- `output_images_only.pdf` - Just images converted to PDF

## 💡 Common Commands

```bash
# Activate virtual environment (run this first each time)
source venv/bin/activate

# Merge everything in current folder
python pdf_merge_with_images.py *.pdf *.png *.jpg -o everything.pdf

# Create invoice package for customer
python pdf_merge_with_images.py logo.png invoice_*.pdf --compress -o customer_invoices.pdf

# Help for all options
python pdf_merge_with_images.py --help
```

## ⚡ Pro Tips

1. Use `--compress` for smaller files
2. Use `--page-size fit` to keep original image dimensions
3. Use `a4` or `letter` for consistent page sizes
4. Add `--title` and `--author` for professional documents
5. Files are processed in the order you specify them
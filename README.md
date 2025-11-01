# PDF Merge Tool

A professional Python-based PDF merging tool that produces high-quality PDFs suitable for emailing to customers.

## Features

### Basic Tool (`pdf_merge.py`)
- Merge multiple PDF files in specified order
- Select specific pages or page ranges from each PDF
- Preserve or strip metadata
- Add custom metadata (title, author, subject)
- Compress output for smaller file sizes
- Colored terminal output for better visibility

### Advanced Tool (`pdf_merge_advanced.py`)
- All basic features plus:
- Automatic bookmark generation for easy navigation
- Multiple optimization levels (none, standard, maximum)
- Batch processing from file lists
- Image and font optimization
- Generate merge reports in JSON format
- Professional PDF standards compliance

## Installation

1. Ensure Python 3.7+ is installed
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Merging

Simple merge:
```bash
python pdf_merge.py file1.pdf file2.pdf file3.pdf
```

Custom output name:
```bash
python pdf_merge.py file1.pdf file2.pdf -o combined.pdf
```

Merge specific pages:
```bash
python pdf_merge.py file1.pdf file2.pdf --pages 1-10 --pages 5-15
```

Add metadata for professional documents:
```bash
python pdf_merge.py *.pdf --title "Q4 Report 2025" --author "John Smith" --subject "Quarterly Financial Report"
```

Compress for email:
```bash
python pdf_merge.py *.pdf --compress -o email_ready.pdf
```

### Advanced Merging

With automatic bookmarks:
```bash
python pdf_merge_advanced.py doc1.pdf doc2.pdf doc3.pdf
```

Maximum optimization for email (smallest file size):
```bash
python pdf_merge_advanced.py *.pdf --optimization maximum -o customer_report.pdf
```

Generate merge report:
```bash
python pdf_merge_advanced.py *.pdf --report -o final_report.pdf
```

Batch merge from file list:
```bash
echo "invoice1.pdf" > pdf_list.txt
echo "invoice2.pdf" >> pdf_list.txt
python pdf_merge_advanced.py --batch-file pdf_list.txt -o all_invoices.pdf
```

## Page Selection Formats

- **All pages**: Don't specify --pages
- **Range**: `--pages 1-5` (pages 1 through 5)
- **From start**: `--pages :10` (first 10 pages)
- **To end**: `--pages 5:` (page 5 to end)
- **Single page**: `--pages 7` (only page 7)
- **Multiple**: `--pages 1,3,5` (pages 1, 3, and 5)

## Quality Optimization Tips

### For Email (Smallest Size)
```bash
python pdf_merge_advanced.py *.pdf --optimization maximum -o email.pdf
```

### For Printing (Best Quality)
```bash
python pdf_merge.py *.pdf --no-metadata -o print_ready.pdf
```

### For Digital Distribution
```bash
python pdf_merge_advanced.py *.pdf --optimization standard --bookmarks -o digital_report.pdf
```

## Example Workflows

### Customer Invoice Package
```bash
# Merge all monthly invoices with metadata
python pdf_merge.py invoice_*.pdf \
    --title "Monthly Invoices - October 2025" \
    --author "Billing Department" \
    --compress \
    -o october_invoices.pdf
```

### Professional Report with Navigation
```bash
# Create report with bookmarks and optimization
python pdf_merge_advanced.py \
    cover.pdf \
    executive_summary.pdf \
    financial_data.pdf \
    appendix.pdf \
    --optimization maximum \
    --bookmarks \
    --report \
    -o Q4_Report_2025.pdf
```

### Batch Processing Multiple Sets
```bash
# Create multiple merged PDFs from different sets
for client in client1 client2 client3; do
    python pdf_merge.py ${client}_*.pdf -o ${client}_complete.pdf
done
```

## Output Quality

The tool preserves:
- Original image quality
- Vector graphics
- Font embedding
- Color profiles
- Page dimensions
- Hyperlinks (when present)

## File Size Guidelines

- **Standard**: Original quality, moderate file size
- **Compressed**: Reduced file size, suitable for email
- **Maximum Optimization**: Smallest possible size, may slightly reduce image quality

## Troubleshooting

If you encounter issues:
1. Ensure all input PDFs are valid and not corrupted
2. Check that you have read permissions for input files
3. Verify write permissions for the output directory
4. For encrypted PDFs, decrypt them first before merging

## Requirements

- Python 3.7 or higher
- pypdf 5.0.0 or higher
- click 8.0.0 or higher
- colorama 0.4.0 or higher
# 📁 Directory Structure - PDF Merge Tool

## ✅ Correct Project Layout:

```
pdfmergetool/
├── 📄 Command Line Tools
│   ├── pdf_merge.py                  # Basic PDF merger
│   ├── pdf_merge_advanced.py         # Advanced features
│   ├── pdf_merge_high_quality.py     # High-quality merger
│   └── pdf_merge_with_images.py      # Images + PDFs
│
├── 🌐 Web Interface
│   └── web/
│       ├── index.html                # Frontend interface
│       ├── app.py                    # Flask backend
│       ├── run_server.sh             # Startup script
│       ├── test_api.py               # API tests
│       └── README.md                 # Web documentation
│
├── 📊 Sample Data
│   ├── PricingPDF/                   # Sample pricing PDFs
│   ├── ProductPDF/                   # Sample product PDFs
│   └── test_files/                   # Test outputs
│
├── ⚙️ Configuration
│   ├── requirements.txt              # Python dependencies
│   ├── venv/                         # Virtual environment
│   └── quick_start.sh                # Setup script
│
└── 📖 Documentation
    ├── README.md                     # Main documentation
    ├── START_HERE.md                 # Quick start guide
    ├── WEB_INTERFACE_GUIDE.md        # Web interface guide
    └── DIRECTORY_STRUCTURE.md        # This file
```

## 🚀 How to Use:

### Command Line Tools
```bash
# From main directory
python pdf_merge_high_quality.py *.pdf -o output.pdf
```

### Web Interface
```bash
# Start web server
cd web
./run_server.sh
# Open browser to: http://localhost:5000
```

## 📂 Key Directories:

- **`/`** - Main project directory with Python tools
- **`web/`** - Self-contained web interface
- **`venv/`** - Python virtual environment
- **`PricingPDF/`** - Your pricing documents
- **`ProductPDF/`** - Your product documents

The structure is now properly organized with the web interface in its own subdirectory! 🎉
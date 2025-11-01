# 🌐 PDF Merge Tool - Web Interface

## ✅ Complete Web Frontend Created!

I've built a professional web interface for your PDF merge tool with modern drag-and-drop functionality.

### 📁 Web Files Created:

```
web/
├── index.html          # Beautiful HTML frontend
├── app.py             # Flask backend API
├── run_server.sh      # Easy startup script
├── test_api.py        # Testing utilities
└── README.md          # Detailed documentation
```

### 🎨 Features:

#### **Modern UI**
- ✅ **Drag & Drop** - Drag files directly into browser
- ✅ **File Reordering** - Drag to reorder files before merge
- ✅ **Progress Bar** - Real-time merge progress
- ✅ **Responsive Design** - Works on all devices
- ✅ **Professional Styling** - Clean, modern design

#### **File Support**
- ✅ **PDFs** - Merge existing PDF documents
- ✅ **Images** - PNG, JPG, JPEG, GIF, BMP, TIFF, WEBP
- ✅ **Mixed Files** - Combine PDFs and images in any order
- ✅ **Smart Sorting** - Natural order (1,2,10 not 1,10,2)

#### **Advanced Options**
- ✅ **Custom Metadata** - Set title, author
- ✅ **Page Sizing** - Original, A4, Letter, Legal
- ✅ **Email Compression** - Optimize for email
- ✅ **100MB File Limit** - Handles large files

## 🚀 How to Start:

### 1. Install Web Dependencies
```bash
cd /Users/weshuber/Documents/HuberSoftware/pdfmergetool
source venv/bin/activate
pip install Flask Flask-CORS
```

### 2. Start the Web Server
```bash
cd web
./run_server.sh
```

### 3. Open Your Browser
Go to: **http://localhost:5000**

## 🎯 Usage:

1. **Drag files** into the drop zone
2. **Reorder files** by dragging in the list
3. **Set options** (title, author, page size)
4. **Click "Merge PDFs"**
5. **Download** starts automatically!

## 🌍 Website Integration:

### Option 1: Standalone Page
Use as a complete page on your website:
```html
<iframe src="http://your-server:5000" width="100%" height="800px"></iframe>
```

### Option 2: Embed in Existing Page
Copy the HTML/CSS/JS from `index.html` into your existing page template.

### Option 3: API Integration
Use the REST API endpoints to build custom interfaces:
- `POST /api/merge` - Merge files
- `GET /api/health` - Health check

## 📱 Responsive Design:

- ✅ **Desktop** - Full-featured interface
- ✅ **Tablet** - Touch-friendly controls
- ✅ **Mobile** - Optimized layout

## 🔧 Customization:

The interface is easily customizable:
- **Colors** - Modify CSS gradients
- **Branding** - Replace logo/company name
- **File Limits** - Adjust size/type restrictions
- **Styling** - Update fonts, spacing, etc.

## 🛡️ Security:

- ✅ **Temporary Processing** - Files deleted after merge
- ✅ **No Permanent Storage** - Nothing saved on server
- ✅ **File Type Validation** - Only safe file types
- ✅ **Size Limits** - Prevents abuse

## 📊 Perfect For:

- **Customer Portals** - Let customers merge their own files
- **Internal Tools** - Team document processing
- **Service Websites** - Offer PDF services
- **E-commerce** - Package invoices/documents

Your web interface is ready to use and can be easily integrated into any website! 🎉
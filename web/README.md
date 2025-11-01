# PDF Merge Tool - Web Interface

A beautiful, modern web interface for merging PDFs and images with drag-and-drop functionality.

## Features

### 🎨 Modern UI
- **Drag & Drop Interface** - Simply drag files into the browser
- **File Reordering** - Drag files to reorder them before merging
- **Progress Tracking** - Real-time progress bar during merge
- **Responsive Design** - Works on desktop, tablet, and mobile

### 📁 File Support
- **PDFs** - Merge existing PDF documents
- **Images** - Convert and merge PNG, JPG, JPEG, GIF, BMP, TIFF, WEBP
- **Mixed Files** - Combine PDFs and images in any order

### ⚙️ Advanced Options
- **Custom Metadata** - Set PDF title and author
- **Page Sizing** - Choose between original size, A4, Letter, or Legal
- **Compression** - Optimize for email delivery
- **Natural Sorting** - Files are automatically sorted numerically (1, 2, 10 vs 1, 10, 2)

## Quick Start

### 1. Install Dependencies
```bash
cd /Users/weshuber/Documents/HuberSoftware/pdfmergetool
source venv/bin/activate
pip install Flask Flask-CORS
```

### 2. Start the Server
```bash
cd web
./run_server.sh
```

### 3. Open Your Browser
Go to: **http://localhost:5000**

## Usage

### Basic Merge
1. **Drag files** into the drop zone or click "Choose Files"
2. **Reorder files** by dragging them in the file list
3. **Set options** (title, author, page size, compression)
4. **Click "Merge PDFs"**
5. **Download** starts automatically

### Advanced Options

#### Page Size (for images):
- **Fit** - Use original image dimensions (best quality)
- **A4** - Fit images to A4 page size
- **Letter** - Fit images to Letter page size
- **Legal** - Fit images to Legal page size

#### Compression:
- **Unchecked** - Maximum quality (larger file)
- **Checked** - Compressed for email (smaller file)

## Integration with Websites

### Standalone Page
The `index.html` can be used as a standalone page on any website:

```html
<!DOCTYPE html>
<html>
<head>
    <title>PDF Tools - Your Company</title>
</head>
<body>
    <iframe src="http://your-server:5000"
            width="100%"
            height="800px"
            frameborder="0">
    </iframe>
</body>
</html>
```

### Embed in Existing Site
Copy the HTML/CSS/JS from `index.html` into your existing page template:

```html
<!-- Add to your existing page -->
<div class="pdf-tool-section">
    <!-- Copy the container div and all its contents from index.html -->
</div>

<!-- Add the CSS to your stylesheet -->
<style>
    /* Copy all styles from index.html */
</style>

<!-- Add the JavaScript -->
<script>
    /* Copy all JavaScript from index.html */
</script>
```

## API Endpoints

### POST /api/merge
Merge PDFs and images

**Parameters:**
- `files` - Array of files to merge
- `title` - Optional PDF title
- `author` - Optional PDF author
- `pageSize` - Page size for images (fit/a4/letter/legal)
- `compress` - Enable compression (true/false)

**Response:** PDF file download

### GET /api/health
Health check endpoint

**Response:**
```json
{"status": "healthy", "message": "PDF Merge Tool API is running"}
```

## Customization

### Branding
Edit `index.html` to customize:
- **Colors** - Modify CSS gradient colors
- **Logo** - Replace the 🔄 emoji with your logo
- **Company Name** - Update "Huber Software" references
- **Styling** - Modify CSS variables for fonts, spacing, etc.

### File Limits
Edit `app.py` to change:
```python
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB limit
```

### Supported File Types
Edit `app.py` to modify:
```python
ALLOWED_EXTENSIONS = {
    'pdf', 'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff', 'webp'
}
```

## Deployment

### Local Development
```bash
cd web
python app.py
```

### Production (with Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

## Troubleshooting

### Common Issues

**"No module named 'pdf_merge_high_quality'"**
- Make sure you're running from the web/ directory
- Ensure the parent directory contains the merge tools

**Files not uploading**
- Check file size (100MB limit)
- Verify file types are supported
- Check browser console for errors

**Server won't start**
- Ensure Flask is installed: `pip install Flask Flask-CORS`
- Check if port 5000 is already in use
- Verify virtual environment is activated

### Development Mode
Run with debug mode for development:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

## Security Notes

- Files are processed in temporary directories
- Temporary files are cleaned up after processing
- No file data is stored permanently on the server
- CORS is enabled for local development (disable for production)

## Browser Compatibility

- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+
- ⚠️ Internet Explorer - Not supported
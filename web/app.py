#!/usr/bin/env python3
"""
Flask backend for PDF Merge Tool web interface
"""

import os
import tempfile
import shutil
from pathlib import Path
from flask import Flask, request, jsonify, send_file, render_template_string
from flask_cors import CORS
from werkzeug.utils import secure_filename
import sys

# Add parent directory to path to import our merge tools
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from pdf_merge_high_quality import HighQualityPDFMerger
except ImportError:
    print("Error: Cannot import PDF merger. Make sure you're running from the correct directory.")
    sys.exit(1)

app = Flask(__name__)
CORS(app)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max file size
UPLOAD_FOLDER = tempfile.mkdtemp()
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

ALLOWED_EXTENSIONS = {
    'pdf', 'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff', 'webp'
}

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def natural_sort_key(filename):
    """Sort files naturally (1, 2, 10 instead of 1, 10, 2)"""
    import re
    def convert(text):
        return int(text) if text.isdigit() else text.lower()
    return [convert(c) for c in re.split('([0-9]+)', filename)]

@app.route('/')
def index():
    """Serve the main HTML page"""
    try:
        with open('index.html', 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return """
        <h1>PDF Merge Tool</h1>
        <p>Please make sure index.html is in the same directory as app.py</p>
        <p>Run from the web/ directory: <code>python app.py</code></p>
        """, 404

@app.route('/api/merge', methods=['POST'])
def merge_pdfs():
    """Handle PDF merge requests"""
    try:
        # Check if files were uploaded
        if 'files' not in request.files:
            return jsonify({'error': 'No files uploaded'}), 400

        files = request.files.getlist('files')
        if not files or all(f.filename == '' for f in files):
            return jsonify({'error': 'No files selected'}), 400

        # Get options
        title = request.form.get('title', '')
        author = request.form.get('author', '')
        page_size = request.form.get('pageSize', 'fit')
        compress = request.form.get('compress', 'false').lower() == 'true'

        # Create temporary directory for this request
        temp_dir = tempfile.mkdtemp()
        uploaded_files = []

        try:
            # Save uploaded files
            for file in files:
                if file and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    filepath = os.path.join(temp_dir, filename)
                    file.save(filepath)
                    uploaded_files.append(filepath)

            if not uploaded_files:
                return jsonify({'error': 'No valid files uploaded'}), 400

            # Sort files naturally
            uploaded_files.sort(key=lambda x: natural_sort_key(os.path.basename(x)))

            # Initialize merger
            merger = HighQualityPDFMerger(compress=compress)

            # Add files to merger
            for file_path in uploaded_files:
                merger.add_file(file_path, page_size=page_size)

            # Add metadata if provided
            metadata = {}
            if title:
                metadata['/Title'] = title
            if author:
                metadata['/Author'] = author

            if metadata:
                merger.writer.add_metadata(metadata)

            # Create output file
            output_path = os.path.join(temp_dir, 'merged_output.pdf')
            success = merger.merge(output_path)

            if not success:
                return jsonify({'error': 'Failed to merge PDFs'}), 500

            # Send file to client
            return send_file(
                output_path,
                as_attachment=True,
                download_name='merged.pdf',
                mimetype='application/pdf'
            )

        finally:
            # Clean up temporary files (but not immediately for the download)
            # The temp directory will be cleaned up when the process ends
            pass

    except Exception as e:
        app.logger.error(f"Error in merge_pdfs: {str(e)}")
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'PDF Merge Tool API is running'
    })

@app.errorhandler(413)
def too_large(e):
    """Handle file too large errors"""
    return jsonify({'error': 'File too large. Maximum size is 100MB.'}), 413

@app.errorhandler(Exception)
def handle_exception(e):
    """Handle general exceptions"""
    app.logger.error(f"Unhandled exception: {str(e)}")
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    print("🚀 Starting PDF Merge Tool Web Server...")
    print(f"📁 Upload folder: {UPLOAD_FOLDER}")
    print("🌐 Open your browser to: http://localhost:8002")
    print("📋 Supported files: PDF, PNG, JPG, JPEG, GIF, BMP, TIFF, WEBP")
    print("\nPress Ctrl+C to stop the server\n")

    try:
        app.run(
            host='0.0.0.0',
            port=8002,
            debug=True,
            use_reloader=False  # Disable reloader to prevent duplicate processes
        )
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")
    finally:
        # Clean up temporary directory
        try:
            shutil.rmtree(UPLOAD_FOLDER)
        except:
            pass
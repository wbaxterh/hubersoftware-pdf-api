#!/usr/bin/env python3
"""
AWS Lambda handler for PDF Merge Tool
"""

import json
import tempfile
import shutil
import os
import base64
from io import BytesIO
import sys

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from pdf_merge_high_quality import HighQualityPDFMerger
from werkzeug.utils import secure_filename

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

def parse_multipart_form_data(event):
    """Parse multipart form data from Lambda event"""
    import email
    from email.message import EmailMessage

    if 'body' not in event:
        return {}, []

    # Handle base64 encoded body
    body = event['body']
    if event.get('isBase64Encoded', False):
        body = base64.b64decode(body)
    else:
        body = body.encode('utf-8')

    # Get content type
    content_type = event.get('headers', {}).get('content-type', '')
    if 'multipart/form-data' not in content_type:
        return {}, []

    # Extract boundary
    boundary = content_type.split('boundary=')[-1]

    # Parse multipart data
    msg = EmailMessage()
    msg['Content-Type'] = content_type
    msg.set_payload(body)

    form_data = {}
    files = []

    # Simple multipart parsing for Lambda
    parts = body.split(f'--{boundary}'.encode())

    for part in parts[1:-1]:  # Skip first empty and last boundary parts
        if b'\r\n\r\n' in part:
            headers_data, file_data = part.split(b'\r\n\r\n', 1)
            headers = headers_data.decode('utf-8')

            # Extract field name
            if 'name="' in headers:
                field_name = headers.split('name="')[1].split('"')[0]

                if 'filename="' in headers:
                    # It's a file
                    filename = headers.split('filename="')[1].split('"')[0]
                    if filename and allowed_file(filename):
                        files.append({
                            'filename': filename,
                            'data': file_data.rstrip(b'\r\n')
                        })
                else:
                    # It's form data
                    form_data[field_name] = file_data.decode('utf-8').rstrip('\r\n')

    return form_data, files

def lambda_handler(event, context):
    """Main Lambda handler"""
    try:
        # Handle CORS preflight
        if event.get('httpMethod') == 'OPTIONS':
            return {
                'statusCode': 200,
                'headers': {
                    'Access-Control-Allow-Origin': '*',
                    'Access-Control-Allow-Headers': 'Content-Type',
                    'Access-Control-Allow-Methods': 'GET, POST, OPTIONS'
                },
                'body': ''
            }

        # Handle health check
        path = event.get('path', '').rstrip('/')
        if path == '/api/health' or path == '/health':
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'status': 'healthy',
                    'message': 'PDF Merge Tool API is running on Lambda'
                })
            }

        # Handle PDF merge
        if path == '/api/merge' and event.get('httpMethod') == 'POST':
            # Parse form data
            form_data, files = parse_multipart_form_data(event)

            if not files:
                return {
                    'statusCode': 400,
                    'headers': {
                        'Content-Type': 'application/json',
                        'Access-Control-Allow-Origin': '*'
                    },
                    'body': json.dumps({'error': 'No files uploaded'})
                }

            # Get options
            title = form_data.get('title', '')
            author = form_data.get('author', '')
            page_size = form_data.get('pageSize', 'fit')
            compress = form_data.get('compress', 'false').lower() == 'true'

            # Create temporary directory
            temp_dir = tempfile.mkdtemp()
            uploaded_files = []

            try:
                # Save uploaded files
                for i, file_data in enumerate(files):
                    filename = secure_filename(file_data['filename'])
                    filepath = os.path.join(temp_dir, f"{i:03d}_{filename}")

                    with open(filepath, 'wb') as f:
                        f.write(file_data['data'])
                    uploaded_files.append(filepath)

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
                    return {
                        'statusCode': 500,
                        'headers': {
                            'Content-Type': 'application/json',
                            'Access-Control-Allow-Origin': '*'
                        },
                        'body': json.dumps({'error': 'Failed to merge PDFs'})
                    }

                # Read the merged PDF
                with open(output_path, 'rb') as f:
                    pdf_data = f.read()

                # Return PDF as base64
                return {
                    'statusCode': 200,
                    'headers': {
                        'Content-Type': 'application/pdf',
                        'Content-Disposition': 'attachment; filename="merged.pdf"',
                        'Access-Control-Allow-Origin': '*'
                    },
                    'isBase64Encoded': True,
                    'body': base64.b64encode(pdf_data).decode('utf-8')
                }

            finally:
                # Clean up temporary files
                try:
                    shutil.rmtree(temp_dir)
                except:
                    pass

        # Default 404 response
        return {
            'statusCode': 404,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({'error': 'Not found'})
        }

    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({'error': f'Server error: {str(e)}'})
        }
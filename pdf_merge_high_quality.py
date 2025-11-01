#!/usr/bin/env python3
"""
High-Quality PDF Merge Tool
Optimized for crisp image conversion and proper file ordering
"""

import os
import sys
import re
from pathlib import Path
from typing import List, Optional, Tuple
import click
from pypdf import PdfWriter, PdfReader
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4, legal
from reportlab.lib.utils import ImageReader
from colorama import init, Fore, Style
import tempfile

init(autoreset=True)

class HighQualityPDFMerger:
    """High-quality PDF merger with improved image handling"""

    def __init__(self, preserve_metadata: bool = True, compress: bool = False):
        self.preserve_metadata = preserve_metadata
        self.compress = compress
        self.writer = PdfWriter()
        self.temp_files = []

    def natural_sort_key(self, filename: str):
        """Sort files naturally (1, 2, 10 instead of 1, 10, 2)"""
        def convert(text):
            return int(text) if text.isdigit() else text.lower()
        return [convert(c) for c in re.split('([0-9]+)', filename)]

    def convert_image_to_pdf_high_quality(self, image_path: str, page_size: str = 'fit') -> str:
        """
        Convert image to PDF with maximum quality and no borders
        """
        try:
            img = Image.open(image_path)

            # Convert RGBA to RGB if needed
            if img.mode == 'RGBA':
                # Create white background
                background = Image.new('RGB', img.size, (255, 255, 255))
                background.paste(img, mask=img.split()[-1])  # Use alpha channel as mask
                img = background

            # Get original dimensions
            img_width, img_height = img.size

            # Determine PDF page size
            if page_size == 'fit':
                # Use exact image dimensions - no scaling!
                pdf_width, pdf_height = img_width, img_height
            elif page_size == 'a4':
                pdf_width, pdf_height = A4
            elif page_size == 'legal':
                pdf_width, pdf_height = legal
            else:  # letter
                pdf_width, pdf_height = letter

            # Create temporary PDF
            temp_pdf = tempfile.NamedTemporaryFile(suffix='.pdf', delete=False)
            self.temp_files.append(temp_pdf.name)

            c = canvas.Canvas(temp_pdf.name, pagesize=(pdf_width, pdf_height))

            if page_size == 'fit':
                # No scaling - use image at full resolution
                c.drawImage(image_path, 0, 0, width=pdf_width, height=pdf_height)
            else:
                # For standard page sizes, fill the entire page (no borders)
                c.drawImage(image_path, 0, 0, width=pdf_width, height=pdf_height,
                          preserveAspectRatio=False)  # Fill entire page

            c.save()

            print(f"{Fore.CYAN}✓{Style.RESET_ALL} Converted: {Path(image_path).name} → PDF (high quality)")
            return temp_pdf.name

        except Exception as e:
            print(f"{Fore.RED}✗{Style.RESET_ALL} Error converting {image_path}: {str(e)}")
            raise

    def add_files_sorted(self, file_paths: List[str], page_size: str = 'fit') -> None:
        """Add files in proper numerical order"""
        # Sort files naturally
        sorted_paths = sorted(file_paths, key=lambda x: self.natural_sort_key(Path(x).name))

        print(f"{Fore.YELLOW}Processing files in order:{Style.RESET_ALL}")
        for i, file_path in enumerate(sorted_paths, 1):
            print(f"  {i}. {Path(file_path).name}")
        print()

        for file_path in sorted_paths:
            self.add_file(file_path, page_size=page_size)

    def add_file(self, file_path: str, pages: Optional[str] = None, page_size: str = 'fit') -> None:
        """Add a file (PDF or image) to the merger"""
        file_ext = Path(file_path).suffix.lower()

        if file_ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp']:
            temp_pdf = self.convert_image_to_pdf_high_quality(file_path, page_size)
            self.add_pdf(temp_pdf, pages)
        elif file_ext == '.pdf':
            self.add_pdf(file_path, pages)
        else:
            print(f"{Fore.YELLOW}⚠{Style.RESET_ALL} Unsupported file type: {file_ext}")

    def add_pdf(self, pdf_path: str, pages: Optional[str] = None) -> None:
        """Add a PDF file to the merger"""
        try:
            reader = PdfReader(pdf_path)

            if pages:
                page_indices = self._parse_page_range(pages, len(reader.pages))
                for idx in page_indices:
                    if 0 <= idx < len(reader.pages):
                        self.writer.add_page(reader.pages[idx])
            else:
                for page in reader.pages:
                    self.writer.add_page(page)

            if self.preserve_metadata and not self.writer.metadata and reader.metadata:
                self.writer.add_metadata(reader.metadata)

            pages_added = len(reader.pages) if not pages else len(self._parse_page_range(pages, len(reader.pages)))
            print(f"{Fore.GREEN}✓{Style.RESET_ALL} Added: {Path(pdf_path).name} ({pages_added} pages)")

        except Exception as e:
            print(f"{Fore.RED}✗{Style.RESET_ALL} Error adding {pdf_path}: {str(e)}")
            raise

    def _parse_page_range(self, page_str: str, total_pages: int) -> List[int]:
        """Parse page range string into list of page indices"""
        indices = []

        if ',' in page_str:
            for part in page_str.split(','):
                try:
                    idx = int(part.strip()) - 1
                    indices.append(idx)
                except ValueError:
                    pass
        elif '-' in page_str:
            parts = page_str.split('-')
            start = int(parts[0]) - 1 if parts[0] else 0
            end = int(parts[1]) if parts[1] else total_pages
            indices = list(range(start, min(end, total_pages)))
        else:
            try:
                indices = [int(page_str) - 1]
            except ValueError:
                pass

        return indices

    def merge(self, output_path: str) -> bool:
        """Merge all added files and save to output"""
        try:
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)

            # Only compress if specifically requested
            if self.compress:
                print(f"{Fore.YELLOW}Applying compression...{Style.RESET_ALL}")
                for page in self.writer.pages:
                    page.compress_content_streams()

            with open(output_path, 'wb') as output_file:
                self.writer.write(output_file)

            print(f"\n{Fore.GREEN}✓ Successfully created:{Style.RESET_ALL} {output_path}")
            print(f"  Total pages: {len(self.writer.pages)}")

            file_size = os.path.getsize(output_path) / (1024 * 1024)
            print(f"  File size: {file_size:.2f} MB")

            return True

        except Exception as e:
            print(f"{Fore.RED}✗ Error saving merged PDF:{Style.RESET_ALL} {str(e)}")
            return False
        finally:
            self.cleanup()

    def cleanup(self):
        """Clean up temporary files"""
        for temp_file in self.temp_files:
            try:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
            except:
                pass

@click.command()
@click.argument('files', nargs=-1, required=True, type=click.Path(exists=True))
@click.option('-o', '--output', default='high_quality_merged.pdf', help='Output PDF filename')
@click.option('--page-size', type=click.Choice(['fit', 'a4', 'letter', 'legal']),
              default='fit', help='Page size (fit = original size, best quality)')
@click.option('--compress', is_flag=True, help='Compress the output PDF (reduces quality)')
@click.option('--title', help='Set PDF title metadata')
@click.option('--author', help='Set PDF author metadata')
def main(files, output, page_size, compress, title, author):
    """
    High-Quality PDF Merge Tool - Optimized for crisp images and proper ordering.

    Features:
    - Natural file ordering (A4-9, A4-10, A4-11, etc.)
    - Maximum image quality preservation
    - No borders or scaling (with --page-size fit)
    - Full page utilization

    Examples:

        Best quality (original image size):
        $ python pdf_merge_high_quality.py *.png -o output.pdf

        Fill entire A4 pages:
        $ python pdf_merge_high_quality.py *.png --page-size a4 -o output.pdf

        With metadata:
        $ python pdf_merge_high_quality.py *.png --title "Pricing" --author "Your Company"
    """

    print(f"\n{Fore.CYAN}High-Quality PDF Merge Tool{Style.RESET_ALL}")
    print("=" * 60)

    merger = HighQualityPDFMerger(compress=compress)

    # Filter supported files
    supported_files = []
    for file in files:
        ext = Path(file).suffix.lower()
        if ext in ['.pdf', '.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp']:
            supported_files.append(file)
        else:
            print(f"{Fore.YELLOW}⚠ Skipping unsupported file:{Style.RESET_ALL} {file}")

    if not supported_files:
        print(f"{Fore.RED}✗ No supported files found!{Style.RESET_ALL}")
        sys.exit(1)

    print(f"\nFound {len(supported_files)} file(s)")
    print(f"Page size mode: {page_size}")
    if page_size == 'fit':
        print("  → Using original image dimensions (best quality)")
    else:
        print(f"  → Fitting to {page_size.upper()} page size")

    print("-" * 60)

    # Add files in sorted order
    merger.add_files_sorted(supported_files, page_size=page_size)

    # Add metadata
    metadata = {}
    if title:
        metadata['/Title'] = title
    if author:
        metadata['/Author'] = author

    if metadata:
        merger.writer.add_metadata(metadata)
        print(f"\n{Fore.YELLOW}Metadata added:{Style.RESET_ALL}")
        for key, value in metadata.items():
            print(f"  {key}: {value}")

    print("\n" + "-" * 60)
    success = merger.merge(output)

    if success:
        print(f"\n{Fore.GREEN}✓ High-quality merge completed!{Style.RESET_ALL}")
        print(f"Files are now in proper numerical order with maximum quality.")
        sys.exit(0)
    else:
        print(f"\n{Fore.RED}✗ Merge failed.{Style.RESET_ALL}")
        sys.exit(1)

if __name__ == '__main__':
    main()
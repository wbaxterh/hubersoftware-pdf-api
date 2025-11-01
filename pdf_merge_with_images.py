#!/usr/bin/env python3
"""
PDF Merge Tool with Image Support
Merges PDFs and converts images (PNG, JPG, etc.) to PDF for merging
"""

import os
import sys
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

class ImagePDFMerger:
    """Handles merging of PDFs and images into a single PDF"""

    def __init__(self, preserve_metadata: bool = True, compress: bool = False):
        self.preserve_metadata = preserve_metadata
        self.compress = compress
        self.writer = PdfWriter()
        self.temp_files = []

    def convert_image_to_pdf(self, image_path: str, page_size: str = 'letter') -> str:
        """
        Convert an image file to PDF

        Args:
            image_path: Path to the image file
            page_size: Page size ('letter', 'a4', 'legal', 'fit')

        Returns:
            Path to temporary PDF file
        """
        try:
            img = Image.open(image_path)

            if page_size == 'fit':
                pdf_width, pdf_height = img.size
            elif page_size == 'a4':
                pdf_width, pdf_height = A4
            elif page_size == 'legal':
                pdf_width, pdf_height = legal
            else:
                pdf_width, pdf_height = letter

            temp_pdf = tempfile.NamedTemporaryFile(suffix='.pdf', delete=False)
            self.temp_files.append(temp_pdf.name)

            c = canvas.Canvas(temp_pdf.name, pagesize=(pdf_width, pdf_height))

            if img.mode == 'RGBA':
                img = img.convert('RGB')

            img_width, img_height = img.size
            aspect = img_height / float(img_width)

            if page_size == 'fit':
                display_width = img_width
                display_height = img_height
                x_offset = 0
                y_offset = 0
            else:
                if (pdf_width / pdf_height) > (img_width / img_height):
                    display_height = pdf_height * 0.9
                    display_width = display_height / aspect
                else:
                    display_width = pdf_width * 0.9
                    display_height = display_width * aspect

                x_offset = (pdf_width - display_width) / 2
                y_offset = (pdf_height - display_height) / 2

            img_reader = ImageReader(img)
            c.drawImage(img_reader, x_offset, y_offset,
                       width=display_width, height=display_height,
                       preserveAspectRatio=True)

            c.save()

            print(f"{Fore.CYAN}✓{Style.RESET_ALL} Converted image: {Path(image_path).name} → PDF")
            return temp_pdf.name

        except Exception as e:
            print(f"{Fore.RED}✗{Style.RESET_ALL} Error converting {image_path}: {str(e)}")
            raise

    def add_file(self, file_path: str, pages: Optional[str] = None, page_size: str = 'letter') -> None:
        """
        Add a file (PDF or image) to the merger

        Args:
            file_path: Path to the file
            pages: Optional page range for PDFs
            page_size: Page size for image conversion
        """
        file_ext = Path(file_path).suffix.lower()

        if file_ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp']:
            temp_pdf = self.convert_image_to_pdf(file_path, page_size)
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

            print(f"{Fore.GREEN}✓{Style.RESET_ALL} Added PDF: {Path(pdf_path).name} ({len(reader.pages)} pages)")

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

            if self.compress:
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
@click.option('-o', '--output', default='merged_with_images.pdf', help='Output PDF filename')
@click.option('--page-size', type=click.Choice(['letter', 'a4', 'legal', 'fit']),
              default='letter', help='Page size for image conversion (fit = match image size)')
@click.option('--compress', is_flag=True, help='Compress the output PDF')
@click.option('--title', help='Set PDF title metadata')
@click.option('--author', help='Set PDF author metadata')
def main(files, output, page_size, compress, title, author):
    """
    Merge PDFs and images (PNG, JPG, etc.) into a single PDF.

    Supports: PDF, PNG, JPG, JPEG, GIF, BMP, TIFF, WEBP

    Examples:

        Merge PDFs and images:
        $ python pdf_merge_with_images.py doc1.pdf image1.png photo.jpg doc2.pdf

        Fit images to their original size:
        $ python pdf_merge_with_images.py *.png *.jpg --page-size fit -o images.pdf

        A4 size with compression:
        $ python pdf_merge_with_images.py *.png *.pdf --page-size a4 --compress -o report.pdf

        Mix of files with metadata:
        $ python pdf_merge_with_images.py cover.png report.pdf chart.jpg --title "Monthly Report"
    """

    print(f"\n{Fore.CYAN}PDF & Image Merge Tool{Style.RESET_ALL}")
    print("=" * 50)

    merger = ImagePDFMerger(compress=compress)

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

    print(f"\nProcessing {len(supported_files)} file(s)...")
    print("-" * 50)

    pdf_count = sum(1 for f in supported_files if f.lower().endswith('.pdf'))
    img_count = len(supported_files) - pdf_count

    if img_count > 0:
        print(f"Images to convert: {img_count} (using {page_size} page size)")
    if pdf_count > 0:
        print(f"PDFs to merge: {pdf_count}")
    print("-" * 50)

    for file in supported_files:
        merger.add_file(file, page_size=page_size)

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

    print("\n" + "-" * 50)
    success = merger.merge(output)

    if success:
        print(f"\n{Fore.GREEN}✓ Merge completed successfully!{Style.RESET_ALL}")
        sys.exit(0)
    else:
        print(f"\n{Fore.RED}✗ Merge failed.{Style.RESET_ALL}")
        sys.exit(1)

if __name__ == '__main__':
    main()
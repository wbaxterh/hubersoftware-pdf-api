#!/usr/bin/env python3
"""
PDF Merge Tool - High-quality PDF merging utility
Merges multiple PDF files while preserving quality and metadata
"""

import os
import sys
from pathlib import Path
from typing import List, Optional, Dict, Any
import click
from pypdf import PdfWriter, PdfReader
from colorama import init, Fore, Style

init(autoreset=True)

class PDFMerger:
    """Handles PDF merging operations with quality preservation"""

    def __init__(self, preserve_metadata: bool = True, compress: bool = False):
        self.preserve_metadata = preserve_metadata
        self.compress = compress
        self.writer = PdfWriter()

    def add_pdf(self, pdf_path: str, pages: Optional[str] = None) -> None:
        """
        Add a PDF file to the merger

        Args:
            pdf_path: Path to the PDF file
            pages: Optional page range (e.g., '1-5', '3:', ':10', '1,3,5')
        """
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

            print(f"{Fore.GREEN}✓{Style.RESET_ALL} Added: {Path(pdf_path).name} ({len(reader.pages)} pages)")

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
        elif ':' in page_str:
            parts = page_str.split(':')
            start = int(parts[0]) - 1 if parts[0] else 0
            end = int(parts[1]) if len(parts) > 1 and parts[1] else total_pages
            indices = list(range(start, min(end, total_pages)))
        else:
            try:
                indices = [int(page_str) - 1]
            except ValueError:
                pass

        return indices

    def set_metadata(self, metadata: Dict[str, Any]) -> None:
        """Set custom metadata for the output PDF"""
        self.writer.add_metadata(metadata)

    def merge(self, output_path: str) -> bool:
        """
        Merge all added PDFs and save to output file

        Args:
            output_path: Path for the output PDF file

        Returns:
            True if successful, False otherwise
        """
        try:
            output_file = Path(output_path)
            output_file.parent.mkdir(parents=True, exist_ok=True)

            if self.compress:
                for page in self.writer.pages:
                    page.compress_content_streams()

            with open(output_path, 'wb') as output_file:
                self.writer.write(output_file)

            print(f"\n{Fore.GREEN}✓ Successfully created:{Style.RESET_ALL} {output_path}")
            print(f"  Total pages: {len(self.writer.pages)}")

            file_size = os.path.getsize(output_path)
            size_mb = file_size / (1024 * 1024)
            print(f"  File size: {size_mb:.2f} MB")

            return True

        except Exception as e:
            print(f"{Fore.RED}✗ Error saving merged PDF:{Style.RESET_ALL} {str(e)}")
            return False

@click.command()
@click.argument('pdf_files', nargs=-1, required=True, type=click.Path(exists=True))
@click.option('-o', '--output', default='merged.pdf', help='Output PDF filename')
@click.option('--pages', multiple=True, help='Page ranges for each PDF (e.g., --pages 1-5 --pages all)')
@click.option('--title', help='Set PDF title metadata')
@click.option('--author', help='Set PDF author metadata')
@click.option('--subject', help='Set PDF subject metadata')
@click.option('--compress', is_flag=True, help='Compress the output PDF to reduce size')
@click.option('--no-metadata', is_flag=True, help='Do not preserve metadata from source PDFs')
def main(pdf_files, output, pages, title, author, subject, compress, no_metadata):
    """
    Merge multiple PDF files into a single high-quality PDF.

    Examples:

        Merge all PDFs in order:
        $ python pdf_merge.py file1.pdf file2.pdf file3.pdf

        Merge with custom output name:
        $ python pdf_merge.py *.pdf -o combined.pdf

        Merge specific pages:
        $ python pdf_merge.py file1.pdf file2.pdf --pages 1-10 --pages 5-15

        Add metadata:
        $ python pdf_merge.py *.pdf --title "Q4 Report" --author "John Doe"

        Compress output:
        $ python pdf_merge.py *.pdf --compress -o compressed_merged.pdf
    """

    print(f"\n{Fore.CYAN}PDF Merge Tool{Style.RESET_ALL}")
    print("=" * 40)

    merger = PDFMerger(
        preserve_metadata=not no_metadata,
        compress=compress
    )

    print(f"\nProcessing {len(pdf_files)} PDF file(s)...")
    print("-" * 40)

    for i, pdf_file in enumerate(pdf_files):
        page_range = pages[i] if i < len(pages) and pages[i] != 'all' else None
        merger.add_pdf(pdf_file, page_range)

    metadata = {}
    if title:
        metadata['/Title'] = title
    if author:
        metadata['/Author'] = author
    if subject:
        metadata['/Subject'] = subject

    if metadata:
        merger.set_metadata(metadata)
        print(f"\n{Fore.YELLOW}Metadata added:{Style.RESET_ALL}")
        for key, value in metadata.items():
            print(f"  {key}: {value}")

    print("\n" + "-" * 40)
    success = merger.merge(output)

    if success:
        print(f"\n{Fore.GREEN}✓ PDF merge completed successfully!{Style.RESET_ALL}")
        sys.exit(0)
    else:
        print(f"\n{Fore.RED}✗ PDF merge failed.{Style.RESET_ALL}")
        sys.exit(1)

if __name__ == '__main__':
    main()
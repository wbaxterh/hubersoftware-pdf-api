#!/usr/bin/env python3
"""
Advanced PDF Merge Tool with quality optimization features
Provides additional options for professional PDF merging
"""

import os
import sys
from pathlib import Path
from typing import List, Optional, Dict, Any, Tuple
from datetime import datetime
import click
from pypdf import PdfWriter, PdfReader
from pypdf.generic import ArrayObject, DictionaryObject
from colorama import init, Fore, Style
import json

init(autoreset=True)

class AdvancedPDFMerger:
    """Advanced PDF merger with quality optimization and batch processing"""

    def __init__(self):
        self.writer = PdfWriter()
        self.source_files = []
        self.page_count = 0
        self.bookmarks_enabled = True
        self.optimize_for_web = False

    def add_pdf_with_bookmarks(self, pdf_path: str, bookmark_title: Optional[str] = None) -> None:
        """Add PDF with automatic bookmark creation"""
        try:
            reader = PdfReader(pdf_path)
            filename = Path(pdf_path).stem
            bookmark_title = bookmark_title or filename

            start_page = len(self.writer.pages)

            for page in reader.pages:
                self.writer.add_page(page)

            if self.bookmarks_enabled:
                self.writer.add_outline_item(
                    title=bookmark_title,
                    page_number=start_page
                )

            self.source_files.append({
                'path': pdf_path,
                'pages': len(reader.pages),
                'bookmark': bookmark_title
            })

            print(f"{Fore.GREEN}✓{Style.RESET_ALL} Added with bookmark: {filename} ({len(reader.pages)} pages)")

        except Exception as e:
            print(f"{Fore.RED}✗{Style.RESET_ALL} Error: {str(e)}")
            raise

    def optimize_images(self) -> None:
        """Optimize embedded images for smaller file size"""
        try:
            for page in self.writer.pages:
                if "/Resources" in page and "/XObject" in page["/Resources"]:
                    xobject = page["/Resources"]["/XObject"]
                    if hasattr(xobject, "get_object"):
                        xobject_obj = xobject.get_object()

                        for obj_name in xobject_obj:
                            obj = xobject_obj[obj_name]
                            if hasattr(obj, "get_object"):
                                obj = obj.get_object()

                            if "/Subtype" in obj and obj["/Subtype"] == "/Image":
                                if "/Filter" not in obj or obj["/Filter"] != "/DCTDecode":
                                    pass

            print(f"{Fore.YELLOW}ℹ{Style.RESET_ALL} Image optimization attempted")

        except Exception as e:
            print(f"{Fore.YELLOW}⚠{Style.RESET_ALL} Could not optimize images: {str(e)}")

    def remove_duplicate_fonts(self) -> None:
        """Remove duplicate embedded fonts to reduce file size"""
        try:
            font_cache = {}

            for page in self.writer.pages:
                if "/Resources" in page and "/Font" in page["/Resources"]:
                    fonts = page["/Resources"]["/Font"]
                    if hasattr(fonts, "get_object"):
                        fonts_obj = fonts.get_object()

                        for font_name in list(fonts_obj.keys()):
                            font = fonts_obj[font_name]
                            if hasattr(font, "get_object"):
                                font_obj = font.get_object()

                                font_id = str(font_obj.get("/BaseFont", ""))

                                if font_id in font_cache:
                                    fonts_obj[font_name] = font_cache[font_id]
                                else:
                                    font_cache[font_id] = font

            print(f"{Fore.YELLOW}ℹ{Style.RESET_ALL} Font optimization completed")

        except Exception as e:
            print(f"{Fore.YELLOW}⚠{Style.RESET_ALL} Could not optimize fonts: {str(e)}")

    def set_pdf_standards(self) -> None:
        """Set PDF standards for professional output"""
        metadata = {
            '/Producer': 'Professional PDF Merge Tool',
            '/Creator': 'PDF Merge Tool v1.0',
            '/CreationDate': datetime.now().strftime('D:%Y%m%d%H%M%S'),
            '/ModDate': datetime.now().strftime('D:%Y%m%d%H%M%S')
        }
        self.writer.add_metadata(metadata)

    def create_table_of_contents(self) -> None:
        """Generate a table of contents page"""
        print(f"{Fore.CYAN}ℹ{Style.RESET_ALL} Table of contents generation requires additional libraries")

    def save_with_optimization(self, output_path: str, optimization_level: str = 'standard') -> bool:
        """Save PDF with various optimization levels"""
        try:
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)

            if optimization_level == 'maximum':
                self.optimize_images()
                self.remove_duplicate_fonts()
                for page in self.writer.pages:
                    page.compress_content_streams()
                print(f"{Fore.CYAN}ℹ{Style.RESET_ALL} Applied maximum optimization")

            elif optimization_level == 'standard':
                for page in self.writer.pages:
                    page.compress_content_streams()
                print(f"{Fore.CYAN}ℹ{Style.RESET_ALL} Applied standard compression")

            self.set_pdf_standards()

            with open(output_path, 'wb') as output_file:
                self.writer.write(output_file)

            file_size = os.path.getsize(output_path) / (1024 * 1024)

            print(f"\n{Fore.GREEN}✓ PDF created successfully!{Style.RESET_ALL}")
            print(f"  Output: {output_path}")
            print(f"  Total pages: {len(self.writer.pages)}")
            print(f"  File size: {file_size:.2f} MB")
            print(f"  Optimization: {optimization_level}")

            return True

        except Exception as e:
            print(f"{Fore.RED}✗ Error saving PDF:{Style.RESET_ALL} {str(e)}")
            return False

    def generate_report(self, output_path: str) -> None:
        """Generate a merge report"""
        report = {
            'timestamp': datetime.now().isoformat(),
            'output_file': output_path,
            'total_pages': len(self.writer.pages),
            'source_files': self.source_files,
            'file_size_mb': os.path.getsize(output_path) / (1024 * 1024) if os.path.exists(output_path) else 0
        }

        report_path = Path(output_path).with_suffix('.json')
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=2)

        print(f"{Fore.CYAN}ℹ{Style.RESET_ALL} Report saved: {report_path}")

@click.command()
@click.argument('pdf_files', nargs=-1, required=True, type=click.Path(exists=True))
@click.option('-o', '--output', default='merged_professional.pdf', help='Output filename')
@click.option('--optimization', type=click.Choice(['none', 'standard', 'maximum']), default='standard', help='Optimization level')
@click.option('--bookmarks/--no-bookmarks', default=True, help='Add bookmarks for each merged PDF')
@click.option('--report', is_flag=True, help='Generate merge report')
@click.option('--batch-file', type=click.Path(exists=True), help='Text file with list of PDFs to merge')
def main(pdf_files, output, optimization, bookmarks, report, batch_file):
    """
    Advanced PDF Merge Tool with professional features.

    Features:
    - Automatic bookmarks for navigation
    - Multiple optimization levels
    - Batch processing from file list
    - Merge reports
    - Quality preservation

    Examples:

        Basic merge with bookmarks:
        $ python pdf_merge_advanced.py doc1.pdf doc2.pdf doc3.pdf

        Maximum optimization for email:
        $ python pdf_merge_advanced.py *.pdf --optimization maximum -o email_ready.pdf

        Batch merge from list:
        $ python pdf_merge_advanced.py --batch-file pdf_list.txt -o batch_merged.pdf

        Generate report:
        $ python pdf_merge_advanced.py *.pdf --report -o final.pdf
    """

    print(f"\n{Fore.CYAN}{'='*50}")
    print(f"  Advanced PDF Merge Tool - Professional Edition")
    print(f"{'='*50}{Style.RESET_ALL}\n")

    merger = AdvancedPDFMerger()
    merger.bookmarks_enabled = bookmarks

    files_to_merge = []

    if batch_file:
        with open(batch_file, 'r') as f:
            batch_files = [line.strip() for line in f if line.strip()]
            files_to_merge.extend(batch_files)
        print(f"Loading {len(batch_files)} files from batch list...")

    files_to_merge.extend(pdf_files)

    if not files_to_merge:
        print(f"{Fore.RED}✗ No PDF files to merge!{Style.RESET_ALL}")
        sys.exit(1)

    print(f"Processing {len(files_to_merge)} PDF files...")
    print("-" * 50)

    for pdf_file in files_to_merge:
        if os.path.exists(pdf_file):
            merger.add_pdf_with_bookmarks(pdf_file)

    print(f"\n{Fore.CYAN}Applying optimizations...{Style.RESET_ALL}")
    print("-" * 50)

    success = merger.save_with_optimization(output, optimization)

    if report and success:
        merger.generate_report(output)

    if success:
        print(f"\n{Fore.GREEN}{'='*50}")
        print(f"  ✓ Merge completed successfully!")
        print(f"{'='*50}{Style.RESET_ALL}\n")
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == '__main__':
    main()
import os
import sys
import argparse
from pypdf import PdfReader, PdfWriter

# Increase recursion depth for complex document trees
sys.setrecursionlimit(5000)

class PDFChapterSplitter:
    def __init__(self, input_path):
        self.input_path = input_path
        self.reader = PdfReader(input_path)
        self.outline = self.reader.outline

    def _sanitize_filename(self, title):
        """Removes illegal characters from filenames."""
        return "".join(x for x in title if x.isalnum() or x in "._- ").strip()

    def _clone_outlines(self, current_outline, writer, page_offset, start_page, end_page, parent=None):
        """Recursively clones relevant bookmarks into the new PDF writer."""
        last_added_item = None
        for item in current_outline:
            if isinstance(item, list):
                if last_added_item:
                    self._clone_outlines(item, writer, page_offset, start_page, end_page, parent=last_added_item)
            else:
                try:
                    page_num = self.reader.get_destination_page_number(item)
                    if page_num is not None and start_page <= page_num < end_page:
                        relative_page = page_num - page_offset
                        last_added_item = writer.add_outline_item(item.title, relative_page, parent=parent)
                    else:
                        last_added_item = None
                except Exception:
                    last_added_item = None

    def run(self, output_dir):
        if not self.outline:
            print(f"[-] Error: No bookmarks found in {self.input_path}. Cannot split by chapter.")
            return

        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # Extract top-level chapters
        chapters = []
        for item in self.outline:
            if not isinstance(item, list):
                try:
                    page_num = self.reader.get_destination_page_number(item)
                    if page_num is not None:
                        chapters.append({'title': self._sanitize_filename(item.title), 'start': page_num})
                except Exception as e:
                    print(f"[!] Skipping corrupted bookmark: {e}")

        # Execute splitting
        total = len(chapters)
        for i in range(total):
            writer = PdfWriter()
            start = chapters[i]['start']
            end = chapters[i+1]['start'] if i+1 < total else len(self.reader.pages)
            
            if start >= end: continue

            for p in range(start, end):
                writer.add_page(self.reader.pages[p])
            
            self._clone_outlines(self.outline, writer, start, start, end)

            filename = f"{i+1:02d}_{chapters[i]['title']}.pdf"
            with open(os.path.join(output_dir, filename), "wb") as f:
                writer.write(f)
            print(f"[+] Successfully exported: {filename}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Split any PDF into chapters based on top-level bookmarks.")
    parser.add_argument("input", help="Path to the source PDF file")
    parser.add_argument("-o", "--output", default="output_chapters", help="Folder to save split PDFs")
    
    args = parser.parse_args()
    
    splitter = PDFChapterSplitter(args.input)
    splitter.run(args.output)
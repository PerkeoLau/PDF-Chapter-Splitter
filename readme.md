# Universal PDF Chapter Splitter

A high-performance Python utility that intelligently splits large PDF documents into individual chapters based on their internal bookmark structure. Unlike basic PDF splitters, this tool **preserves the nested outline tree** for every extracted section, making it ideal for technical manuals, academic books, and legal documents.

## Key Features

- **Smart Outline Cloning**: Retains all sub-sections, figures, and table bookmarks relevant to the specific chapter.
- **Auto Re-indexing**: Bookmark links are automatically updated to reflect the new page numbering in the split files.
- **Filename Sanitization**: Automatically cleans bookmark titles to create valid, OS-compatible filenames.
- **Deep Recursion Support**: Engineered to handle massive documents (1,000+ pages) with complex, deeply nested hierarchies.

## Installation

```bash
# Clone the repository
git clone [https://github.com/yourusername/pdf-chapter-splitter.git](https://github.com/yourusername/pdf-chapter-splitter.git)
cd pdf-chapter-splitter

# Install dependencies
pip install pypdf
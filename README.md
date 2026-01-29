# PDF to Plain Content Explainer

A NotebookLM-style document explainer that converts PDFs into plain, human-readable text with inline images.

## Features

- **PDF Content Extraction**: Extracts text, headings, and images from PDF files
- **Natural Language Rewriting**: Converts academic/formal text into clear, explanatory prose
- **Image Processing**: Automatically extracts and optimizes images from PDFs
- **Inline Image References**: Places images contextually within the text
- **Optional Diagram Generation**: Creates simple diagrams for concepts that need visualization
- **Plain Text Output**: Generates human-readable output (no JSON/YAML/structured formats)

## Installation

### Requirements

- Python 3.8 or higher
- pip package manager

### Install Dependencies

```bash
pip install PyMuPDF Pillow
```

Or install from requirements file:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
python main.py path/to/your/document.pdf
```

### With Custom Output Directory

```bash
python main.py path/to/your/document.pdf -o ./my_output
```

### Generate Additional Diagrams

```bash
python main.py path/to/your/document.pdf -d
```

### Full Options

```
usage: main.py [-h] [-o OUTPUT] [-d] pdf_path

Convert PDF to plain explainer document with inline images

positional arguments:
  pdf_path              Path to the input PDF file

optional arguments:
  -h, --help            Show this help message and exit
  -o OUTPUT, --output OUTPUT
                        Output directory (default: ./output)
  -d, --diagrams        Generate additional diagrams for visualization
```

## Output Format

The tool generates:

1. **Plain text file** (`.txt`) with:
   - Document title
   - Rewritten explanatory content
   - Inline image references: `[Image: filename.png]`

2. **Images folder** with:
   - All extracted images from the PDF
   - Optionally generated diagrams

### Example Output

```
Understanding Machine Learning

Machine learning is a method that allows computers to learn from data without being explicitly programmed. This concept describes how systems can improve their performance through experience.

[Image: figure_1.png]

The key point here is that machine learning algorithms use statistical techniques to find patterns in data. These patterns help the system make predictions or decisions based on new, unseen data.

Another important aspect is the training process. During training, the algorithm analyzes examples and adjusts its internal parameters to minimize errors.

[Image: diagram_process.png]

Building on this, we can see how different types of machine learning approaches work in various scenarios.
```

## Project Structure

```
pdf_to_plain_content/
├── ingest/              # PDF extraction module
│   ├── __init__.py
│   └── pdf_extractor.py
├── rewrite/             # Content rewriting module
│   ├── __init__.py
│   └── content_rewriter.py
├── images/              # Image processing module
│   ├── __init__.py
│   └── image_processor.py
├── output/              # Generated output files (created at runtime)
│   ├── images/          # Extracted and generated images
│   └── document_explainer.txt
├── main.py              # Main pipeline orchestrator
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## How It Works

### 1. PDF Ingestion
- Uses PyMuPDF (fitz) to extract text with formatting metadata
- Identifies headings based on font size and style
- Extracts images with position information
- Preserves logical reading order

### 2. Content Rewriting
- Simplifies academic and formal language
- Breaks content into natural paragraphs
- Maintains explanatory tone
- Ensures proper flow and structure

### 3. Image Handling
- Extracts all meaningful figures and diagrams
- Optimizes image size and format
- Places images inline at relevant positions
- Optionally generates simple diagrams for concepts

### 4. Output Generation
- Creates single plain text file
- Inserts image references inline
- Maintains human-readable format
- No structured metadata in output

## Customization

### Adjusting Image Quality

Edit `images/image_processor.py`:

```python
self.max_width = 1200      # Maximum image width
self.max_height = 1200     # Maximum image height
self.jpeg_quality = 85     # JPEG quality (1-100)
```

### Modifying Text Style

Edit `rewrite/content_rewriter.py`:

- Add transition phrases to `transition_phrases` list
- Adjust paragraph grouping in `_split_into_paragraphs()`
- Customize language simplification in `_simplify_language()`

## Limitations

- No cloud services or paid APIs
- Basic diagram generation (simple lists/flow charts)
- Content rewriting uses rule-based approach (not LLM-based)
- Works best with well-structured academic/technical PDFs

## Future Enhancements

- Integration with local LLM for better rewriting
- More sophisticated diagram generation
- Support for tables and equations
- Multi-language support
- Audio narration generation

## License

MIT License - feel free to use and modify for your needs.

## Contributing

Contributions welcome! Areas for improvement:
- Better natural language rewriting
- More diagram types
- Enhanced image placement logic
- Table extraction and formatting

## Troubleshooting

### PyMuPDF Installation Issues

If you encounter issues installing PyMuPDF:

```bash
pip install --upgrade pip
pip install PyMuPDF --upgrade
```

### Image Extraction Problems

Some PDFs use embedded images that may not extract properly. The tool will continue processing and skip problematic images.

### Memory Issues with Large PDFs

For very large PDFs (>100 pages), consider processing in batches or increasing available memory.

## Contact

For questions or issues, please open an issue on the project repository.

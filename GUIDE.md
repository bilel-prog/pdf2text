# Complete Installation and Usage Guide

## System Overview

This is a **NotebookLM-style document explainer** that converts PDF files into plain, human-readable text documents with inline images - as if you pressed Ctrl+A → Ctrl+C in the PDF and pasted it into a text editor, but with intelligent rewriting and explanations.

## What You Get

### Input
Any PDF document (research papers, textbooks, technical documents, etc.)

### Output
1. **Plain text file** with:
   - Clear, explanatory prose (no academic jargon)
   - Natural paragraph flow
   - Inline image references: `[Image: figure_1.png]`

2. **Images folder** with:
   - All figures extracted from the PDF
   - Optimized and properly formatted
   - Optional generated diagrams

### Example Output Format

```
Understanding Neural Networks

A neural network is a computational system inspired by biological brains. This concept describes how interconnected nodes process information to solve complex problems.

[Image: figure_1.png]

The key point here is that neural networks learn from examples. During training, the network adjusts internal weights to minimize prediction errors. This process allows the system to recognize patterns in new data.

Each layer in the network transforms input data in specific ways. The first layers detect simple features, while deeper layers combine these into more complex representations.

[Image: architecture_diagram.png]

Building on this, we can see how backpropagation enables the network to learn efficiently.
```

## Installation

### Step 1: Install Python

Ensure you have Python 3.8 or higher installed:

```powershell
python --version
```

If not installed, download from: https://www.python.org/downloads/

### Step 2: Install Dependencies

Navigate to the project folder and install required packages:

```powershell
cd c:\Users\KHB19\Desktop\gvid1.3\pdf_to_plain_content
pip install -r requirements.txt
```

This installs:
- **PyMuPDF** (fitz): PDF parsing and extraction
- **Pillow** (PIL): Image processing

### Step 3: Verify Installation

Run the verification script:

```powershell
python quickstart.py
```

You should see:
```
✓ All dependencies installed!
✓ Project structure verified!
✓ System ready! You can now process PDF files.
```

## Usage

### Basic Usage

```powershell
python main.py path/to/your/document.pdf
```

**Output:**
- `output/document_explainer.txt` - Main text file
- `output/images/` - Extracted images folder

### Advanced Options

#### Custom Output Location

```powershell
python main.py document.pdf -o ./my_results
```

#### Generate Additional Diagrams

Enable automatic diagram generation for processes and workflows:

```powershell
python main.py document.pdf -d
```

#### Full Command Reference

```
python main.py <pdf_file> [options]

Options:
  -h, --help            Show help message
  -o OUTPUT, --output OUTPUT
                        Custom output directory (default: ./output)
  -d, --diagrams        Generate additional diagrams where helpful
```

## Real-World Examples

### Example 1: Research Paper

```powershell
python main.py "machine_learning_paper.pdf"
```

**Result:**
- Complex academic language → Clear explanations
- Technical figures → Extracted with context
- Abstract concepts → Simple analogies

### Example 2: Technical Manual

```powershell
python main.py "user_manual.pdf" -d
```

**Result:**
- Step-by-step procedures → Natural flow
- Process diagrams → Automatically generated
- Technical terms → Simplified language

### Example 3: Lecture Notes

```powershell
python main.py "lecture_slides.pdf" -o ./lecture_notes
```

**Result:**
- Bullet points → Paragraph format
- Slide images → Contextually placed
- Abbreviated text → Full explanations

## Programmatic Usage

You can also use the pipeline in your own Python scripts:

```python
from main import PDFToPlanPipeline

# Basic usage
pipeline = PDFToPlanPipeline("document.pdf")
output_path = pipeline.run()

# With options
pipeline = PDFToPlanPipeline(
    pdf_path="document.pdf",
    output_dir="./custom_output",
    generate_diagrams=True
)
output_path = pipeline.run()

print(f"Done! Output: {output_path}")
```

## Customization

### Adjust Image Quality

Edit [images/image_processor.py](images/image_processor.py):

```python
self.max_width = 1200      # Max image width (pixels)
self.max_height = 1200     # Max image height (pixels)
self.jpeg_quality = 85     # JPEG quality (1-100)
```

### Modify Text Rewriting Style

Edit [rewrite/content_rewriter.py](rewrite/content_rewriter.py):

```python
# Add custom transition phrases
self.transition_phrases = [
    "Let's explore",
    "To understand this better",
    # Add your own...
]

# Adjust paragraph size
"sentences_per_paragraph_min": 3,
"sentences_per_paragraph_max": 5,
```

### Configure Settings

Edit [config.py](config.py) to adjust:
- Font size thresholds for heading detection
- Image optimization settings
- Content rewriting parameters
- Diagram generation rules

## Understanding the Output

### Text Structure

The output follows a natural reading flow:

1. **Title**: Extracted from PDF (largest text or first heading)
2. **Sections**: Organized by original headings
3. **Paragraphs**: 3-5 sentences each, clear and explanatory
4. **Images**: Placed immediately after relevant content

### Image References

Format: `[Image: filename.png]`

Images are referenced inline and saved in the `images/` subfolder. You can:
- View them separately
- Embed them in Markdown/HTML
- Reference them in other documents

### No Structured Metadata

Unlike other tools, this produces **pure readable text**:
- ✓ Human-readable in any text editor
- ✓ Easy to copy/paste
- ✓ Natural paragraph flow
- ✗ No JSON/YAML
- ✗ No code blocks
- ✗ No metadata tags

## Troubleshooting

### "ModuleNotFoundError: No module named 'fitz'"

**Solution:**
```powershell
pip install PyMuPDF
```

### "PDF file not found"

**Solution:**
Use absolute path or ensure you're in the correct directory:
```powershell
python main.py "C:\Users\...\document.pdf"
```

### Images not extracting

**Cause:** Some PDFs have embedded images that can't be extracted.

**Solution:** The tool will continue processing and extract what it can. Text content will still be converted.

### Memory errors with large PDFs

**Solution:**
- Process smaller PDFs (split large ones first)
- Close other applications
- Increase available RAM

### Output looks too formal

**Solution:**
The rewriting module uses rule-based simplification. For better results:
1. Edit `rewrite/content_rewriter.py`
2. Adjust `_simplify_language()` method
3. Add more replacement rules

## Best Practices

### For Best Results

1. **Use clean PDFs**: PDFs with clear text (not scanned images)
2. **Well-structured content**: Documents with proper headings
3. **Good image quality**: High-resolution figures in source PDF

### When to Use Diagram Generation

Enable `-d` flag when processing:
- Process descriptions
- Workflow documents
- Architectural overviews
- Step-by-step tutorials

### When NOT to Use

This tool works best with **structured documents**. Less ideal for:
- Image-heavy PDFs with minimal text
- Scanned documents (OCR needed first)
- Highly formatted documents (tables, complex layouts)
- Non-English PDFs (currently English-optimized)

## File Structure Reference

```
pdf_to_plain_content/
│
├── main.py                 # Main entry point - run this
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── quickstart.py          # Verification script
├── example_usage.py       # Usage examples
├── README.md              # Documentation
│
├── ingest/                # PDF extraction module
│   ├── __init__.py
│   └── pdf_extractor.py   # PDF parsing logic
│
├── rewrite/               # Content rewriting module
│   ├── __init__.py
│   └── content_rewriter.py # Text transformation
│
├── images/                # Image processing module
│   ├── __init__.py
│   └── image_processor.py # Image handling & generation
│
└── output/                # Generated output (created at runtime)
    ├── document_explainer.txt
    └── images/
        ├── figure_1.png
        ├── figure_2.png
        └── ...
```

## Technical Details

### Technologies Used

- **PyMuPDF (fitz)**: Fast PDF parsing, supports text extraction with formatting metadata
- **Pillow (PIL)**: Image processing, optimization, and simple diagram generation
- **Pure Python**: No external services, fully offline

### Processing Pipeline

1. **Extract** → Read PDF, identify structure (headings, text, images)
2. **Process** → Optimize images, classify content blocks
3. **Rewrite** → Transform text into explanatory prose
4. **Assemble** → Combine text and image references
5. **Output** → Save as plain text file

### Performance

- **Small PDFs** (10-20 pages): ~5-10 seconds
- **Medium PDFs** (50-100 pages): ~20-40 seconds
- **Large PDFs** (200+ pages): ~1-2 minutes

Times vary based on image count and system performance.

## Future Enhancements

Potential improvements (not yet implemented):

- [ ] Local LLM integration for better rewriting
- [ ] OCR support for scanned PDFs
- [ ] Table extraction and formatting
- [ ] Multi-language support
- [ ] Audio narration generation
- [ ] Interactive diagram creation
- [ ] Equation rendering

## Getting Help

1. **Check documentation**: Review this guide
2. **Run verification**: `python quickstart.py`
3. **Try examples**: See `example_usage.py`
4. **Review output**: Check console messages for errors

## License

MIT License - Free to use and modify.

---

**Ready to start?**

```powershell
python main.py your_document.pdf
```

Happy converting! 🚀

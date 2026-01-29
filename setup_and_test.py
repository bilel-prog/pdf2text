#!/usr/bin/env python3
"""
Complete setup and test script.
Verifies installation and demonstrates capabilities.
"""

import sys
from pathlib import Path


class Colors:
    """ANSI color codes for terminal output."""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'


def print_header(text):
    """Print a formatted header."""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}")
    print(f"{text}")
    print(f"{'='*60}{Colors.END}\n")


def print_success(text):
    """Print success message."""
    print(f"{Colors.GREEN}✓ {text}{Colors.END}")


def print_error(text):
    """Print error message."""
    print(f"{Colors.RED}✗ {text}{Colors.END}")


def print_warning(text):
    """Print warning message."""
    print(f"{Colors.YELLOW}⚠ {text}{Colors.END}")


def check_python_version():
    """Check if Python version is adequate."""
    print("Checking Python version...")
    
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print_success(f"Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print_error(f"Python {version.major}.{version.minor}.{version.micro} (need 3.8+)")
        return False


def check_dependencies():
    """Check if required dependencies are installed."""
    print("\nChecking dependencies...")
    
    all_installed = True
    
    # Check PyMuPDF
    try:
        import fitz
        version = fitz.version
        print_success(f"PyMuPDF (fitz) {version[0]}")
    except ImportError:
        print_error("PyMuPDF not installed")
        all_installed = False
    
    # Check Pillow
    try:
        from PIL import Image
        import PIL
        print_success(f"Pillow (PIL) {PIL.__version__}")
    except ImportError:
        print_error("Pillow not installed")
        all_installed = False
    
    return all_installed


def verify_project_structure():
    """Verify all required files and folders exist."""
    print("\nVerifying project structure...")
    
    required_structure = {
        "folders": ["ingest", "rewrite", "images", "output"],
        "files": [
            "main.py",
            "config.py",
            "requirements.txt",
            "ingest/__init__.py",
            "ingest/pdf_extractor.py",
            "rewrite/__init__.py",
            "rewrite/content_rewriter.py",
            "images/__init__.py",
            "images/image_processor.py"
        ]
    }
    
    all_good = True
    
    for folder in required_structure["folders"]:
        if Path(folder).exists():
            print_success(f"Folder: {folder}/")
        else:
            print_error(f"Folder missing: {folder}/")
            all_good = False
    
    for file in required_structure["files"]:
        if Path(file).exists():
            print_success(f"File: {file}")
        else:
            print_error(f"File missing: {file}")
            all_good = False
    
    return all_good


def test_imports():
    """Test if modules can be imported."""
    print("\nTesting module imports...")
    
    all_good = True
    
    try:
        from ingest import PDFExtractor
        print_success("PDFExtractor imported")
    except Exception as e:
        print_error(f"PDFExtractor import failed: {e}")
        all_good = False
    
    try:
        from rewrite import ContentRewriter
        print_success("ContentRewriter imported")
    except Exception as e:
        print_error(f"ContentRewriter import failed: {e}")
        all_good = False
    
    try:
        from images import ImageProcessor
        print_success("ImageProcessor imported")
    except Exception as e:
        print_error(f"ImageProcessor import failed: {e}")
        all_good = False
    
    return all_good


def show_usage_examples():
    """Display usage examples."""
    print_header("USAGE EXAMPLES")
    
    examples = [
        ("Basic usage", "python main.py document.pdf"),
        ("Custom output", "python main.py document.pdf -o ./my_output"),
        ("With diagrams", "python main.py document.pdf -d"),
        ("Batch processing", "python batch_process.py ./pdf_folder"),
        ("See demo", "python demo.py"),
        ("Get help", "python main.py -h"),
    ]
    
    for description, command in examples:
        print(f"  {Colors.BOLD}{description}:{Colors.END}")
        print(f"    {Colors.YELLOW}{command}{Colors.END}\n")


def show_project_info():
    """Display project information."""
    print_header("PROJECT INFORMATION")
    
    info = {
        "Project": "PDF to Plain Content Explainer",
        "Purpose": "NotebookLM-style document converter",
        "Input": "PDF documents",
        "Output": "Plain text with inline image references",
        "Language": "Python 3.8+",
        "Dependencies": "PyMuPDF, Pillow",
        "License": "MIT"
    }
    
    for key, value in info.items():
        print(f"  {Colors.BOLD}{key}:{Colors.END} {value}")


def show_features():
    """Display key features."""
    print_header("KEY FEATURES")
    
    features = [
        "Extract text, headings, and images from PDFs",
        "Rewrite content into clear, explanatory prose",
        "Optimize and place images inline",
        "Generate simple diagrams (optional)",
        "Pure plain text output (no JSON/YAML)",
        "Offline processing (no APIs needed)",
        "Batch processing support",
        "Fully customizable"
    ]
    
    for feature in features:
        print(f"  {Colors.GREEN}✓{Colors.END} {feature}")


def main():
    """Run complete setup verification."""
    print_header("PDF TO PLAIN CONTENT EXPLAINER - SETUP VERIFICATION")
    
    # Show project info
    show_project_info()
    show_features()
    
    print_header("SYSTEM CHECKS")
    
    # Run checks
    checks = [
        ("Python version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Project structure", verify_project_structure),
        ("Module imports", test_imports)
    ]
    
    results = []
    for name, check_func in checks:
        result = check_func()
        results.append((name, result))
    
    # Summary
    print_header("VERIFICATION SUMMARY")
    
    all_passed = all(result for _, result in results)
    
    for name, result in results:
        if result:
            print_success(f"{name}: PASSED")
        else:
            print_error(f"{name}: FAILED")
    
    if all_passed:
        print(f"\n{Colors.GREEN}{Colors.BOLD}✓ ALL CHECKS PASSED!{Colors.END}")
        print(f"\n{Colors.BOLD}System is ready to process PDFs.{Colors.END}")
        
        show_usage_examples()
        
        print_header("NEXT STEPS")
        print("  1. Place a PDF file in this directory")
        print("  2. Run: python main.py your_document.pdf")
        print("  3. Find output in ./output/ folder")
        print("\n  Or try the demo first:")
        print("  → python demo.py")
        
        print(f"\n{Colors.GREEN}Happy converting! 🚀{Colors.END}\n")
        return 0
        
    else:
        print(f"\n{Colors.RED}{Colors.BOLD}✗ SOME CHECKS FAILED{Colors.END}")
        print("\nPlease fix the issues above before proceeding.")
        
        if not check_dependencies():
            print(f"\n{Colors.YELLOW}To install dependencies:{Colors.END}")
            print("  pip install -r requirements.txt")
        
        print()
        return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Interrupted by user{Colors.END}")
        sys.exit(130)

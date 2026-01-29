"""
Quick start test script - verifies installation and creates a sample output.
"""

import sys
from pathlib import Path


def check_dependencies():
    """Check if required dependencies are installed."""
    print("Checking dependencies...")
    
    missing = []
    
    try:
        import fitz
        print("  ✓ PyMuPDF (fitz) installed")
    except ImportError:
        print("  ✗ PyMuPDF not found")
        missing.append("PyMuPDF")
    
    try:
        from PIL import Image
        print("  ✓ Pillow (PIL) installed")
    except ImportError:
        print("  ✗ Pillow not found")
        missing.append("Pillow")
    
    if missing:
        print(f"\n❌ Missing dependencies: {', '.join(missing)}")
        print("\nInstall them with:")
        print("  pip install -r requirements.txt")
        return False
    
    print("\n✓ All dependencies installed!")
    return True


def verify_structure():
    """Verify project structure is correct."""
    print("\nVerifying project structure...")
    
    required_dirs = [
        "ingest",
        "rewrite",
        "images",
        "output"
    ]
    
    required_files = [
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
    
    all_good = True
    
    for dir_name in required_dirs:
        if Path(dir_name).exists():
            print(f"  ✓ {dir_name}/ found")
        else:
            print(f"  ✗ {dir_name}/ missing")
            all_good = False
    
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"  ✓ {file_path} found")
        else:
            print(f"  ✗ {file_path} missing")
            all_good = False
    
    if all_good:
        print("\n✓ Project structure verified!")
    else:
        print("\n❌ Some files or directories are missing")
    
    return all_good


def create_sample_instructions():
    """Create instructions for using the tool."""
    print("\n" + "="*60)
    print("PDF to Plain Content - Ready to Use!")
    print("="*60)
    
    print("\nQuick Start:")
    print("  1. Place your PDF file in this directory")
    print("  2. Run: python main.py your_document.pdf")
    print("  3. Find output in: ./output/")
    
    print("\nOptions:")
    print("  • Custom output: python main.py file.pdf -o ./my_output")
    print("  • With diagrams: python main.py file.pdf -d")
    print("  • Help: python main.py -h")
    
    print("\nExample:")
    print("  python main.py research_paper.pdf")
    
    print("\nOutput will include:")
    print("  • Plain text file with explanatory content")
    print("  • Images folder with extracted figures")
    print("  • Inline image references in the text")
    
    print("\n" + "="*60)


def main():
    """Run all checks and display instructions."""
    print("PDF to Plain Content Explainer - Setup Verification")
    print("="*60 + "\n")
    
    # Check dependencies
    deps_ok = check_dependencies()
    
    # Verify structure
    structure_ok = verify_structure()
    
    # Show instructions
    if deps_ok and structure_ok:
        create_sample_instructions()
        print("\n✓ System ready! You can now process PDF files.")
        return 0
    else:
        print("\n❌ Setup incomplete. Please fix the issues above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())

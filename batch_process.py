"""
Batch processing script - process multiple PDFs at once.
"""

import sys
from pathlib import Path
from main import PDFToPlanPipeline


def process_folder(input_folder: str, output_folder: str = None, generate_diagrams: bool = False):
    """
    Process all PDF files in a folder.
    
    Args:
        input_folder: Folder containing PDF files
        output_folder: Base output folder (creates subfolders per PDF)
        generate_diagrams: Whether to generate additional diagrams
    """
    input_path = Path(input_folder)
    
    if not input_path.exists():
        print(f"❌ Error: Folder not found: {input_folder}")
        return
    
    # Find all PDF files
    pdf_files = list(input_path.glob("*.pdf"))
    
    if not pdf_files:
        print(f"❌ No PDF files found in: {input_folder}")
        return
    
    print(f"\n{'='*60}")
    print(f"BATCH PROCESSING: {len(pdf_files)} PDF files")
    print(f"{'='*60}\n")
    
    # Set output base folder
    if output_folder:
        output_base = Path(output_folder)
    else:
        output_base = Path("./batch_output")
    
    output_base.mkdir(parents=True, exist_ok=True)
    
    # Process each PDF
    results = []
    
    for idx, pdf_file in enumerate(pdf_files, 1):
        print(f"\n[{idx}/{len(pdf_files)}] Processing: {pdf_file.name}")
        print("-" * 60)
        
        # Create output folder for this PDF
        pdf_output_dir = output_base / pdf_file.stem
        
        try:
            # Create pipeline
            pipeline = PDFToPlanPipeline(
                pdf_path=str(pdf_file),
                output_dir=str(pdf_output_dir),
                generate_diagrams=generate_diagrams
            )
            
            # Run pipeline
            output_path = pipeline.run()
            
            results.append({
                "pdf": pdf_file.name,
                "status": "✅ Success",
                "output": str(output_path)
            })
            
        except Exception as e:
            print(f"\n❌ Error: {e}")
            results.append({
                "pdf": pdf_file.name,
                "status": f"❌ Failed: {str(e)[:50]}...",
                "output": None
            })
    
    # Print summary
    print("\n" + "="*60)
    print("BATCH PROCESSING SUMMARY")
    print("="*60 + "\n")
    
    successful = sum(1 for r in results if "Success" in r["status"])
    failed = len(results) - successful
    
    print(f"Total PDFs: {len(results)}")
    print(f"✅ Successful: {successful}")
    print(f"❌ Failed: {failed}")
    
    print("\nDetailed Results:")
    print("-" * 60)
    for result in results:
        print(f"{result['status']} - {result['pdf']}")
        if result['output']:
            print(f"   → {result['output']}")
    
    print("\n" + "="*60)
    print(f"Output location: {output_base}")
    print("="*60 + "\n")


def main():
    """Command-line interface for batch processing."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Batch process multiple PDFs into plain explainer documents"
    )
    
    parser.add_argument(
        "input_folder",
        help="Folder containing PDF files to process"
    )
    
    parser.add_argument(
        "-o", "--output",
        help="Base output folder (default: ./batch_output)",
        default=None
    )
    
    parser.add_argument(
        "-d", "--diagrams",
        help="Generate additional diagrams for visualization",
        action="store_true"
    )
    
    args = parser.parse_args()
    
    try:
        process_folder(
            input_folder=args.input_folder,
            output_folder=args.output,
            generate_diagrams=args.diagrams
        )
        return 0
        
    except Exception as e:
        print(f"\n❌ Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())

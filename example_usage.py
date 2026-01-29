"""
Example script showing how to use the PDF to Plain Content pipeline.
"""

from pathlib import Path
from main import PDFToPlanPipeline


def example_basic_usage():
    """Example: Basic usage with default settings."""
    
    pdf_path = "sample.pdf"  # Replace with your PDF path
    
    pipeline = PDFToPlanPipeline(pdf_path)
    output_path = pipeline.run()
    
    print(f"\nOutput saved to: {output_path}")


def example_with_diagrams():
    """Example: Generate additional diagrams."""
    
    pdf_path = "sample.pdf"  # Replace with your PDF path
    
    pipeline = PDFToPlanPipeline(
        pdf_path=pdf_path,
        generate_diagrams=True
    )
    
    output_path = pipeline.run()
    
    print(f"\nOutput saved to: {output_path}")


def example_custom_output():
    """Example: Specify custom output directory."""
    
    pdf_path = "sample.pdf"  # Replace with your PDF path
    output_dir = "./my_custom_output"
    
    pipeline = PDFToPlanPipeline(
        pdf_path=pdf_path,
        output_dir=output_dir,
        generate_diagrams=True
    )
    
    output_path = pipeline.run()
    
    print(f"\nOutput saved to: {output_path}")
    print(f"Images in: {output_dir}/images/")


def example_batch_processing():
    """Example: Process multiple PDFs."""
    
    pdf_folder = Path("./pdfs")  # Folder with multiple PDFs
    output_base = Path("./batch_output")
    
    for pdf_file in pdf_folder.glob("*.pdf"):
        print(f"\n{'='*60}")
        print(f"Processing: {pdf_file.name}")
        print('='*60)
        
        # Create output folder for this PDF
        output_dir = output_base / pdf_file.stem
        
        try:
            pipeline = PDFToPlanPipeline(
                pdf_path=str(pdf_file),
                output_dir=str(output_dir)
            )
            
            output_path = pipeline.run()
            
        except Exception as e:
            print(f"Error processing {pdf_file.name}: {e}")
            continue


if __name__ == "__main__":
    # Run the basic example
    # Uncomment the example you want to try
    
    print("PDF to Plain Content - Example Usage")
    print("="*60)
    
    # Example 1: Basic usage
    # example_basic_usage()
    
    # Example 2: With diagram generation
    # example_with_diagrams()
    
    # Example 3: Custom output directory
    # example_custom_output()
    
    # Example 4: Batch processing
    # example_batch_processing()
    
    print("\nTo use these examples, uncomment one of the example function calls above")
    print("and replace 'sample.pdf' with your actual PDF file path.")

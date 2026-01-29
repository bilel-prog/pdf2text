"""
Main Pipeline
Orchestrates the PDF-to-plain-content conversion process.
"""

import sys
from pathlib import Path
from typing import Optional
import argparse

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from ingest import PDFExtractor
from rewrite import ContentRewriter
from images import ImageProcessor


class PDFToPlanPipeline:
    """Main pipeline for converting PDF to plain explainer content."""
    
    def __init__(
        self,
        pdf_path: str,
        output_dir: Optional[str] = None,
        generate_diagrams: bool = False
    ):
        """
        Initialize the pipeline.
        
        Args:
            pdf_path: Path to input PDF file
            output_dir: Directory for output (default: ./output)
            generate_diagrams: Whether to generate additional diagrams
        """
        self.pdf_path = Path(pdf_path)
        
        if not self.pdf_path.exists():
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")
        
        # Set output directory
        if output_dir:
            self.output_dir = Path(output_dir)
        else:
            self.output_dir = Path(__file__).parent / "output"
        
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Image directory
        self.image_dir = self.output_dir / "images"
        self.image_dir.mkdir(parents=True, exist_ok=True)
        
        # Settings
        self.generate_diagrams = generate_diagrams
        
        # Initialize components
        self.extractor = None
        self.rewriter = ContentRewriter()
        self.image_processor = ImageProcessor(self.image_dir)
    
    def run(self) -> Path:
        """
        Run the complete pipeline.
        
        Returns:
            Path to the generated output file
        """
        print(f"Processing PDF: {self.pdf_path.name}")
        print("-" * 60)
        
        # Step 1: Extract content from PDF
        print("Step 1: Extracting content from PDF...")
        structured_content, images = self._extract_pdf_content()
        print(f"  ✓ Extracted {len(structured_content.get('sections', []))} sections")
        print(f"  ✓ Extracted {len(images)} images")
        
        # Step 2: Process images
        print("\nStep 2: Processing images...")
        processed_images = self.image_processor.process_extracted_images(images)
        print(f"  ✓ Processed {len(processed_images)} images")
        
        # Step 3: Generate additional diagrams if needed
        if self.generate_diagrams:
            print("\nStep 3: Checking for diagram opportunities...")
            additional_images = self._generate_helpful_diagrams(structured_content)
            processed_images.extend(additional_images)
            print(f"  ✓ Generated {len(additional_images)} additional diagrams")
        
        # Step 4: Rewrite content
        print("\nStep 4: Rewriting content into explainer format...")
        plain_text = self.rewriter.create_natural_document(
            structured_content,
            processed_images
        )
        print(f"  ✓ Generated {len(plain_text.split())} words")
        
        # Step 5: Save output
        print("\nStep 5: Saving output...")
        output_path = self._save_output(plain_text)
        print(f"  ✓ Saved to: {output_path}")
        
        print("\n" + "=" * 60)
        print("✓ Conversion complete!")
        print(f"Output file: {output_path}")
        print(f"Images folder: {self.image_dir}")
        print("=" * 60)
        
        return output_path
    
    def _extract_pdf_content(self):
        """Extract structured content and images from PDF."""
        with PDFExtractor(self.pdf_path) as extractor:
            self.extractor = extractor
            structured_content, images = extractor.extract_all(self.image_dir)
        
        return structured_content, images
    
    def _generate_helpful_diagrams(self, structured_content: dict) -> list:
        """Generate additional diagrams where they would be helpful."""
        additional_images = []
        diagram_keywords = ["process", "architecture", "workflow", "steps"]
        
        for section_idx, section in enumerate(structured_content.get("sections", [])):
            # Combine section text
            section_text = section.get("heading", "") + " "
            section_text += " ".join([block["text"] for block in section.get("content", [])])
            
            # Check if diagram would be helpful
            if self.image_processor.should_generate_diagram(section_text, diagram_keywords):
                # Extract elements for diagram
                elements = self.image_processor.extract_diagram_elements(section_text)
                
                if elements:
                    # Generate diagram
                    heading = section.get("heading", f"Section {section_idx + 1}")
                    filename = f"diagram_{section_idx + 1}.png"
                    
                    diagram_path = self.image_processor.generate_simple_diagram(
                        title=heading,
                        elements=elements,
                        filename=filename,
                        diagram_type="flow" if "process" in section_text.lower() else "list"
                    )
                    
                    if diagram_path:
                        additional_images.append({
                            "page": section.get("page", 0),
                            "filename": filename,
                            "filepath": str(diagram_path),
                            "position_y": 0,
                            "generated": True
                        })
        
        return additional_images
    
    def _save_output(self, content: str) -> Path:
        """Save the output to a text file."""
        # Generate output filename
        output_filename = self.pdf_path.stem + "_explainer.txt"
        output_path = self.output_dir / output_filename
        
        # Save content
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return output_path


def main():
    """Command-line interface."""
    parser = argparse.ArgumentParser(
        description="Convert PDF to plain explainer document with inline images"
    )
    
    parser.add_argument(
        "pdf_path",
        help="Path to the input PDF file"
    )
    
    parser.add_argument(
        "-o", "--output",
        help="Output directory (default: ./output)",
        default=None
    )
    
    parser.add_argument(
        "-d", "--diagrams",
        help="Generate additional diagrams for visualization",
        action="store_true"
    )
    
    args = parser.parse_args()
    
    try:
        # Create and run pipeline
        pipeline = PDFToPlanPipeline(
            pdf_path=args.pdf_path,
            output_dir=args.output,
            generate_diagrams=args.diagrams
        )
        
        output_path = pipeline.run()
        
        return 0
        
    except Exception as e:
        print(f"\n❌ Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())

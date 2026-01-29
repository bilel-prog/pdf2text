"""
PDF Extraction Module
Extracts text, headings, and images from PDF files.
"""

import io
from pathlib import Path
from typing import List, Dict, Tuple
import fitz  # PyMuPDF
from PIL import Image


class PDFExtractor:
    """Extract content from PDF files."""
    
    def __init__(self, pdf_path: str):
        """
        Initialize the PDF extractor.
        
        Args:
            pdf_path: Path to the PDF file
        """
        self.pdf_path = Path(pdf_path)
        self.doc = None
        self.content_blocks = []
        
    def open(self):
        """Open the PDF document."""
        self.doc = fitz.open(self.pdf_path)
        return self
    
    def close(self):
        """Close the PDF document."""
        if self.doc:
            self.doc.close()
    
    def __enter__(self):
        """Context manager entry."""
        return self.open()
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
    
    def extract_text_blocks(self) -> List[Dict]:
        """
        Extract text blocks with metadata (position, font size, etc.).
        
        Returns:
            List of text blocks with metadata
        """
        blocks = []
        
        for page_num, page in enumerate(self.doc):
            # Get text blocks with details
            text_dict = page.get_text("dict")
            
            for block in text_dict["blocks"]:
                if block["type"] == 0:  # Text block
                    for line in block.get("lines", []):
                        for span in line.get("spans", []):
                            text = span["text"].strip()
                            if text:
                                blocks.append({
                                    "page": page_num + 1,
                                    "text": text,
                                    "font_size": span["size"],
                                    "font": span["font"],
                                    "bbox": span["bbox"],
                                    "type": self._classify_text_type(span)
                                })
        
        return blocks
    
    def _classify_text_type(self, span: Dict) -> str:
        """
        Classify text as heading, subheading, or body.
        
        Args:
            span: Text span with font information
            
        Returns:
            Text type classification
        """
        font_size = span["size"]
        font_name = span["font"].lower()
        
        # Heuristic classification based on font size
        if font_size > 16:
            return "title"
        elif font_size > 13:
            return "heading"
        elif font_size > 11:
            return "subheading"
        elif "bold" in font_name or "heavy" in font_name:
            return "emphasis"
        else:
            return "body"
    
    def extract_images(self, output_dir: Path) -> List[Dict]:
        """
        Extract images from the PDF and save them.
        
        Args:
            output_dir: Directory to save extracted images
            
        Returns:
            List of image metadata
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        image_list = []
        image_counter = 0
        
        for page_num, page in enumerate(self.doc):
            # Get images on the page
            image_instances = page.get_images()
            
            for img_index, img in enumerate(image_instances):
                xref = img[0]
                
                # Extract image data
                base_image = self.doc.extract_image(xref)
                image_bytes = base_image["image"]
                image_ext = base_image["ext"]
                
                # Create unique filename
                image_counter += 1
                filename = f"figure_{image_counter}.{image_ext}"
                filepath = output_dir / filename
                
                # Save image
                with open(filepath, "wb") as img_file:
                    img_file.write(image_bytes)
                
                # Get image dimensions and position
                try:
                    with Image.open(io.BytesIO(image_bytes)) as pil_img:
                        width, height = pil_img.size
                except:
                    width, height = 0, 0
                
                # Get position on page
                img_rect = page.get_image_rects(xref)
                bbox = img_rect[0] if img_rect else None
                
                image_list.append({
                    "page": page_num + 1,
                    "filename": filename,
                    "filepath": str(filepath),
                    "width": width,
                    "height": height,
                    "bbox": bbox,
                    "position_y": bbox.y0 if bbox else 0
                })
        
        return image_list
    
    def extract_structured_content(self) -> Dict:
        """
        Extract all content in a structured format.
        
        Returns:
            Dictionary with text blocks and metadata
        """
        blocks = self.extract_text_blocks()
        
        # Group into logical sections
        structured = {
            "title": self._extract_title(blocks),
            "sections": self._group_into_sections(blocks),
            "metadata": {
                "page_count": len(self.doc),
                "filename": self.pdf_path.name
            }
        }
        
        return structured
    
    def _extract_title(self, blocks: List[Dict]) -> str:
        """Extract the document title (first title-type block)."""
        for block in blocks:
            if block["type"] == "title":
                return block["text"]
        
        # Fallback: use first heading or large text
        for block in blocks[:10]:
            if block["type"] in ["title", "heading"] and len(block["text"]) > 5:
                return block["text"]
        
        return "Untitled Document"
    
    def _group_into_sections(self, blocks: List[Dict]) -> List[Dict]:
        """
        Group text blocks into logical sections based on headings.
        
        Args:
            blocks: List of text blocks
            
        Returns:
            List of sections with headings and content
        """
        sections = []
        current_section = None
        
        for block in blocks:
            if block["type"] in ["heading", "subheading"]:
                # Start new section
                if current_section:
                    sections.append(current_section)
                
                current_section = {
                    "heading": block["text"],
                    "heading_type": block["type"],
                    "page": block["page"],
                    "content": []
                }
            elif current_section:
                # Add to current section
                current_section["content"].append(block)
            else:
                # Create initial section if no heading found yet
                current_section = {
                    "heading": "",
                    "heading_type": "none",
                    "page": block["page"],
                    "content": [block]
                }
        
        # Add last section
        if current_section:
            sections.append(current_section)
        
        return sections
    
    def get_page_text(self, page_num: int) -> str:
        """Get plain text from a specific page."""
        if 0 <= page_num < len(self.doc):
            return self.doc[page_num].get_text()
        return ""
    
    def extract_all(self, image_output_dir: Path) -> Tuple[Dict, List[Dict]]:
        """
        Extract all content: text structure and images.
        
        Args:
            image_output_dir: Directory to save images
            
        Returns:
            Tuple of (structured_content, image_list)
        """
        structured_content = self.extract_structured_content()
        images = self.extract_images(image_output_dir)
        
        return structured_content, images

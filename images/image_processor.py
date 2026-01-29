"""
Image Processing Module
Handles image extraction, optimization, and optional generation.
"""

from pathlib import Path
from typing import List, Dict, Optional, Tuple
from PIL import Image, ImageDraw, ImageFont
import io


class ImageProcessor:
    """Process and manage images for the document."""
    
    def __init__(self, output_dir: Path):
        """
        Initialize the image processor.
        
        Args:
            output_dir: Directory to save processed images
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Image quality settings
        self.max_width = 1200
        self.max_height = 1200
        self.jpeg_quality = 85
    
    def optimize_image(self, image_path: Path) -> Path:
        """
        Optimize an image for document inclusion.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            Path to the optimized image
        """
        try:
            with Image.open(image_path) as img:
                # Convert to RGB if necessary
                if img.mode in ('RGBA', 'LA', 'P'):
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'P':
                        img = img.convert('RGBA')
                    background.paste(img, mask=img.split()[-1] if 'A' in img.mode else None)
                    img = background
                elif img.mode != 'RGB':
                    img = img.convert('RGB')
                
                # Resize if too large
                if img.width > self.max_width or img.height > self.max_height:
                    img.thumbnail((self.max_width, self.max_height), Image.Resampling.LANCZOS)
                
                # Save optimized version
                optimized_path = self.output_dir / image_path.name
                
                if image_path.suffix.lower() in ['.png', '.bmp', '.tiff']:
                    # Convert to JPEG for better compression
                    optimized_path = optimized_path.with_suffix('.jpg')
                    img.save(optimized_path, 'JPEG', quality=self.jpeg_quality, optimize=True)
                else:
                    img.save(optimized_path, quality=self.jpeg_quality, optimize=True)
                
                return optimized_path
                
        except Exception as e:
            print(f"Warning: Could not optimize image {image_path}: {e}")
            return image_path
    
    def process_extracted_images(self, image_list: List[Dict]) -> List[Dict]:
        """
        Process all extracted images.
        
        Args:
            image_list: List of extracted image metadata
            
        Returns:
            Updated list with processed image info
        """
        processed_images = []
        
        for img_info in image_list:
            filepath = Path(img_info["filepath"])
            
            # Optimize the image
            optimized_path = self.optimize_image(filepath)
            
            # Update metadata
            img_info["filepath"] = str(optimized_path)
            img_info["filename"] = optimized_path.name
            
            processed_images.append(img_info)
        
        return processed_images
    
    def generate_simple_diagram(
        self,
        title: str,
        elements: List[str],
        filename: str,
        diagram_type: str = "list"
    ) -> Optional[Path]:
        """
        Generate a simple diagram to illustrate a concept.
        
        Args:
            title: Diagram title
            elements: List of elements to display
            filename: Output filename
            diagram_type: Type of diagram (list, flow, hierarchy)
            
        Returns:
            Path to generated diagram or None if failed
        """
        try:
            # Create a simple diagram
            width = 800
            height = 100 + len(elements) * 60
            
            # Create image
            img = Image.new('RGB', (width, height), 'white')
            draw = ImageDraw.Draw(img)
            
            # Try to use a nice font, fall back to default
            try:
                title_font = ImageFont.truetype("arial.ttf", 24)
                text_font = ImageFont.truetype("arial.ttf", 18)
            except:
                title_font = ImageFont.load_default()
                text_font = ImageFont.load_default()
            
            # Draw title
            draw.text((20, 20), title, fill='black', font=title_font)
            
            # Draw elements based on type
            if diagram_type == "list":
                self._draw_list_diagram(draw, elements, text_font, 70)
            elif diagram_type == "flow":
                self._draw_flow_diagram(draw, elements, text_font, 70)
            else:
                self._draw_list_diagram(draw, elements, text_font, 70)
            
            # Save diagram
            output_path = self.output_dir / filename
            img.save(output_path, 'PNG')
            
            return output_path
            
        except Exception as e:
            print(f"Warning: Could not generate diagram: {e}")
            return None
    
    def _draw_list_diagram(
        self,
        draw: ImageDraw.ImageDraw,
        elements: List[str],
        font: ImageFont.ImageFont,
        start_y: int
    ):
        """Draw a simple list diagram."""
        y = start_y
        
        for i, element in enumerate(elements):
            # Draw bullet point
            draw.ellipse([30, y + 5, 40, y + 15], fill='black')
            
            # Draw text
            draw.text((50, y), f"{element}", fill='black', font=font)
            
            y += 50
    
    def _draw_flow_diagram(
        self,
        draw: ImageDraw.ImageDraw,
        elements: List[str],
        font: ImageFont.ImageFont,
        start_y: int
    ):
        """Draw a simple flow diagram with boxes and arrows."""
        y = start_y
        box_width = 200
        box_height = 40
        x_center = 400
        
        for i, element in enumerate(elements):
            # Draw box
            box_x1 = x_center - box_width // 2
            box_y1 = y
            box_x2 = x_center + box_width // 2
            box_y2 = y + box_height
            
            draw.rectangle([box_x1, box_y1, box_x2, box_y2], outline='black', width=2)
            
            # Draw text (centered)
            text_bbox = draw.textbbox((0, 0), element, font=font)
            text_width = text_bbox[2] - text_bbox[0]
            text_x = x_center - text_width // 2
            text_y = y + (box_height - (text_bbox[3] - text_bbox[1])) // 2
            
            draw.text((text_x, text_y), element, fill='black', font=font)
            
            # Draw arrow to next element
            if i < len(elements) - 1:
                arrow_y = y + box_height + 10
                draw.line([x_center, y + box_height, x_center, arrow_y], fill='black', width=2)
                # Arrow head
                draw.polygon([
                    (x_center - 5, arrow_y - 5),
                    (x_center + 5, arrow_y - 5),
                    (x_center, arrow_y)
                ], fill='black')
            
            y += box_height + 30
    
    def should_generate_diagram(self, section_text: str, keywords: List[str]) -> bool:
        """
        Determine if a diagram should be generated for a section.
        
        Args:
            section_text: Text of the section
            keywords: Keywords that suggest visualization would help
            
        Returns:
            True if diagram should be generated
        """
        text_lower = section_text.lower()
        
        # Check for diagram-friendly keywords
        diagram_indicators = [
            "steps", "process", "stages", "phases", "components",
            "architecture", "structure", "hierarchy", "workflow",
            "sequence", "procedure", "algorithm"
        ]
        
        # Check if text contains list-like structure
        has_list = any(indicator in text_lower for indicator in ["first", "second", "third", "finally"])
        has_enumeration = bool(re.search(r'\d+\.\s+', section_text))
        
        # Check for specific keywords
        has_keywords = any(keyword.lower() in text_lower for keyword in keywords)
        
        # Only generate if there's a clear need
        return (has_keywords and (has_list or has_enumeration)) or \
               (has_list and any(ind in text_lower for ind in diagram_indicators))
    
    def extract_diagram_elements(self, section_text: str) -> List[str]:
        """
        Extract elements from text that should be in a diagram.
        
        Args:
            section_text: Text to analyze
            
        Returns:
            List of elements to include in diagram
        """
        elements = []
        
        # Look for numbered lists
        import re
        numbered_pattern = r'(\d+)\.\s+([^\n\.]+)'
        matches = re.findall(numbered_pattern, section_text)
        
        if matches:
            elements = [match[1].strip() for match in matches]
        else:
            # Look for bullet-like structure
            sentences = section_text.split('.')
            for sentence in sentences:
                sentence = sentence.strip()
                if sentence and len(sentence.split()) < 15:
                    # Short sentences might be list items
                    if any(word in sentence.lower() for word in ["first", "second", "then", "next", "finally"]):
                        elements.append(sentence)
        
        return elements[:8]  # Limit to 8 elements for readability

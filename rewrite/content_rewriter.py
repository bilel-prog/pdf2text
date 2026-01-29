"""
Content Rewriting Module
Rewrites extracted PDF content into clear, explanatory prose.
"""

import re
from typing import List, Dict


class ContentRewriter:
    """Rewrite PDF content into clear, explanatory text."""
    
    def __init__(self):
        """Initialize the content rewriter."""
        self.transition_phrases = [
            "Let's explore",
            "To understand this better,",
            "This concept involves",
            "In essence,",
            "Consider this:",
            "The key point here is",
            "What this means is",
            "Building on this,",
            "Another important aspect is",
            "It's worth noting that"
        ]
        
        self.explanation_starters = [
            "This refers to",
            "Essentially,",
            "In simple terms,",
            "This concept describes",
            "What we're looking at here is",
            "The idea behind this is"
        ]
    
    def rewrite_title(self, title: str) -> str:
        """
        Rewrite the title in a more natural format.
        
        Args:
            title: Original title
            
        Returns:
            Rewritten title
        """
        # Clean up title
        title = title.strip()
        
        # Remove excessive capitalization
        if title.isupper() and len(title) > 10:
            title = title.title()
        
        return title
    
    def rewrite_section(self, section: Dict, section_index: int) -> str:
        """
        Rewrite a section into explanatory prose.
        
        Args:
            section: Section dictionary with heading and content
            section_index: Index of the section
            
        Returns:
            Rewritten section as plain text
        """
        output = []
        
        # Add heading if present
        if section.get("heading"):
            heading = section["heading"].strip()
            # Clean up heading formatting
            if heading.isupper() and len(heading) > 10:
                heading = heading.title()
            output.append(f"\n{heading}\n")
        
        # Collect and process content
        content_texts = []
        for block in section.get("content", []):
            text = block["text"].strip()
            if text and len(text) > 3:
                content_texts.append(text)
        
        # Join and rewrite content
        if content_texts:
            # Combine related sentences
            combined_text = " ".join(content_texts)
            
            # Split into paragraphs (heuristic: double spaces or sentence clusters)
            paragraphs = self._split_into_paragraphs(combined_text)
            
            # Rewrite each paragraph
            for para_idx, paragraph in enumerate(paragraphs):
                rewritten = self._rewrite_paragraph(paragraph, para_idx, section_index)
                if rewritten:
                    output.append(rewritten)
                    output.append("")  # Blank line between paragraphs
        
        return "\n".join(output)
    
    def _split_into_paragraphs(self, text: str) -> List[str]:
        """
        Split text into logical paragraphs.
        
        Args:
            text: Combined text
            
        Returns:
            List of paragraphs
        """
        # Split on multiple spaces or newlines
        text = re.sub(r'\s+', ' ', text)
        
        # Split into sentences
        sentences = re.split(r'(?<=[.!?])\s+', text)
        
        # Group sentences into paragraphs (3-5 sentences per paragraph)
        paragraphs = []
        current_para = []
        
        for sentence in sentences:
            current_para.append(sentence)
            
            # Create paragraph after 3-5 sentences or at natural breaks
            if len(current_para) >= 3:
                if len(current_para) >= 5 or self._is_natural_break(sentence):
                    paragraphs.append(" ".join(current_para))
                    current_para = []
        
        # Add remaining sentences
        if current_para:
            paragraphs.append(" ".join(current_para))
        
        return paragraphs
    
    def _is_natural_break(self, sentence: str) -> bool:
        """Check if sentence is a natural paragraph break."""
        break_indicators = [
            "however", "therefore", "thus", "consequently",
            "in contrast", "on the other hand", "furthermore",
            "moreover", "additionally", "in conclusion"
        ]
        
        sentence_lower = sentence.lower()
        return any(indicator in sentence_lower for indicator in break_indicators)
    
    def _rewrite_paragraph(self, paragraph: str, para_idx: int, section_idx: int) -> str:
        """
        Rewrite a paragraph into more natural, explanatory text.
        
        Args:
            paragraph: Original paragraph
            para_idx: Paragraph index within section
            section_idx: Section index
            
        Returns:
            Rewritten paragraph
        """
        # Clean up paragraph
        paragraph = paragraph.strip()
        
        if not paragraph:
            return ""
        
        # For first paragraph in a section, add a transition
        if para_idx == 0 and section_idx > 0:
            # Add subtle transition occasionally
            if len(paragraph.split()) > 15:
                # Only add transition for substantial paragraphs
                pass  # Keep original for now
        
        # Clean up academic/formal language
        paragraph = self._simplify_language(paragraph)
        
        # Ensure proper paragraph structure
        paragraph = self._ensure_proper_structure(paragraph)
        
        return paragraph
    
    def _simplify_language(self, text: str) -> str:
        """
        Simplify academic or overly formal language.
        
        Args:
            text: Original text
            
        Returns:
            Simplified text
        """
        # Replace common academic phrases with simpler ones
        replacements = {
            r'\butilize\b': 'use',
            r'\bleverage\b': 'use',
            r'\bfacilitate\b': 'help',
            r'\bmethodology\b': 'method',
            r'\bparadigm\b': 'model',
            r'\boptimize\b': 'improve',
            r'\bimplement\b': 'use',
            r'\bin order to\b': 'to',
            r'\bdue to the fact that\b': 'because',
            r'\bin the event that\b': 'if',
        }
        
        for pattern, replacement in replacements.items():
            text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
        
        return text
    
    def _ensure_proper_structure(self, text: str) -> str:
        """
        Ensure paragraph has proper structure and flow.
        
        Args:
            text: Paragraph text
            
        Returns:
            Structured text
        """
        # Ensure first letter is capitalized
        if text and text[0].islower():
            text = text[0].upper() + text[1:]
        
        # Ensure paragraph ends with proper punctuation
        if text and text[-1] not in ".!?":
            text += "."
        
        # Fix common spacing issues
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'\s+([.,;:!?])', r'\1', text)
        
        return text
    
    def create_natural_document(
        self,
        structured_content: Dict,
        image_references: List[Dict]
    ) -> str:
        """
        Create a natural, flowing document from structured content.
        
        Args:
            structured_content: Extracted PDF structure
            image_references: List of image placement info
            
        Returns:
            Complete rewritten document as plain text
        """
        output = []
        
        # Add title
        title = self.rewrite_title(structured_content.get("title", "Document"))
        output.append(title)
        output.append("")  # Blank line
        
        # Process sections
        sections = structured_content.get("sections", [])
        
        # Create image placement map by page
        image_map = {}
        for img_ref in image_references:
            page = img_ref.get("page", 0)
            if page not in image_map:
                image_map[page] = []
            image_map[page].append(img_ref)
        
        # Sort images by position on page
        for page in image_map:
            image_map[page].sort(key=lambda x: x.get("position_y", 0))
        
        # Process each section
        for section_idx, section in enumerate(sections):
            # Rewrite section content
            section_text = self.rewrite_section(section, section_idx)
            output.append(section_text)
            
            # Insert images that appear after this section
            page = section.get("page", 0)
            if page in image_map:
                # Insert images for this page
                for img in image_map[page]:
                    filename = img.get("filename", "unknown.png")
                    output.append(f"\n[Image: {filename}]\n")
                
                # Remove images we've already placed
                del image_map[page]
        
        # Add any remaining images at the end
        for page in sorted(image_map.keys()):
            for img in image_map[page]:
                filename = img.get("filename", "unknown.png")
                output.append(f"\n[Image: {filename}]\n")
        
        return "\n".join(output)
    
    def add_explanatory_context(self, text: str) -> str:
        """
        Add light explanatory framing to make text more tutorial-like.
        
        Args:
            text: Original text
            
        Returns:
            Text with added context
        """
        # This is a placeholder for more sophisticated LLM-based rewriting
        # For now, we keep the text as-is with minor improvements
        return text

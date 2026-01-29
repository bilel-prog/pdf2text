"""
Configuration settings for the PDF to Plain Content pipeline.
"""

# PDF Extraction Settings
PDF_EXTRACTION = {
    # Font size thresholds for text classification
    "title_font_size": 16,
    "heading_font_size": 13,
    "subheading_font_size": 11,
    
    # Maximum number of pages to process (0 = no limit)
    "max_pages": 0,
}

# Image Processing Settings
IMAGE_PROCESSING = {
    # Maximum image dimensions
    "max_width": 1200,
    "max_height": 1200,
    
    # JPEG quality (1-100)
    "jpeg_quality": 85,
    
    # Minimum image size to extract (pixels)
    "min_image_width": 50,
    "min_image_height": 50,
    
    # Automatically optimize images
    "optimize_images": True,
}

# Content Rewriting Settings
CONTENT_REWRITING = {
    # Target sentences per paragraph
    "sentences_per_paragraph_min": 3,
    "sentences_per_paragraph_max": 5,
    
    # Language simplification
    "simplify_language": True,
    
    # Add transition phrases
    "add_transitions": False,
}

# Diagram Generation Settings
DIAGRAM_GENERATION = {
    # Enable automatic diagram generation
    "enabled": False,
    
    # Diagram dimensions
    "width": 800,
    "min_height": 200,
    
    # Maximum elements per diagram
    "max_elements": 8,
    
    # Keywords that trigger diagram generation
    "trigger_keywords": [
        "process", "steps", "stages", "phases",
        "architecture", "workflow", "procedure",
        "hierarchy", "components", "structure"
    ],
}

# Output Settings
OUTPUT = {
    # Output format
    "format": "txt",  # Options: txt, md
    
    # Include page numbers in output
    "include_page_numbers": False,
    
    # Image reference format
    "image_reference_format": "[Image: {filename}]",
    
    # Default output directory
    "default_output_dir": "./output",
}

# Performance Settings
PERFORMANCE = {
    # Enable verbose logging
    "verbose": True,
    
    # Maximum memory for image processing (MB)
    "max_memory_mb": 512,
}

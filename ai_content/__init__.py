"""
AI Content Creation Tool
A comprehensive tool for creating faceless YouTube and Social Media content.
"""

__version__ = "0.1.0"
__author__ = "AI Content Team"
__license__ = "MIT"

from ai_content.core.content_generator import ContentGenerator
from ai_content.core.video_processor import VideoProcessor

__all__ = [
    "ContentGenerator",
    "VideoProcessor",
]

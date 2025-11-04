"""Tests for video processor module."""
import pytest
from pathlib import Path
from ai_content.core.video_processor import VideoProcessor


def test_video_processor_init():
    """Test video processor initialization."""
    processor = VideoProcessor()
    assert processor.output_dir.exists()


def test_create_video():
    """Test video creation."""
    processor = VideoProcessor()
    script = {
        'topic': 'Test Video',
        'duration': 300,
        'sections': [
            {'type': 'intro', 'text': 'Welcome', 'duration': 10}
        ]
    }
    
    video_path = processor.create_video(script)
    assert isinstance(video_path, Path)
    assert 'Test_Video' in str(video_path)


def test_optimize_for_platform():
    """Test platform optimization."""
    processor = VideoProcessor()
    video_path = Path("test_video.mp4")
    
    # Test YouTube optimization
    youtube_specs = processor.optimize_for_platform(video_path, "youtube")
    assert youtube_specs['resolution'] == "1920x1080"
    assert youtube_specs['aspect_ratio'] == "16:9"
    
    # Test TikTok optimization
    tiktok_specs = processor.optimize_for_platform(video_path, "tiktok")
    assert tiktok_specs['resolution'] == "1080x1920"
    assert tiktok_specs['aspect_ratio'] == "9:16"

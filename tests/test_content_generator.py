"""Tests for content generator module."""
import pytest
from ai_content.core.content_generator import ContentGenerator


def test_generate_topics():
    """Test topic generation."""
    generator = ContentGenerator()
    topics = generator.generate_topics(niche="tech", count=3)
    
    assert len(topics) == 3
    assert all('title' in topic for topic in topics)
    assert all('description' in topic for topic in topics)
    assert all('keywords' in topic for topic in topics)


def test_generate_script():
    """Test script generation."""
    generator = ContentGenerator()
    script = generator.generate_script(topic="AI Tools", duration=300)
    
    assert script['topic'] == "AI Tools"
    assert script['duration'] == 300
    assert 'sections' in script
    assert len(script['sections']) > 0
    assert all('type' in section for section in script['sections'])
    assert all('text' in section for section in script['sections'])


def test_optimize_seo():
    """Test SEO optimization."""
    generator = ContentGenerator()
    seo_data = generator.optimize_seo(
        title="Test Video",
        description="Test description",
        keywords=["test", "video"]
    )
    
    assert 'optimized_title' in seo_data
    assert 'optimized_description' in seo_data
    assert 'tags' in seo_data
    assert 'hashtags' in seo_data
    assert seo_data['seo_score'] > 0


def test_suggest_improvements():
    """Test improvement suggestions."""
    generator = ContentGenerator()
    script = generator.generate_script(topic="Test", duration=300)
    suggestions = generator.suggest_improvements(script)
    
    assert isinstance(suggestions, list)
    assert len(suggestions) > 0
    assert all(isinstance(s, str) for s in suggestions)

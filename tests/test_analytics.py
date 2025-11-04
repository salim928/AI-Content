"""Tests for analytics module."""
import pytest
from ai_content.modules.analytics import AnalyticsTracker


def test_get_video_stats():
    """Test video statistics retrieval."""
    tracker = AnalyticsTracker()
    stats = tracker.get_video_stats("test_video_id", "youtube")
    
    assert 'video_id' in stats
    assert 'views' in stats
    assert 'likes' in stats
    assert 'engagement_rate' in stats


def test_get_channel_analytics():
    """Test channel analytics."""
    tracker = AnalyticsTracker()
    analytics = tracker.get_channel_analytics("youtube", "30d")
    
    assert 'total_views' in analytics
    assert 'total_subscribers' in analytics
    assert 'engagement_rate' in analytics


def test_analyze_engagement():
    """Test engagement analysis."""
    tracker = AnalyticsTracker()
    analysis = tracker.analyze_engagement(["vid1", "vid2"], "youtube")
    
    assert 'average_engagement_rate' in analysis
    assert 'recommendations' in analysis
    assert isinstance(analysis['recommendations'], list)

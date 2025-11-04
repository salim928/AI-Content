"""Configuration management for AI Content Tool."""
import os
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Application configuration."""
    
    # Base paths
    BASE_DIR = Path(__file__).parent.parent.parent
    UPLOAD_DIR = Path(os.getenv("UPLOAD_DIR", "./uploads"))
    OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", "./output"))
    TEMP_DIR = Path(os.getenv("TEMP_DIR", "./temp"))
    
    # API Keys
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    GOOGLE_AI_API_KEY = os.getenv("GOOGLE_AI_API_KEY")
    
    # YouTube Configuration
    YOUTUBE_CLIENT_ID = os.getenv("YOUTUBE_CLIENT_ID")
    YOUTUBE_CLIENT_SECRET = os.getenv("YOUTUBE_CLIENT_SECRET")
    YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
    
    # TikTok Configuration
    TIKTOK_CLIENT_KEY = os.getenv("TIKTOK_CLIENT_KEY")
    TIKTOK_CLIENT_SECRET = os.getenv("TIKTOK_CLIENT_SECRET")
    
    # Database
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./ai_content.db")
    
    # Redis
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    
    # Security
    SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
    ALGORITHM = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    
    # Subscription Tiers
    TIER_FREE_VIDEOS = int(os.getenv("TIER_FREE_VIDEOS", "5"))
    TIER_BASIC_VIDEOS = int(os.getenv("TIER_BASIC_VIDEOS", "50"))
    TIER_PRO_VIDEOS = int(os.getenv("TIER_PRO_VIDEOS", "200"))
    TIER_ENTERPRISE_VIDEOS = os.getenv("TIER_ENTERPRISE_VIDEOS", "unlimited")
    
    @classmethod
    def create_directories(cls):
        """Create necessary directories if they don't exist."""
        cls.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
        cls.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        cls.TEMP_DIR.mkdir(parents=True, exist_ok=True)
    
    @classmethod
    def validate_api_keys(cls) -> dict:
        """Validate that required API keys are configured."""
        status = {}
        status['openai'] = bool(cls.OPENAI_API_KEY and cls.OPENAI_API_KEY != "your_openai_api_key_here")
        status['youtube'] = bool(cls.YOUTUBE_API_KEY and cls.YOUTUBE_API_KEY != "your_youtube_api_key")
        status['tiktok'] = bool(cls.TIKTOK_CLIENT_KEY and cls.TIKTOK_CLIENT_KEY != "your_tiktok_client_key")
        return status


config = Config()

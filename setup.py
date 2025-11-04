"""Setup configuration for AI Content Creation Tool."""
from setuptools import setup, find_packages
from pathlib import Path

# Read the contents of README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text()

setup(
    name="ai-content-tool",
    version="0.1.0",
    author="AI Content Team",
    author_email="support@aicontent.io",
    description="AI-powered tool for creating faceless YouTube and Social Media content",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/salim928/AI-Content",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Multimedia :: Video",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
    install_requires=[
        "openai>=1.0.0",
        "anthropic>=0.8.0",
        "google-generativeai>=0.3.0",
        "moviepy>=1.0.3",
        "pydub>=0.25.1",
        "gtts>=2.4.0",
        "pyttsx3>=2.90",
        "Pillow>=10.0.0",
        "opencv-python>=4.8.0",
        "google-api-python-client>=2.100.0",
        "google-auth-httplib2>=0.1.1",
        "google-auth-oauthlib>=1.1.0",
        "TikTokApi>=5.3.0",
        "youtube-transcript-api>=0.6.1",
        "requests>=2.31.0",
        "sqlalchemy>=2.0.0",
        "alembic>=1.12.0",
        "python-dotenv>=1.0.0",
        "pyyaml>=6.0.1",
        "celery>=5.3.4",
        "redis>=5.0.0",
        "apscheduler>=3.10.4",
        "fastapi>=0.104.0",
        "uvicorn[standard]>=0.24.0",
        "pydantic>=2.4.0",
        "python-jose[cryptography]>=3.3.0",
        "passlib[bcrypt]>=1.7.4",
        "python-multipart>=0.0.6",
        "loguru>=0.7.2",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-asyncio>=0.21.0",
            "pytest-cov>=4.1.0",
            "httpx>=0.25.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "ai-content=ai_content.cli:main",
        ],
    },
    keywords="ai video content youtube tiktok automation social-media faceless",
    project_urls={
        "Bug Reports": "https://github.com/salim928/AI-Content/issues",
        "Source": "https://github.com/salim928/AI-Content",
        "Documentation": "https://github.com/salim928/AI-Content#readme",
    },
)

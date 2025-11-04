# Quick Start Guide

Get started with AI Content Creation Tool in 5 minutes!

## Installation

```bash
# Clone the repository
git clone https://github.com/salim928/AI-Content.git
cd AI-Content

# Install dependencies
pip install -r requirements.txt

# Configure API keys
cp .env.example .env
# Edit .env with your API keys
```

## Your First Video

### 1. Generate Topics

```bash
python -m ai_content.cli topics "productivity tips" --count 5
```

### 2. Generate a Script

```bash
python -m ai_content.cli script "10 Productivity Hacks for 2024" --duration 480
```

### 3. Create a Video

```bash
python -m ai_content.cli create "10 Productivity Hacks for 2024" \
  --duration 480 \
  --voice alloy \
  --thumbnail-style bold
```

### 4. Upload to YouTube

```bash
python -m ai_content.cli upload output/video.mp4 \
  --platforms youtube \
  --title "10 Productivity Hacks for 2024" \
  --description "Discover the best productivity tips..." \
  --tags "productivity,tips,hacks"
```

## Using the API

Start the server:
```bash
python -m ai_content.api.main
```

Then visit: http://localhost:8000/docs

## Example Python Script

```python
from ai_content.core.content_generator import ContentGenerator
from ai_content.core.video_processor import VideoProcessor

# Generate script
generator = ContentGenerator()
script = generator.generate_script("Side Hustles 2024", duration=600)

# Create video
processor = VideoProcessor()
video_path = processor.create_video(script)

print(f"Video created: {video_path}")
```

## Next Steps

- Read the full [README](README.md)
- Check out [SETUP.md](SETUP.md) for detailed configuration
- Explore [examples/](examples/) for more workflows
- Join our [Discord community](https://discord.gg/aicontent)

## Common Issues

**ImportError**: Make sure you're in the project directory and have installed all dependencies.

**API Key Error**: Verify your `.env` file has valid API keys.

**Permission Error**: Create necessary directories: `mkdir -p uploads output temp`

## Getting Help

- 📖 [Full Documentation](README.md)
- 💬 [Discord Community](https://discord.gg/aicontent)
- 📧 Email: support@aicontent.io
- 🐛 [GitHub Issues](https://github.com/salim928/AI-Content/issues)

Happy creating! 🎬✨

# AI Content Creation Tool - Setup Guide

## Prerequisites

Before you begin, ensure you have the following:

1. **Python 3.8 or higher** installed on your system
2. **pip** package manager
3. API keys from:
   - OpenAI (https://platform.openai.com/api-keys)
   - YouTube Data API (https://console.cloud.google.com/)
   - TikTok API (optional, https://developers.tiktok.com/)

## Step-by-Step Setup

### 1. Clone the Repository

```bash
git clone https://github.com/salim928/AI-Content.git
cd AI-Content
```

### 2. Create a Virtual Environment (Recommended)

```bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` and add your API keys:
```bash
# OpenAI API Key (Required for AI features)
OPENAI_API_KEY=sk-your-openai-api-key-here

# YouTube API Keys (Required for YouTube upload)
YOUTUBE_CLIENT_ID=your-youtube-client-id
YOUTUBE_CLIENT_SECRET=your-youtube-client-secret
YOUTUBE_API_KEY=your-youtube-api-key

# TikTok API Keys (Optional)
TIKTOK_CLIENT_KEY=your-tiktok-client-key
TIKTOK_CLIENT_SECRET=your-tiktok-client-secret
```

### 5. Verify Installation

Test that everything is installed correctly:

```bash
python -m ai_content.cli --help
```

You should see the help menu with all available commands.

## Getting Your API Keys

### OpenAI API Key

1. Go to https://platform.openai.com/
2. Sign up or log in to your account
3. Navigate to API keys section
4. Create a new secret key
5. Copy and paste into your `.env` file

**Note:** You'll need to add payment information to use the API.

### YouTube Data API

1. Go to https://console.cloud.google.com/
2. Create a new project or select an existing one
3. Enable the YouTube Data API v3
4. Create credentials (OAuth 2.0 Client ID and API Key)
5. Download the OAuth client configuration
6. Copy the credentials to your `.env` file

### TikTok API (Optional)

1. Go to https://developers.tiktok.com/
2. Register as a developer
3. Create a new app
4. Get your client key and secret
5. Copy to your `.env` file

## Testing Your Setup

### 1. Test Topic Generation

```bash
python -m ai_content.cli topics "personal finance" --count 5
```

### 2. Test Script Generation

```bash
python -m ai_content.cli script "How to Save Money" --duration 300
```

### 3. Start the API Server

```bash
python -m ai_content.api.main
```

Then visit http://localhost:8000/docs to see the API documentation.

## Troubleshooting

### ImportError or ModuleNotFoundError

If you get import errors, make sure you're in the correct directory and have activated your virtual environment:

```bash
# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
venv\Scripts\activate     # On Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### API Key Errors

If you get API key errors:

1. Check that your `.env` file exists and has the correct keys
2. Verify that API keys are not enclosed in quotes
3. Make sure there are no extra spaces around the `=` sign

### Permission Errors

If you get permission errors when creating directories:

```bash
# Make sure the output directories are writable
mkdir -p uploads output temp
chmod 755 uploads output temp
```

## Next Steps

Now that you're set up, check out:

- [Usage Guide](USAGE.md) - Learn how to use all features
- [API Documentation](http://localhost:8000/docs) - Explore the REST API
- [Examples](examples/) - See example scripts and workflows

## Getting Help

If you encounter any issues:

1. Check the [GitHub Issues](https://github.com/salim928/AI-Content/issues)
2. Join our [Discord Community](https://discord.gg/aicontent)
3. Email support: support@aicontent.io

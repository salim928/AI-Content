# Docker Deployment Guide

This guide explains how to deploy AI Content Creation Tool using Docker.

## Prerequisites

- Docker installed (https://docs.docker.com/get-docker/)
- Docker Compose installed (https://docs.docker.com/compose/install/)

## Quick Start with Docker

### 1. Clone the repository

```bash
git clone https://github.com/salim928/AI-Content.git
cd AI-Content
```

### 2. Configure environment variables

```bash
cp .env.example .env
# Edit .env with your API keys
```

### 3. Build and run with Docker Compose

```bash
docker-compose up -d
```

This will start:
- API server on http://localhost:8000
- Redis for caching
- Celery workers for background tasks (optional)
- Celery beat for scheduled tasks (optional)

### 4. Check the status

```bash
docker-compose ps
```

### 5. View logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f api
```

## Using Docker without Docker Compose

### Build the image

```bash
docker build -t ai-content-tool .
```

### Run the container

```bash
docker run -d \
  --name ai-content \
  -p 8000:8000 \
  -v $(pwd)/uploads:/app/uploads \
  -v $(pwd)/output:/app/output \
  -v $(pwd)/temp:/app/temp \
  --env-file .env \
  ai-content-tool
```

### Access the API

Visit http://localhost:8000/docs for the API documentation.

## Management Commands

### Stop services

```bash
docker-compose down
```

### Restart services

```bash
docker-compose restart
```

### View API logs

```bash
docker-compose logs -f api
```

### Execute commands inside container

```bash
# Interactive shell
docker-compose exec api bash

# Run CLI command
docker-compose exec api python -m ai_content.cli topics "tech news" --count 5
```

### Clean up

```bash
# Stop and remove containers, networks
docker-compose down

# Also remove volumes
docker-compose down -v
```

## Production Deployment

### Environment Variables

Set these in your `.env` file:

```env
# Security
SECRET_KEY=your-production-secret-key

# Database (for production, consider PostgreSQL)
DATABASE_URL=postgresql://user:password@localhost/ai_content

# Redis
REDIS_URL=redis://redis:6379/0

# API Keys
OPENAI_API_KEY=your-key
YOUTUBE_API_KEY=your-key
TIKTOK_CLIENT_KEY=your-key
```

### Scale Workers

```bash
# Scale celery workers to 3 instances
docker-compose up -d --scale celery-worker=3
```

### Use External Redis

Update `docker-compose.yml` to point to your Redis instance:

```yaml
environment:
  - REDIS_URL=redis://your-redis-host:6379/0
```

### Health Checks

Monitor the health endpoint:

```bash
curl http://localhost:8000/health
```

### Reverse Proxy (nginx)

For production, use nginx as a reverse proxy:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Troubleshooting

### Container won't start

Check logs:
```bash
docker-compose logs api
```

### Permission issues with volumes

```bash
# Fix permissions
sudo chown -R $USER:$USER uploads output temp logs
```

### Out of disk space

Clean up Docker:
```bash
docker system prune -a
```

### Database connection errors

Make sure the database URL is correct in `.env`.

## Support

- 📖 [Main README](README.md)
- 💬 [Discord Community](https://discord.gg/aicontent)
- 🐛 [GitHub Issues](https://github.com/salim928/AI-Content/issues)

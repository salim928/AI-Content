"""FastAPI REST API for AI Content Creation Tool."""
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from pathlib import Path

from ai_content.core.content_generator import ContentGenerator
from ai_content.core.video_processor import VideoProcessor
from ai_content.modules.voiceover import VoiceoverGenerator
from ai_content.modules.thumbnail import ThumbnailGenerator
from ai_content.modules.uploader import SocialMediaUploader
from ai_content.modules.analytics import AnalyticsTracker
from ai_content.modules.scheduler import ContentScheduler
from ai_content.modules.collaboration import CollaborationWorkspace
from ai_content.core.config import config


# Initialize FastAPI app
app = FastAPI(
    title="AI Content Creation API",
    description="API for creating faceless YouTube and Social Media content",
    version="0.1.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pydantic models
class TopicRequest(BaseModel):
    niche: str
    count: int = 5
    trending: bool = True


class ScriptRequest(BaseModel):
    topic: str
    duration: int = 600
    style: str = "educational"


class VideoRequest(BaseModel):
    topic: str
    duration: int = 600
    voice: str = "alloy"
    thumbnail_style: str = "bold"
    keywords: Optional[List[str]] = None


class UploadRequest(BaseModel):
    video_path: str
    platforms: List[str]
    title: str
    description: str
    tags: Optional[List[str]] = None
    privacy: str = "public"


class ScheduleRequest(BaseModel):
    video_path: str
    platforms: List[str]
    post_time: str
    title: str
    description: str


class ProjectRequest(BaseModel):
    name: str
    description: str
    owner: str
    team_members: List[str]


# Health check
@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "AI Content Creation API",
        "version": "0.1.0",
        "status": "online"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    api_status = config.validate_api_keys()
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "api_keys_configured": api_status
    }


# Content generation endpoints
@app.post("/api/v1/topics")
async def generate_topics(request: TopicRequest):
    """Generate video topic ideas."""
    generator = ContentGenerator(api_key=config.OPENAI_API_KEY)
    topics = generator.generate_topics(
        niche=request.niche,
        count=request.count,
        trending=request.trending
    )
    return {"topics": topics}


@app.post("/api/v1/script")
async def generate_script(request: ScriptRequest):
    """Generate a video script."""
    generator = ContentGenerator(api_key=config.OPENAI_API_KEY)
    script = generator.generate_script(
        topic=request.topic,
        duration=request.duration,
        style=request.style
    )
    return {"script": script}


@app.post("/api/v1/video/create")
async def create_video(request: VideoRequest):
    """Create a complete video."""
    try:
        # Generate script
        generator = ContentGenerator(api_key=config.OPENAI_API_KEY)
        script = generator.generate_script(topic=request.topic, duration=request.duration)
        
        # Generate voiceover
        voice_gen = VoiceoverGenerator(api_key=config.OPENAI_API_KEY)
        full_text = " ".join([s['text'] for s in script['sections']])
        voiceover_path = voice_gen.generate_voiceover(full_text, voice=request.voice)
        
        # Create thumbnail
        thumb_gen = ThumbnailGenerator()
        thumbnail_path = thumb_gen.create_thumbnail(request.topic, style=request.thumbnail_style)
        
        # Process video
        processor = VideoProcessor(output_dir=config.OUTPUT_DIR)
        video_path = processor.create_video(script, voiceover_path=voiceover_path)
        
        # Optimize SEO
        seo_data = generator.optimize_seo(
            title=request.topic,
            description=f"Learn about {request.topic}",
            keywords=request.keywords or [request.topic]
        )
        
        return {
            "status": "success",
            "video_path": str(video_path),
            "thumbnail_path": str(thumbnail_path),
            "script": script,
            "seo": seo_data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Upload endpoints
@app.post("/api/v1/upload")
async def upload_video(request: UploadRequest):
    """Upload video to social media platforms."""
    uploader = SocialMediaUploader()
    results = []
    
    for platform in request.platforms:
        try:
            if platform == 'youtube':
                result = uploader.upload_to_youtube(
                    video_path=Path(request.video_path),
                    title=request.title,
                    description=request.description,
                    tags=request.tags or [],
                    privacy=request.privacy
                )
            elif platform == 'tiktok':
                result = uploader.upload_to_tiktok(
                    video_path=Path(request.video_path),
                    caption=request.title,
                    hashtags=request.tags or []
                )
            else:
                result = {"platform": platform, "status": "unsupported"}
            
            results.append(result)
        except Exception as e:
            results.append({"platform": platform, "status": "error", "error": str(e)})
    
    return {"results": results}


# Analytics endpoints
@app.get("/api/v1/analytics/video/{video_id}")
async def get_video_analytics(video_id: str, platform: str = "youtube"):
    """Get analytics for a specific video."""
    tracker = AnalyticsTracker()
    stats = tracker.get_video_stats(video_id, platform)
    return stats


@app.get("/api/v1/analytics/channel")
async def get_channel_analytics(platform: str = "youtube", timeframe: str = "30d"):
    """Get channel analytics."""
    tracker = AnalyticsTracker()
    analytics = tracker.get_channel_analytics(platform, timeframe)
    return analytics


@app.get("/api/v1/analytics/engagement")
async def analyze_engagement(video_ids: List[str], platform: str = "youtube"):
    """Analyze engagement patterns."""
    tracker = AnalyticsTracker()
    analysis = tracker.analyze_engagement(video_ids, platform)
    return analysis


# Scheduling endpoints
@app.post("/api/v1/schedule")
async def create_schedule(request: ScheduleRequest):
    """Schedule a video post."""
    scheduler = ContentScheduler()
    schedule = scheduler.create_schedule(
        video_path=request.video_path,
        platforms=request.platforms,
        post_time=datetime.fromisoformat(request.post_time),
        metadata={"title": request.title, "description": request.description}
    )
    return schedule


@app.get("/api/v1/schedule/calendar")
async def get_calendar(start_date: str, end_date: str):
    """Get content calendar."""
    scheduler = ContentScheduler()
    calendar = scheduler.get_calendar(
        start_date=datetime.fromisoformat(start_date),
        end_date=datetime.fromisoformat(end_date)
    )
    return {"calendar": calendar}


@app.get("/api/v1/schedule/optimize")
async def optimize_posting_times(platform: str = "youtube", timezone: str = "UTC"):
    """Get optimized posting times."""
    scheduler = ContentScheduler()
    optimal_times = scheduler.optimize_posting_times(platform, timezone)
    return optimal_times


# Collaboration endpoints
@app.post("/api/v1/projects")
async def create_project(request: ProjectRequest):
    """Create a new collaboration project."""
    workspace = CollaborationWorkspace()
    project = workspace.create_project(
        name=request.name,
        description=request.description,
        owner=request.owner,
        team_members=request.team_members
    )
    return project


@app.get("/api/v1/projects/{project_id}/status")
async def get_project_status(project_id: str):
    """Get project status."""
    workspace = CollaborationWorkspace()
    status = workspace.get_project_status(project_id)
    return status


@app.get("/api/v1/projects/{project_id}/activity")
async def get_project_activity(project_id: str, limit: int = 20):
    """Get project activity feed."""
    workspace = CollaborationWorkspace()
    activities = workspace.get_activity_feed(project_id, limit)
    return {"activities": activities}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

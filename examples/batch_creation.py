"""Example: Batch video creation for a content series."""

from datetime import datetime, timedelta
from ai_content.core.content_generator import ContentGenerator
from ai_content.core.video_processor import VideoProcessor
from ai_content.modules.scheduler import ContentScheduler
from ai_content.core.config import config


def create_content_series(niche: str, video_count: int = 7):
    """Create a series of videos for a week."""
    
    print(f"Creating {video_count}-video series for: {niche}\n")
    
    # Step 1: Generate topics
    generator = ContentGenerator(api_key=config.OPENAI_API_KEY)
    topics = generator.generate_topics(niche=niche, count=video_count, trending=True)
    
    print(f"Generated {len(topics)} topics:")
    for i, topic in enumerate(topics, 1):
        print(f"  {i}. {topic['title']}")
    print()
    
    # Step 2: Create videos for each topic
    videos = []
    processor = VideoProcessor(output_dir=config.OUTPUT_DIR)
    
    for i, topic in enumerate(topics, 1):
        print(f"Creating video {i}/{video_count}: {topic['title']}")
        
        # Generate script
        script = generator.generate_script(
            topic=topic['title'],
            duration=480,
            style="educational"
        )
        
        # Process video
        video_path = processor.create_video(script)
        
        # Optimize SEO
        seo_data = generator.optimize_seo(
            title=topic['title'],
            description=topic['description'],
            keywords=topic['keywords']
        )
        
        videos.append({
            'title': topic['title'],
            'video_path': str(video_path),
            'seo': seo_data,
            'script': script
        })
        
        print(f"  ✓ Video {i} complete\n")
    
    # Step 3: Schedule videos
    scheduler = ContentScheduler()
    start_date = datetime.now() + timedelta(days=1)  # Start tomorrow
    
    print(f"Scheduling {len(videos)} videos...")
    schedules = scheduler.bulk_schedule(
        videos=videos,
        start_date=start_date,
        frequency="daily"
    )
    
    print(f"\n✅ Content series complete!")
    print(f"   Videos created: {len(videos)}")
    print(f"   First post scheduled: {start_date.strftime('%Y-%m-%d')}")
    print(f"   Last post scheduled: {schedules[-1]['post_date']}")
    
    return videos, schedules


if __name__ == "__main__":
    config.create_directories()
    
    # Create a week's worth of content
    videos, schedules = create_content_series(
        niche="digital marketing tips",
        video_count=7
    )
    
    print("\n📅 Posting Schedule:")
    for schedule in schedules:
        print(f"  {schedule['post_date']}: {schedule['video']['title']}")

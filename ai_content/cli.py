#!/usr/bin/env python3
"""
AI Content Creation Tool - Command Line Interface

A comprehensive tool for creating faceless YouTube and Social Media content.
"""
import argparse
import sys
from pathlib import Path
from datetime import datetime, timedelta
from loguru import logger

from ai_content.core.config import config
from ai_content.core.content_generator import ContentGenerator
from ai_content.core.video_processor import VideoProcessor
from ai_content.modules.voiceover import VoiceoverGenerator
from ai_content.modules.thumbnail import ThumbnailGenerator
from ai_content.modules.uploader import SocialMediaUploader
from ai_content.modules.analytics import AnalyticsTracker
from ai_content.modules.scheduler import ContentScheduler
from ai_content.modules.collaboration import CollaborationWorkspace


def setup_logging():
    """Configure logging."""
    logger.remove()
    logger.add(
        sys.stderr,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
        level="INFO"
    )
    logger.add(
        "logs/ai_content_{time}.log",
        rotation="1 day",
        retention="30 days",
        level="DEBUG"
    )


def cmd_generate_topics(args):
    """Generate video topics."""
    generator = ContentGenerator(api_key=config.OPENAI_API_KEY)
    topics = generator.generate_topics(
        niche=args.niche,
        count=args.count,
        trending=args.trending
    )
    
    print(f"\n✨ Generated {len(topics)} topics for '{args.niche}':\n")
    for i, topic in enumerate(topics, 1):
        print(f"{i}. {topic['title']}")
        print(f"   📝 {topic['description']}")
        print(f"   🏷️  Keywords: {', '.join(topic['keywords'])}")
        print(f"   📊 Trending Score: {topic['trending_score']}/100\n")


def cmd_generate_script(args):
    """Generate a video script."""
    generator = ContentGenerator(api_key=config.OPENAI_API_KEY)
    script = generator.generate_script(
        topic=args.topic,
        duration=args.duration,
        style=args.style
    )
    
    print(f"\n📝 Generated script for: {script['topic']}\n")
    print(f"⏱️  Duration: {script['duration']} seconds")
    print(f"🎬 Style: {script['style']}\n")
    
    print("Script Sections:")
    for i, section in enumerate(script['sections'], 1):
        print(f"\n{i}. {section['type'].upper()} ({section['duration']}s)")
        print(f"   {section['text']}")


def cmd_create_video(args):
    """Create a complete video."""
    print("\n🎬 Creating video...\n")
    
    # Generate script
    generator = ContentGenerator(api_key=config.OPENAI_API_KEY)
    print("1️⃣  Generating script...")
    script = generator.generate_script(topic=args.topic, duration=args.duration)
    
    # Generate voiceover
    print("2️⃣  Generating voiceover...")
    voice_gen = VoiceoverGenerator(api_key=config.OPENAI_API_KEY)
    full_text = " ".join([s['text'] for s in script['sections']])
    voiceover_path = voice_gen.generate_voiceover(full_text, voice=args.voice)
    
    # Create thumbnail
    print("3️⃣  Creating thumbnail...")
    thumb_gen = ThumbnailGenerator()
    thumbnail_path = thumb_gen.create_thumbnail(args.topic, style=args.thumbnail_style)
    
    # Process video
    print("4️⃣  Processing video...")
    processor = VideoProcessor(output_dir=config.OUTPUT_DIR)
    video_path = processor.create_video(script, voiceover_path=voiceover_path)
    
    # Optimize SEO
    print("5️⃣  Optimizing SEO...")
    seo_data = generator.optimize_seo(
        title=args.topic,
        description=f"Learn about {args.topic}",
        keywords=args.keywords.split(',') if args.keywords else [args.topic]
    )
    
    print("\n✅ Video created successfully!")
    print(f"📹 Video: {video_path}")
    print(f"🖼️  Thumbnail: {thumbnail_path}")
    print(f"📊 SEO Score: {seo_data['seo_score']}/100")


def cmd_upload(args):
    """Upload video to platforms."""
    uploader = SocialMediaUploader()
    
    print(f"\n📤 Uploading to {', '.join(args.platforms)}...\n")
    
    for platform in args.platforms:
        if platform == 'youtube':
            result = uploader.upload_to_youtube(
                video_path=Path(args.video),
                title=args.title,
                description=args.description,
                tags=args.tags.split(',') if args.tags else [],
                privacy=args.privacy
            )
        elif platform == 'tiktok':
            result = uploader.upload_to_tiktok(
                video_path=Path(args.video),
                caption=args.title,
                hashtags=args.tags.split(',') if args.tags else []
            )
        else:
            print(f"⚠️  Platform '{platform}' not yet supported")
            continue
        
        print(f"✅ Uploaded to {platform.upper()}")
        print(f"   🔗 URL: {result['url']}")


def cmd_analytics(args):
    """Get analytics for videos."""
    tracker = AnalyticsTracker()
    
    if args.video_id:
        print(f"\n📊 Analytics for video: {args.video_id}\n")
        stats = tracker.get_video_stats(args.video_id, args.platform)
        
        print(f"👁️  Views: {stats['views']:,}")
        print(f"👍 Likes: {stats['likes']:,}")
        print(f"💬 Comments: {stats['comments']:,}")
        print(f"🔄 Shares: {stats['shares']:,}")
        print(f"📈 CTR: {stats['ctr']}")
        print(f"⭐ Engagement Rate: {stats['engagement_rate']}")
    else:
        print(f"\n📊 Channel Analytics ({args.platform})\n")
        analytics = tracker.get_channel_analytics(args.platform, args.timeframe)
        
        print(f"👁️  Total Views: {analytics['total_views']:,}")
        print(f"👥 Subscribers: {analytics['total_subscribers']:,}")
        print(f"📈 New Subscribers: {analytics['new_subscribers']:,}")
        print(f"🎬 Total Videos: {analytics['total_videos']}")
        print(f"⏱️  Avg View Duration: {analytics['average_view_duration']}")
        print(f"⭐ Engagement Rate: {analytics['engagement_rate']}")


def cmd_schedule(args):
    """Schedule content."""
    scheduler = ContentScheduler()
    
    if args.action == 'create':
        schedule = scheduler.create_schedule(
            video_path=args.video,
            platforms=args.platforms,
            post_time=datetime.fromisoformat(args.time),
            metadata={'title': args.title}
        )
        print(f"\n✅ Scheduled post created: {schedule['schedule_id']}")
        print(f"   📅 Post time: {schedule['post_time']}")
        print(f"   📱 Platforms: {', '.join(schedule['platforms'])}")
    
    elif args.action == 'list':
        start = datetime.now()
        end = start + timedelta(days=7)
        calendar = scheduler.get_calendar(start, end)
        
        print("\n📅 Content Calendar:\n")
        for day in calendar:
            print(f"{day['date'].strftime('%Y-%m-%d')}:")
            for post in day['posts']:
                print(f"  ⏰ {post['time']} - {post['title']} ({', '.join(post['platforms'])})")


def cmd_collaboration(args):
    """Manage collaboration."""
    workspace = CollaborationWorkspace()
    
    if args.action == 'create':
        project = workspace.create_project(
            name=args.name,
            description=args.description,
            owner=args.owner,
            team_members=args.members.split(',') if args.members else []
        )
        print(f"\n✅ Project created: {project['project_id']}")
        print(f"   📝 Name: {project['name']}")
        print(f"   👥 Team: {len(project['team_members'])} members")
    
    elif args.action == 'status':
        status = workspace.get_project_status(args.project_id)
        print(f"\n📊 Project Status\n")
        print(f"✅ Completed: {status['completed_tasks']}/{status['total_tasks']} tasks")
        print(f"⏳ Pending: {status['pending_tasks']}")
        print(f"⚠️  Overdue: {status['overdue_tasks']}")
        print(f"📈 Progress: {status['completion_percentage']}%")


def main():
    """Main CLI entry point."""
    setup_logging()
    
    parser = argparse.ArgumentParser(
        description="AI Content Creation Tool - Create faceless videos for YouTube & Social Media",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Generate topics command
    topics_parser = subparsers.add_parser('topics', help='Generate video topic ideas')
    topics_parser.add_argument('niche', help='Content niche (e.g., "personal finance")')
    topics_parser.add_argument('--count', type=int, default=5, help='Number of topics')
    topics_parser.add_argument('--trending', action='store_true', help='Focus on trending topics')
    topics_parser.set_defaults(func=cmd_generate_topics)
    
    # Generate script command
    script_parser = subparsers.add_parser('script', help='Generate a video script')
    script_parser.add_argument('topic', help='Video topic')
    script_parser.add_argument('--duration', type=int, default=600, help='Duration in seconds')
    script_parser.add_argument('--style', default='educational', help='Script style')
    script_parser.set_defaults(func=cmd_generate_script)
    
    # Create video command
    video_parser = subparsers.add_parser('create', help='Create a complete video')
    video_parser.add_argument('topic', help='Video topic')
    video_parser.add_argument('--duration', type=int, default=600, help='Duration in seconds')
    video_parser.add_argument('--voice', default='alloy', help='Voice for voiceover')
    video_parser.add_argument('--thumbnail-style', default='bold', help='Thumbnail style')
    video_parser.add_argument('--keywords', help='Comma-separated keywords')
    video_parser.set_defaults(func=cmd_create_video)
    
    # Upload command
    upload_parser = subparsers.add_parser('upload', help='Upload video to platforms')
    upload_parser.add_argument('video', help='Path to video file')
    upload_parser.add_argument('--platforms', nargs='+', default=['youtube'], help='Target platforms')
    upload_parser.add_argument('--title', required=True, help='Video title')
    upload_parser.add_argument('--description', required=True, help='Video description')
    upload_parser.add_argument('--tags', help='Comma-separated tags')
    upload_parser.add_argument('--privacy', default='public', help='Privacy setting')
    upload_parser.set_defaults(func=cmd_upload)
    
    # Analytics command
    analytics_parser = subparsers.add_parser('analytics', help='Get video analytics')
    analytics_parser.add_argument('--platform', default='youtube', help='Platform name')
    analytics_parser.add_argument('--video-id', help='Specific video ID')
    analytics_parser.add_argument('--timeframe', default='30d', help='Time period')
    analytics_parser.set_defaults(func=cmd_analytics)
    
    # Schedule command
    schedule_parser = subparsers.add_parser('schedule', help='Schedule content')
    schedule_parser.add_argument('action', choices=['create', 'list'], help='Schedule action')
    schedule_parser.add_argument('--video', help='Path to video file')
    schedule_parser.add_argument('--platforms', nargs='+', help='Target platforms')
    schedule_parser.add_argument('--time', help='Post time (ISO format)')
    schedule_parser.add_argument('--title', help='Video title')
    schedule_parser.set_defaults(func=cmd_schedule)
    
    # Collaboration command
    collab_parser = subparsers.add_parser('collab', help='Manage collaboration')
    collab_parser.add_argument('action', choices=['create', 'status'], help='Collaboration action')
    collab_parser.add_argument('--name', help='Project name')
    collab_parser.add_argument('--description', help='Project description')
    collab_parser.add_argument('--owner', help='Project owner')
    collab_parser.add_argument('--members', help='Comma-separated team members')
    collab_parser.add_argument('--project-id', help='Project ID')
    collab_parser.set_defaults(func=cmd_collaboration)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # Create necessary directories
    config.create_directories()
    
    # Execute command
    try:
        args.func(args)
    except Exception as e:
        logger.error(f"Error executing command: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()

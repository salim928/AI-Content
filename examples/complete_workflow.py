# Example: Complete Video Creation Workflow

This example demonstrates the complete workflow of creating a video from start to finish.

## Script

```python
#!/usr/bin/env python3
"""Complete video creation workflow example."""

from ai_content.core.content_generator import ContentGenerator
from ai_content.core.video_processor import VideoProcessor
from ai_content.modules.voiceover import VoiceoverGenerator
from ai_content.modules.thumbnail import ThumbnailGenerator
from ai_content.modules.uploader import SocialMediaUploader
from ai_content.core.config import config

def create_complete_video(topic: str):
    """Create a complete video from topic to upload."""
    
    print(f"Creating video about: {topic}\n")
    
    # Step 1: Generate script
    print("1. Generating script...")
    generator = ContentGenerator(api_key=config.OPENAI_API_KEY)
    script = generator.generate_script(topic=topic, duration=480, style="educational")
    print(f"   ✓ Script generated with {len(script['sections'])} sections\n")
    
    # Step 2: Generate voiceover
    print("2. Generating voiceover...")
    voice_gen = VoiceoverGenerator(api_key=config.OPENAI_API_KEY)
    full_text = " ".join([section['text'] for section in script['sections']])
    voiceover_path = voice_gen.generate_voiceover(full_text, voice="alloy")
    print(f"   ✓ Voiceover generated: {voiceover_path}\n")
    
    # Step 3: Create thumbnail
    print("3. Creating thumbnail...")
    thumb_gen = ThumbnailGenerator()
    thumbnail_path = thumb_gen.create_thumbnail(topic, style="bold")
    print(f"   ✓ Thumbnail created: {thumbnail_path}\n")
    
    # Step 4: Process video
    print("4. Processing video...")
    processor = VideoProcessor(output_dir=config.OUTPUT_DIR)
    video_path = processor.create_video(
        script=script,
        voiceover_path=voiceover_path,
        visual_style="minimal"
    )
    print(f"   ✓ Video processed: {video_path}\n")
    
    # Step 5: Optimize SEO
    print("5. Optimizing SEO...")
    seo_data = generator.optimize_seo(
        title=topic,
        description=f"Learn everything about {topic} in this comprehensive guide.",
        keywords=[topic, "tutorial", "guide", "how to"]
    )
    print(f"   ✓ SEO optimized (Score: {seo_data['seo_score']}/100)\n")
    
    # Step 6: Upload to platforms
    print("6. Uploading to platforms...")
    uploader = SocialMediaUploader()
    
    # Upload to YouTube
    youtube_result = uploader.upload_to_youtube(
        video_path=video_path,
        title=seo_data['optimized_title'],
        description=seo_data['optimized_description'],
        tags=seo_data['tags'],
        thumbnail_path=thumbnail_path,
        privacy="public"
    )
    print(f"   ✓ YouTube: {youtube_result['url']}\n")
    
    # Upload to TikTok
    tiktok_result = uploader.upload_to_tiktok(
        video_path=video_path,
        caption=topic,
        hashtags=seo_data['hashtags']
    )
    print(f"   ✓ TikTok: {tiktok_result['url']}\n")
    
    print("✅ Video creation complete!")
    print(f"\nResults:")
    print(f"  Video: {video_path}")
    print(f"  Thumbnail: {thumbnail_path}")
    print(f"  YouTube: {youtube_result['url']}")
    print(f"  TikTok: {tiktok_result['url']}")
    
    return {
        "video_path": video_path,
        "thumbnail_path": thumbnail_path,
        "youtube_url": youtube_result['url'],
        "tiktok_url": tiktok_result['url'],
        "seo_score": seo_data['seo_score']
    }


if __name__ == "__main__":
    # Create directories
    config.create_directories()
    
    # Create video
    result = create_complete_video("Top 5 Passive Income Ideas for 2024")
    
    print("\n🎉 Success! Your video is live on multiple platforms.")
```

## Usage

Run the example:

```bash
python examples/complete_workflow.py
```

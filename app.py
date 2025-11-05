from flask import Flask
from apscheduler.schedulers.background import BackgroundScheduler
import logging
import sqlite3
from trend_analyzer.trend_analyzer import get_trending_keywords, store_trends, create_table as create_trends_table, create_videos_table, store_video_metadata
from video_creator.video_creator import generate_script, generate_narration, source_footage, assemble_video
from social_poster.social_poster import upload_to_tiktok, upload_to_youtube
import os

app = Flask(__name__)

DATABASE = 'trends.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    return conn

def automation_pipeline():
    logging.info("Starting automation pipeline...")

    try:
        # 1. Trend Analysis
        logging.info("Running trend analysis...")
        create_trends_table()
        create_videos_table()
        trends = get_trending_keywords()
        store_trends(trends)
        logging.info(f"Found {len(trends)} new trends.")

        # 2. Select Top 3 Trends for Video Generation
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT id, keyword FROM trends ORDER BY created_at DESC LIMIT 3")
        top_trends = cursor.fetchall()
        conn.close()

        logging.info(f"Selected top 3 trends for video generation: {top_trends}")

        # 3. Video Generation and Posting Pipeline
        for trend_id, trend in top_trends:
            try:
                logging.info(f"Processing trend: {trend}")

                # a. Generate Video
                script = generate_script(trend)
                narration_clip = generate_narration(script)
                footage_paths = source_footage(trend, duration=narration_clip.duration)
                video_path = f"final_video_{trend.replace(' ', '_')}.mp4"
                assemble_video(narration_clip, footage_paths, script, output_path=video_path)

                # b. Post to Social Media
                title = f"Viral Video Idea: {trend}"
                hashtags = ["viral", trend.replace(' ', '')]
                description = f"Check out this cool video about {trend}!"

                tiktok_video_id = upload_to_tiktok(video_path, title, hashtags)
                youtube_video_id = upload_to_youtube(video_path, title, description, hashtags)

                # c. Store Metadata
                store_video_metadata(trend_id, video_path, tiktok_video_id, youtube_video_id)

            except Exception as e:
                logging.error(f"Error processing trend '{trend}': {e}")

    except Exception as e:
        logging.error(f"An error occurred in the automation pipeline: {e}")

    logging.info("Automation pipeline finished.")

if __name__ == '__main__':
    # Configure logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    # Initialize the scheduler
    scheduler = BackgroundScheduler()
    scheduler.add_job(automation_pipeline, 'interval', days=1) # Run daily
    scheduler.start()

    logging.info("Scheduler started. The automation pipeline will run daily.")

    # Run the pipeline immediately for the first time
    automation_pipeline()

    # Keep the main thread alive to allow the scheduler to run in the background
    app.run(host='0.0.0.0', port=5000)

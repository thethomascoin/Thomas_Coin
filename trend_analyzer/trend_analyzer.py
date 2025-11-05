import sqlite3
import os

DATABASE = 'trends.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    return conn

def create_table():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS trends (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            keyword TEXT NOT NULL,
            title TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def get_trending_keywords():
    """
    Placeholder function to get trending keywords.
    In a real application, this would call a trend API.
    """
    # This requires a TREND_API_KEY environment variable
    api_key = os.getenv('TREND_API_KEY')
    if not api_key:
        raise ValueError("TREND_API_KEY environment variable not set.")

    print(f"Fetching trends with API key: {api_key[:4]}...")
    return ["Trending Sport Highlight", "New Meme", "Finance Tip", "Tech Review", "Cooking Hack"]

def store_trends(trends):
    conn = get_db()
    cursor = conn.cursor()
    for trend in trends:
        title = f"Viral Video Idea: {trend}"
        cursor.execute("INSERT INTO trends (keyword, title) VALUES (?, ?)", (trend, title))
    conn.commit()
    conn.close()

def create_videos_table():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS videos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trend_id INTEGER,
            video_path TEXT NOT NULL,
            tiktok_video_id TEXT,
            youtube_video_id TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (trend_id) REFERENCES trends (id)
        )
    ''')
    conn.commit()
    conn.close()

def store_video_metadata(trend_id, video_path, tiktok_video_id, youtube_video_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO videos (trend_id, video_path, tiktok_video_id, youtube_video_id)
        VALUES (?, ?, ?, ?)
    """, (trend_id, video_path, tiktok_video_id, youtube_video_id))
    conn.commit()
    conn.close()

if __name__ == '__main__':
    create_table()
    create_videos_table()
    trends = get_trending_keywords()
    store_trends(trends)
    print("Trends stored successfully.")
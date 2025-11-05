# Viral Video Automation Agent

This project is a serverless application that automates the process of identifying viral trends, creating short-form videos based on those trends, and publishing them to TikTok and YouTube Shorts.

## Project Structure

- `app.py`: The main Flask application that orchestrates the entire workflow.
- `requirements.txt`: A list of all the Python dependencies required for this project.
- `trend_analyzer/`: This directory contains the module for identifying trending topics.
  - `trend_analyzer.py`: This script fetches trending keywords and stores them in a local SQLite database.
- `video_creator/`: This directory contains the module for generating videos.
  - `video_creator.py`: This script uses MoviePy to create videos based on the trending keywords.
- `social_poster/`: This directory contains the module for posting videos to social media.
  - `social_poster.py`: This script contains mock functions for uploading videos to TikTok and YouTube.
- `trends.db`: A SQLite database that stores the trending keywords.

## Setup Instructions

### 1. Clone the repository

```bash
git clone <repository-url>
cd viral-video-automation-agent
```

### 2. Install dependencies

It is highly recommended to use a virtual environment to manage the project's dependencies.

```bash
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
pip install -r requirements.txt
```

This project also requires `ImageMagick` to be installed on your system. You can install it using your system's package manager.

**For Debian/Ubuntu:**
```bash
sudo apt-get update
sudo apt-get install imagemagick
```

### 3. Configure Environment Variables

This project requires several environment variables to be set for the various APIs it uses. Create a `.env` file in the root of the project and add the following variables:

```
TREND_API_KEY=your_trend_api_key
TIKTOK_SECRET=your_tiktok_secret
YOUTUBE_CLIENT_ID=your_youtube_client_id
YOUTUBE_CLIENT_SECRET=your_youtube_client_secret
```

- `TREND_API_KEY`: Your API key for the trend identification service.
- `TIKTOK_SECRET`: Your secret key for the TikTok API.
- `YOUTUBE_CLIENT_ID`: Your client ID for the YouTube Data API.
- `YOUTUBE_CLIENT_SECRET`: Your client secret for the YouTube Data API.

You may also need to set the `IMAGEMAGICK_BINARY` environment variable to the path of your ImageMagick `convert` binary. For example:

`export IMAGEMAGICK_BINARY=/usr/bin/convert`

## How to Run

To start the automation pipeline, run the `app.py` script:

```bash
python app.py
```

This will start the Flask application and the APScheduler, which will run the automation pipeline once a day. The pipeline will also run immediately on the first start.

The application will perform the following steps:

1.  **Trend Analysis**: Fetches the top 5 trending keywords and stores them in the `trends.db` database.
2.  **Video Generation**: Selects the top 3 trends and generates a short video for each.
3.  **Social Media Posting**: Uploads the generated videos to TikTok and YouTube Shorts.

## Future Scaling

The current implementation uses a local SQLite database. For future scaling, you can migrate to a more robust database like PostgreSQL. You will need to modify the `get_db` function in `trend_analyzer/trend_analyzer.py` to connect to your PostgreSQL database.

"""
Module 1: YouTube Audio Downloader

This module handles:
- Validating YouTube URLs
- Downloading audio from YouTube videos
- Saving audio files to the downloads folder

Uses yt-dlp (more reliable than pytube for YouTube downloads)
"""

import os
import re
import subprocess
from pathlib import Path
import yt_dlp


def is_valid_youtube_url(url: str) -> bool:
    """
    Check if a URL is a valid YouTube URL.
    
    What this function does:
    - Takes a URL string as input
    - Checks if it matches YouTube URL patterns
    - Returns True if valid, False otherwise
    
    Examples of valid URLs:
    - https://www.youtube.com/watch?v=VIDEO_ID
    - https://youtu.be/VIDEO_ID
    - https://youtube.com/watch?v=VIDEO_ID
    
    :param url: The YouTube URL to validate
    :return: True if valid YouTube URL, False otherwise
    """
    # These are common YouTube URL patterns
    youtube_patterns = [
        r'(https?://)?(www\.)?(youtube|youtu|youtube-nocookie)\.(com|be)/',
        r'(https?://)?(www\.)?youtube\.com/watch\?v=',
        r'(https?://)?youtu\.be/',
    ]
    
    # Check if the URL matches any pattern
    for pattern in youtube_patterns:
        if re.search(pattern, url):
            return True
    
    return False


def download_audio(youtube_url: str, download_folder: str = "downloads") -> str:
    """
    Download audio from a YouTube video using yt-dlp.
    
    What this function does:
    1. Validates the YouTube URL
    2. Uses yt-dlp to download audio (more reliable than pytube)
    3. Downloads best quality audio as MP3
    4. Saves it to the downloads folder
    5. Returns the path to the downloaded file
    
    :param youtube_url: The YouTube video URL
    :param download_folder: Folder where audio will be saved (default: "downloads")
    :return: Path to the downloaded audio file
    :raises ValueError: If URL is invalid
    :raises Exception: If download fails
    """
    
    # Step 1: Validate the URL
    if not is_valid_youtube_url(youtube_url):
        raise ValueError(f"Invalid YouTube URL: {youtube_url}")
    
    # Step 2: Create the downloads folder if it doesn't exist
    # Path() is a modern way to handle file paths in Python
    download_path = Path(download_folder)
    download_path.mkdir(parents=True, exist_ok=True)
    # parents=True: creates parent directories if needed
    # exist_ok=True: doesn't error if folder already exists
    
    try:
        print(f"Connecting to YouTube: {youtube_url}")
        
        # Step 3: Configure yt-dlp options
        # yt-dlp is a powerful tool that handles YouTube API changes well
        ydl_opts = {
            # Download only audio (best quality available)
            'format': 'bestaudio/best',
            # Output file path template
            # %(title)s = video title, %(ext)s = file extension
            'outtmpl': str(download_path / '%(title)s.%(ext)s'),
            # Quiet mode (less verbose output)
            'quiet': False,
            # Show progress
            'progress_hooks': [lambda d: print(f"Downloading... {d.get('_percent_str', '')}") if d.get('status') == 'downloading' else None],
        }
        
        # Try to add MP3 conversion if FFmpeg is available
        # If FFmpeg is not installed, it will download in original format (webm/m4a)
        try:
            # Check if FFmpeg is available
            subprocess.run(['ffmpeg', '-version'], 
                         capture_output=True, 
                         check=True, 
                         timeout=2)
            # FFmpeg is available, add MP3 conversion
            ydl_opts['postprocessors'] = [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',  # Audio quality (192 kbps)
            }]
            print("Note: Converting to MP3 format...")
        except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired, Exception):
            # FFmpeg not available, download in original format
            print("Note: FFmpeg not found. Downloading in original audio format.")
            print("      (Audio will work fine, just might be .webm or .m4a instead of .mp3)")
        
        # Step 4: Create yt-dlp downloader and get video info
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # First, get video information (title, etc.)
            info = ydl.extract_info(youtube_url, download=False)
            video_title = info.get('title', 'Unknown')
            print(f"Video: {video_title}")
            
            # Step 5: Download the audio
            print("Downloading audio...")
            ydl.download([youtube_url])
        
        # Step 6: Find the downloaded file
        # yt-dlp saves files with the video title as filename
        # We need to find the MP3 file that was just created
        safe_title = "".join(c for c in video_title if c.isalnum() or c in (' ', '-', '_')).strip()
        
        # Look for the MP3 file in the downloads folder
        # yt-dlp might sanitize the filename, so we search for recently created MP3 files
        mp3_files = list(download_path.glob("*.mp3"))
        
        if not mp3_files:
            # If no MP3 found, try to find any audio file
            audio_files = list(download_path.glob("*.*"))
            # Filter for common audio extensions
            audio_extensions = ['.mp3', '.m4a', '.webm', '.opus']
            audio_files = [f for f in audio_files if f.suffix.lower() in audio_extensions]
            
            if audio_files:
                # Get the most recently created file
                output_path = max(audio_files, key=lambda p: p.stat().st_mtime)
            else:
                raise Exception("Downloaded file not found. Check the downloads folder.")
        else:
            # Get the most recently created MP3 file
            output_path = max(mp3_files, key=lambda p: p.stat().st_mtime)
        
        print(f"✓ Audio downloaded successfully!")
        print(f"  Saved to: {output_path}")
        
        # Step 7: Return the path to the downloaded file
        return str(output_path)
        
    except yt_dlp.utils.DownloadError as e:
        # yt-dlp specific errors
        error_msg = str(e)
        if "Private video" in error_msg or "Sign in" in error_msg:
            raise Exception(f"Video is private or requires sign-in: {youtube_url}")
        elif "Video unavailable" in error_msg or "does not exist" in error_msg:
            raise Exception(f"Video is unavailable: {youtube_url}")
        else:
            raise Exception(f"Download error: {error_msg}")
    except Exception as e:
        # Catch any other unexpected errors
        error_msg = str(e)
        if "FFmpeg" in error_msg or "ffmpeg" in error_msg:
            raise Exception(
                "FFmpeg not found. yt-dlp needs FFmpeg to convert audio to MP3.\n"
                "Install FFmpeg: https://ffmpeg.org/download.html\n"
                "Or the audio will be downloaded in its original format."
            )
        raise Exception(f"Error downloading audio: {error_msg}")


# Example usage (for testing):
if __name__ == "__main__":
    # This block only runs if you run this file directly (not when imported)
    # It's useful for testing the module
    
    # Test URL (replace with a real YouTube URL)
    test_url = "https://youtu.be/D9_2qtD8flo"
    
    try:
        audio_file = download_audio(test_url)
        print(f"\n✓ Success! Audio file: {audio_file}")
    except Exception as e:
        print(f"\n✗ Error: {e}")

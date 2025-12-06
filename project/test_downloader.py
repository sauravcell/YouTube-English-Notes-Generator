"""
Simple test script for the downloader module.

How to use:
1. Activate your virtual environment
2. Run: python test_downloader.py
3. Enter a YouTube URL when prompted
"""

from modules.downloader import download_audio, is_valid_youtube_url


def test_url_validation():
    """Test the URL validation function."""
    print("=" * 60)
    print("TEST 1: URL Validation")
    print("=" * 60)
    
    # Test valid URLs
    valid_urls = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "https://youtu.be/dQw4w9WgXcQ",
        "http://youtube.com/watch?v=dQw4w9WgXcQ",
    ]
    
    print("\nTesting VALID URLs:")
    for url in valid_urls:
        result = is_valid_youtube_url(url)
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"  {status}: {url}")
    
    # Test invalid URLs
    invalid_urls = [
        "https://google.com",
        "not a url",
        "https://vimeo.com/123456",
    ]
    
    print("\nTesting INVALID URLs:")
    for url in invalid_urls:
        result = is_valid_youtube_url(url)
        status = "✓ PASS" if not result else "✗ FAIL"
        print(f"  {status}: {url}")
    
    print("\n" + "=" * 60 + "\n")


def test_download():
    """Test the download function with a real YouTube URL."""
    print("=" * 60)
    print("TEST 2: Audio Download")
    print("=" * 60)
    
    # Ask user for a YouTube URL
    print("\nEnter a YouTube URL to test download:")
    print("(Example: https://www.youtube.com/watch?v=VIDEO_ID)")
    youtube_url = input("URL: ").strip()
    
    if not youtube_url:
        print("✗ No URL provided. Skipping download test.")
        return
    
    # Validate URL first
    if not is_valid_youtube_url(youtube_url):
        print(f"✗ Invalid YouTube URL: {youtube_url}")
        return
    
    try:
        print(f"\nStarting download...")
        print("-" * 60)
        
        # Download the audio
        audio_file = download_audio(youtube_url, download_folder="downloads")
        
        print("-" * 60)
        print(f"\n✓ SUCCESS!")
        print(f"  Audio file saved to: {audio_file}")
        print(f"  You can now use this file for transcription.")
        
    except ValueError as e:
        print(f"\n✗ Validation Error: {e}")
    except Exception as e:
        print(f"\n✗ Download Error: {e}")
        print("\nPossible reasons:")
        print("  - Video is private or unavailable")
        print("  - Network connection issue")
        print("  - YouTube changed their API")
        print("  - Video is age-restricted")


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("DOWNLOADER MODULE TEST")
    print("=" * 60)
    
    # Run URL validation tests
    test_url_validation()
    
    # Ask if user wants to test download
    print("Do you want to test audio download? (y/n): ", end="")
    response = input().strip().lower()
    
    if response == 'y' or response == 'yes':
        test_download()
    else:
        print("\nSkipping download test.")
        print("You can test download later by running this script again.")
    
    print("\n" + "=" * 60)
    print("Testing complete!")
    print("=" * 60 + "\n")





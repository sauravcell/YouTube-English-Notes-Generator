"""
Test script for the summarizer module.

How to use:
1. Set your GEMINI_API_KEY (see SETUP_API_KEY.md)
2. Run: python test_summarizer.py
3. Select a transcript file to summarize
"""

from pathlib import Path
from modules.summarizer import summarize_text, setup_gemini
import os


def test_api_key():
    """Test if API key is configured."""
    print("=" * 60)
    print("TESTING GEMINI API SETUP")
    print("=" * 60)
    
    api_key = os.getenv("GEMINI_API_KEY", "")

    if not api_key:
        # Try to load from config
        try:
            from config import GEMINI_API_KEY
            api_key = GEMINI_API_KEY
        except ImportError:
            pass
    
    print(f"testing api key: os.getenv = {api_key}")

    if not api_key:
        print("\n✗ API Key not found!")
        print("\nPlease set your GEMINI_API_KEY:")
        print("  1. Set environment variable: $env:GEMINI_API_KEY='your_key'")
        print("  2. Create .env file with: GEMINI_API_KEY=your_key")
        print("  3. Or edit config.py")
        print("\nSee SETUP_API_KEY.md for detailed instructions.")
        return False
    
    try:
        setup_gemini(api_key)
        print("\n✓ API Key configured successfully!")
        return True
    except Exception as e:
        print(f"\n✗ Error: {e}")
        return False


def find_transcript_files():
    """Find all transcript text files."""
    downloads_path = Path("downloads")
    
    if not downloads_path.exists():
        return []
    
    # Look for .txt files
    txt_files = list(downloads_path.glob("*.txt"))
    return sorted(txt_files)


def test_summarization():
    """Test the summarization function."""
    print("\n" + "=" * 60)
    print("SUMMARIZER MODULE TEST")
    print("=" * 60)
    
    # Step 1: Check API key
    if not test_api_key():
        return
    
    # Step 2: Find transcript files
    print("\nSearching for transcript files...")
    transcript_files = find_transcript_files()
    
    if not transcript_files:
        print("✗ No transcript files found in downloads/ folder.")
        print("  Please transcribe an audio file first using test_transcriber.py")
        return
    
    # Step 3: Display available files
    print(f"\nFound {len(transcript_files)} transcript file(s):")
    for i, file in enumerate(transcript_files, 1):
        file_size = file.stat().st_size / 1024  # Size in KB
        print(f"  {i}. {file.name} ({file_size:.1f} KB)")
    
    # Step 4: Let user select a file
    print("\nSelect a transcript file to summarize:")
    print("  (Enter number, or 'q' to quit)")
    choice = input("Choice: ").strip().lower()
    
    if choice == 'q':
        print("Cancelled.")
        return
    
    try:
        file_index = int(choice) - 1
        if file_index < 0 or file_index >= len(transcript_files):
            print("✗ Invalid selection.")
            return
        
        selected_file = transcript_files[file_index]
        
    except ValueError:
        print("✗ Invalid input. Please enter a number.")
        return
    
    # Step 5: Read transcript
    print(f"\nReading transcript: {selected_file.name}")
    try:
        with open(selected_file, 'r', encoding='utf-8') as f:
            transcript_text = f.read()
        
        if not transcript_text.strip():
            print("✗ File is empty.")
            return
        
        print(f"  Transcript length: {len(transcript_text)} characters")
        
    except Exception as e:
        print(f"✗ Error reading file: {e}")
        return
    
    # Step 6: Ask for style
    print("\nSelect summary style:")
    print("  1. Study Notes (recommended) - Organized with bullet points")
    print("  2. Detailed - Comprehensive coverage")
    print("  3. Concise - Only key points")
    print("\n  (Press Enter for default: Study Notes)")
    
    style_choice = input("Choice (1-3): ").strip()
    style_map = {"1": "study_notes", "2": "detailed", "3": "concise"}
    style = style_map.get(style_choice, "study_notes")
    
    # Step 7: Get title
    title = selected_file.stem  # Filename without extension
    print(f"\nTitle: {title}")
    print("  (Press Enter to use filename, or type custom title)")
    custom_title = input("Custom title: ").strip()
    if custom_title:
        title = custom_title
    
    # Step 8: Summarize
    print(f"\n{'='*60}")
    print("GENERATING SUMMARY")
    print(f"{'='*60}")
    print(f"File: {selected_file.name}")
    print(f"Style: {style}")
    print(f"Title: {title}")
    print(f"{'='*60}\n")
    
    try:
        summary = summarize_text(
            transcript_text=transcript_text,
            title=title,
            style=style
        )
        
        # Step 9: Display results
        print("\n" + "=" * 60)
        print("SUMMARY GENERATED")
        print("=" * 60)
        print(summary)
        print("=" * 60)
        
        # Step 10: Save to file
        print("\nSave summary to file? (y/n): ", end="")
        save_choice = input().strip().lower()
        
        if save_choice == 'y':
            output_file = selected_file.with_suffix('.summary.md')
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(summary)
            print(f"✓ Saved to: {output_file}")
        
        print("\n" + "=" * 60)
        print("Test complete!")
        print("=" * 60 + "\n")
        
    except ValueError as e:
        print(f"\n✗ Configuration Error: {e}")
    except Exception as e:
        print(f"\n✗ Error during summarization: {e}")
        print("\nPossible reasons:")
        print("  - Invalid API key")
        print("  - API quota exceeded")
        print("  - Network connection issue")
        print("  - Gemini API temporarily unavailable")


if __name__ == "__main__":
    test_summarization()




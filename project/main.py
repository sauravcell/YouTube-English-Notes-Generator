"""
YouTube → English Notes Generator (Main Application)

This is the main entry point that connects all modules:
1. Downloader - Downloads YouTube audio
2. Transcriber - Transcribes audio to text
3. Summarizer - Creates study notes using Gemini
4. Exporter - Exports notes to multiple formats

Run this script to process a YouTube video end-to-end.
"""

import os
import sys
from pathlib import Path
from datetime import datetime

# Import all modules
from modules.downloader import download_audio, is_valid_youtube_url
from modules.transcriber import transcribe_audio, get_clean_text
from modules.summarizer import summarize_text, setup_gemini
from modules.exporter import export_notes


def print_header():
    """Print application header."""
    print("\n" + "="*70)
    print(" " * 15 + "YouTube → English Notes Generator")
    print("="*70)
    print("  Downloads → Transcribes → Summarizes → Exports")
    print("="*70 + "\n")


def print_step(step_num: int, step_name: str, description: str = ""):
    """Print step header."""
    print(f"\n{'='*70}")
    print(f"STEP {step_num}: {step_name}")
    if description:
        print(f"  {description}")
    print(f"{'='*70}\n")


def process_youtube_video(
    youtube_url: str,
    download_folder: str = "downloads",
    whisper_model: str = "base",
    translate_to_english: bool = True,
    summary_style: str = "study_notes",
    export_formats: list = ["txt", "md", "pdf"],
    gemini_api_key: str = None
) -> dict:
    """
    Process a YouTube video through the complete pipeline.
    
    What this function does:
    1. Downloads audio from YouTube
    2. Transcribes audio to text
    3. Summarizes transcript into study notes
    4. Exports notes to multiple formats
    
    :param youtube_url: YouTube video URL
    :param download_folder: Folder for downloads
    :param whisper_model: Whisper model size (tiny, base, small, medium, large)
    :param translate_to_english: Whether to translate non-English audio
    :param summary_style: Summary style (study_notes, detailed, concise)
    :param export_formats: List of formats to export (txt, md, pdf)
    :param gemini_api_key: Gemini API key (optional, uses config if not provided)
    :return: Dictionary with paths to all created files
    """
    
    results = {
        "audio_file": None,
        "transcript_file": None,
        "summary": None,
        "exported_files": {}
    }
    
    try:
        # STEP 1: Download Audio
        print_step(1, "DOWNLOADING AUDIO", "Getting audio from YouTube...")
        
        if not is_valid_youtube_url(youtube_url):
            raise ValueError(f"Invalid YouTube URL: {youtube_url}")
        
        audio_file = download_audio(youtube_url, download_folder)
        results["audio_file"] = audio_file
        print(f"✓ Audio downloaded: {audio_file}\n")
        
        # STEP 2: Transcribe Audio
        print_step(2, "TRANSCRIBING AUDIO", "Converting speech to text...")
        
        transcription_result = transcribe_audio(
            audio_file_path=audio_file,
            model_size=whisper_model,
            translate_to_english=translate_to_english
        )
        
        transcript_text = get_clean_text(transcription_result)
        video_title = Path(audio_file).stem
        
        # Save transcript to file
        transcript_file = Path(audio_file).with_suffix('.txt')
        with open(transcript_file, 'w', encoding='utf-8') as f:
            f.write(transcript_text)
        
        results["transcript_file"] = str(transcript_file)
        print(f"✓ Transcript saved: {transcript_file}\n")
        print(f"  Language: {transcription_result['language_name']}")
        print(f"  Text length: {len(transcript_text)} characters\n")
        
        # STEP 3: Summarize Transcript
        print_step(3, "SUMMARIZING", "Creating study notes with Gemini...")
        
        summary = summarize_text(
            transcript_text=transcript_text,
            title=video_title,
            style=summary_style,
            api_key=gemini_api_key
        )
        
        results["summary"] = summary
        print(f"✓ Summary generated ({len(summary)} characters)\n")
        
        # STEP 4: Export Notes
        print_step(4, "EXPORTING", "Saving notes to files...")
        
        output_path = Path(download_folder) / video_title
        exported_files = export_notes(
            notes_content=summary,
            output_path=str(output_path),
            formats=export_formats,
            title=video_title
        )
        
        results["exported_files"] = exported_files
        
        # Final Summary
        print("\n" + "="*70)
        print("PROCESSING COMPLETE!")
        print("="*70)
        print(f"\n✓ Audio: {results['audio_file']}")
        print(f"✓ Transcript: {results['transcript_file']}")
        print(f"\n✓ Exported Files:")
        for format_type, file_path in exported_files.items():
            print(f"  - {format_type.upper()}: {file_path}")
        print("\n" + "="*70 + "\n")
        
        return results
        
    except ValueError as e:
        print(f"\n✗ Validation Error: {e}\n")
        raise
    except KeyboardInterrupt:
        print("\n\n⚠ Process interrupted by user.\n")
        raise
    except Exception as e:
        print(f"\n✗ Error: {e}\n")
        print("Partial results:")
        for key, value in results.items():
            if value:
                print(f"  - {key}: {value}")
        raise


def interactive_mode():
    """Run the application in interactive mode."""
    print_header()
    
    # Get YouTube URL
    print("Enter a YouTube URL to process:")
    print("  (Example: https://www.youtube.com/watch?v=VIDEO_ID)")
    youtube_url = input("\nURL: ").strip()
    
    if not youtube_url:
        print("✗ No URL provided. Exiting.")
        return
    
    # Optional: Advanced settings
    print("\n" + "-"*70)
    print("Advanced Settings (Press Enter for defaults)")
    print("-"*70)
    
    # Whisper model
    print("\nWhisper Model:")
    print("  1. tiny (fastest, ~39 MB)")
    print("  2. base (recommended, ~74 MB)")
    print("  3. small (~244 MB)")
    print("  4. medium (~769 MB)")
    print("  5. large (best, ~1550 MB)")
    model_choice = input("Choice (1-5, default: 2): ").strip()
    model_map = {"1": "tiny", "2": "base", "3": "small", "4": "medium", "5": "large"}
    whisper_model = model_map.get(model_choice, "base")
    
    # Translation
    translate_choice = input("\nTranslate to English? (y/n, default: y): ").strip().lower()
    translate_to_english = translate_choice != 'n'
    
    # Summary style
    print("\nSummary Style:")
    print("  1. Study Notes (recommended)")
    print("  2. Detailed")
    print("  3. Concise")
    style_choice = input("Choice (1-3, default: 1): ").strip()
    style_map = {"1": "study_notes", "2": "detailed", "3": "concise"}
    summary_style = style_map.get(style_choice, "study_notes")
    
    # Export formats
    print("\nExport Formats:")
    print("  1. All (TXT, MD, PDF)")
    print("  2. TXT + MD")
    print("  3. PDF only")
    format_choice = input("Choice (1-3, default: 1): ").strip()
    format_map = {
        "1": ["txt", "md", "pdf"],
        "2": ["txt", "md"],
        "3": ["pdf"]
    }
    export_formats = format_map.get(format_choice, ["txt", "md", "pdf"])
    
    print("\n" + "="*70)
    print("STARTING PROCESSING...")
    print("="*70)
    
    # Process the video
    try:
        results = process_youtube_video(
            youtube_url=youtube_url,
            whisper_model=whisper_model,
            translate_to_english=translate_to_english,
            summary_style=summary_style,
            export_formats=export_formats
        )
        
        print("\n🎉 Success! All files created.")
        print("\nYou can now find your study notes in the downloads folder.")
        
    except Exception as e:
        print(f"\n❌ Processing failed: {e}")
        print("\nPlease check:")
        print("  - YouTube URL is valid and accessible")
        print("  - Internet connection is working")
        print("  - Gemini API key is set (for summarization)")
        print("  - FFmpeg is installed (for transcription)")


def main():
    """Main entry point."""
    try:
        # Check if running with command line arguments
        if len(sys.argv) > 1:
            # Command line mode
            youtube_url = sys.argv[1]
            print_header()
            results = process_youtube_video(youtube_url)
        else:
            # Interactive mode
            interactive_mode()
            
    except KeyboardInterrupt:
        print("\n\n⚠ Interrupted by user. Exiting.\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Fatal error: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()


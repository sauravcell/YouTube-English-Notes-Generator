"""
Simple test script for the transcriber module.

How to use:
1. Make sure you have an audio file in the downloads folder
2. Activate your virtual environment
3. Run: python test_transcriber.py
4. Select an audio file to transcribe
"""

from pathlib import Path
from modules.transcriber import transcribe_audio, get_clean_text


def list_audio_files(download_folder: str = "downloads"):
    """List all audio files in the downloads folder."""
    download_path = Path(download_folder)
    
    if not download_path.exists():
        print(f"Downloads folder not found: {download_folder}")
        return []
    
    # Common audio file extensions
    audio_extensions = ['.mp3', '.webm', '.m4a', '.wav', '.ogg', '.opus', '.flac']
    
    # Find all audio files
    audio_files = []
    for ext in audio_extensions:
        audio_files.extend(download_path.glob(f"*{ext}"))
        audio_files.extend(download_path.glob(f"*{ext.upper()}"))
    
    return sorted(audio_files)


def test_transcription():
    """Test the transcription function."""
    print("\n" + "="*60)
    print("TRANSCRIBER MODULE TEST")
    print("="*60)
    
    # Step 1: Find audio files
    print("\nSearching for audio files in downloads folder...")
    audio_files = list_audio_files()
    
    if not audio_files:
        print("✗ No audio files found in downloads folder.")
        print("  Please download an audio file first using test_downloader.py")
        return
    
    # Step 2: Display available files
    print(f"\nFound {len(audio_files)} audio file(s):")
    for i, audio_file in enumerate(audio_files, 1):
        file_size = audio_file.stat().st_size / (1024 * 1024)  # Size in MB
        print(f"  {i}. {audio_file.name} ({file_size:.2f} MB)")
    
    # Step 3: Let user select a file
    print("\nSelect an audio file to transcribe:")
    print("  (Enter number, or 'q' to quit)")
    choice = input("Choice: ").strip().lower()
    
    if choice == 'q':
        print("Cancelled.")
        return
    
    try:
        file_index = int(choice) - 1
        if file_index < 0 or file_index >= len(audio_files):
            print("✗ Invalid selection.")
            return
        
        selected_file = audio_files[file_index]
        
    except ValueError:
        print("✗ Invalid input. Please enter a number.")
        return
    
    # Step 4: Ask for model size
    print("\nSelect Whisper model size:")
    print("  1. tiny   - Fastest, least accurate (~39 MB)")
    print("  2. base   - Good balance, RECOMMENDED (~74 MB)")
    print("  3. small  - Better accuracy (~244 MB)")
    print("  4. medium - High accuracy (~769 MB)")
    print("  5. large  - Best accuracy, slowest (~1550 MB)")
    print("\n  (Press Enter for default: base)")
    
    model_choice = input("Choice (1-5): ").strip()
    model_map = {
        "1": "tiny",
        "2": "base",
        "3": "small",
        "4": "medium",
        "5": "large"
    }
    model_size = model_map.get(model_choice, "base")
    
    # Step 5: Ask about translation
    print("\nTranslate to English? (y/n, default: y): ", end="")
    translate_choice = input().strip().lower()
    translate_to_english = translate_choice != 'n'
    
    # Step 6: Transcribe
    print(f"\n{'='*60}")
    print(f"Starting transcription...")
    print(f"File: {selected_file.name}")
    print(f"Model: {model_size}")
    print(f"Translate: {translate_to_english}")
    print(f"{'='*60}\n")
    
    try:
        # Transcribe the audio
        result = transcribe_audio(
            audio_file_path=str(selected_file),
            model_size=model_size,
            translate_to_english=translate_to_english
        )
        
        # Display results
        print("\n" + "="*60)
        print("TRANSCRIPTION RESULTS")
        print("="*60)
        print(f"Language: {result['language_name']} ({result['language']})")
        print(f"Translated: {'Yes' if result['is_translated'] else 'No'}")
        print(f"Text length: {len(result['text'])} characters")
        print(f"Number of segments: {len(result['segments'])}")
        print("\n" + "-"*60)
        print("TRANSCRIPTION TEXT:")
        print("-"*60)
        print(result['text'])
        print("-"*60)
        
        # Option to save to file
        print("\nSave transcription to file? (y/n): ", end="")
        save_choice = input().strip().lower()
        
        if save_choice == 'y':
            output_file = selected_file.with_suffix('.txt')
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(result['text'])
            print(f"✓ Saved to: {output_file}")
        
        print("\n" + "="*60)
        print("Test complete!")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n✗ Error during transcription: {e}")
        print("\nPossible reasons:")
        print("  - Audio file is corrupted")
        print("  - File format not supported")
        print("  - Not enough memory (try smaller model)")
        print("  - FFmpeg not found (needed for some formats)")


if __name__ == "__main__":
    test_transcription()





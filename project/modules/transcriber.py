"""
Module 2: Audio Transcriber

This module handles:
- Loading Whisper AI model (offline)
- Transcribing audio files to text
- Detecting the language automatically
- Translating non-English audio to English
- Returning clean, formatted text

Uses OpenAI Whisper (runs completely offline)
"""

import os
import subprocess
from pathlib import Path
import whisper
import torch


# Global variable to store the loaded model
# This way we only load it once and reuse it for multiple transcriptions
_whisper_model = None


def check_ffmpeg_installed() -> bool:
    """
    Check if FFmpeg is installed and accessible.
    
    Whisper requires FFmpeg to process audio files.
    This function checks if FFmpeg is available in the system PATH.
    
    :return: True if FFmpeg is installed, False otherwise
    """
    try:
        # Try to run ffmpeg -version command
        result = subprocess.run(
            ['ffmpeg', '-version'],
            capture_output=True,
            timeout=5,
            check=True
        )
        return True
    except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
        return False


def load_whisper_model(model_size: str = "base") -> whisper.Whisper:
    """
    Load the Whisper model into memory.
    
    What this function does:
    - Checks if FFmpeg is installed (required for audio processing)
    - Loads a pre-trained Whisper model (downloads if first time)
    - Models are stored locally after first download
    - Keeps the model in memory for reuse (faster for multiple files)
    
    Model sizes (from smallest to largest):
    - "tiny"   : Fastest, least accurate (~39 MB)
    - "base"   : Good balance (~74 MB) - RECOMMENDED
    - "small"  : Better accuracy (~244 MB)
    - "medium" : High accuracy (~769 MB)
    - "large"  : Best accuracy (~1550 MB) - slowest
    
    Note: For translation, avoid "turbo" model (it doesn't translate well)
    
    :param model_size: Size of Whisper model to load (default: "base")
    :return: Loaded Whisper model object
    """
    global _whisper_model
    
    # Check if FFmpeg is installed first
    if not check_ffmpeg_installed():
        raise Exception(
            "FFmpeg is not installed or not in PATH.\n\n"
            "Whisper requires FFmpeg to process audio files.\n"
            "Please install FFmpeg:\n"
            "  1. Download from: https://ffmpeg.org/download.html\n"
            "  2. Extract to a folder (e.g., C:\\ffmpeg)\n"
            "  3. Add C:\\ffmpeg\\bin to your system PATH\n"
            "  4. Restart your terminal/IDE\n\n"
            "Or use a package manager:\n"
            "  - Chocolatey: choco install ffmpeg\n"
            "  - Scoop: scoop install ffmpeg\n"
            "  - Winget: winget install ffmpeg"
        )
    
    # If model is already loaded, return it (saves time)
    if _whisper_model is not None:
        print(f"Using already loaded Whisper model")
        return _whisper_model
    
    print(f"Loading Whisper model: {model_size}")
    print("  (This may take a minute on first run - model downloads automatically)")
    
    try:
        # Step 1: Set custom cache directory (on D drive instead of C drive)
        # This ensures Whisper models are stored in your project directory
        # Path: D:\AI_ML\gemini_env\.cache\whisper
        project_root = Path(__file__).parent.parent.parent  # Go up to project root (gemini_env)
        custom_cache_dir = project_root / ".cache" / "whisper"
        custom_cache_dir.mkdir(parents=True, exist_ok=True)
        
        # Set environment variable for Whisper to use custom cache
        os.environ["XDG_CACHE_HOME"] = str(project_root / ".cache")
        print(f"  Using cache: {custom_cache_dir}")
        
        # Step 2: Load the model
        # whisper.load_model() downloads the model if it's not already cached
        # Models are now stored in: D:\AI_ML\gemini_env\.cache\whisper\ (instead of C drive)
        # Whisper automatically uses GPU if CUDA is available
        _whisper_model = whisper.load_model(model_size, download_root=str(custom_cache_dir))
        
        # Step 2: Check if we're using CPU or GPU
        device = "CPU" if _whisper_model.device.type == "cpu" else "GPU"
        if device == "GPU":
            gpu_name = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "Unknown"
            print(f"  ✓ Model loaded successfully on {device} ({gpu_name})")
            print(f"  ✓ GPU acceleration enabled - transcription will be much faster!")
        else:
            print(f"  ✓ Model loaded successfully on {device}")
            print(f"  ⚠ Using CPU - transcription will be slower. Consider installing CUDA-enabled PyTorch for GPU acceleration.")
        
        return _whisper_model
        
    except Exception as e:
        raise Exception(f"Failed to load Whisper model: {str(e)}")


def transcribe_audio(
    audio_file_path: str,
    model_size: str = "base",
    translate_to_english: bool = True,
    language: str = None
) -> dict:
    """
    Transcribe an audio file to text using Whisper.
    
    What this function does:
    1. Loads the Whisper model (if not already loaded)
    2. Detects the language in the audio (if not specified)
    3. Transcribes audio to text
    4. Translates to English if needed
    5. Returns a dictionary with transcription results
    
    :param audio_file_path: Path to the audio file (.mp3, .webm, .wav, etc.)
    :param model_size: Whisper model size (default: "base")
    :param translate_to_english: If True, translates non-English to English (default: True)
    :param language: Language code (e.g., "en", "hi", "es"). If None, auto-detects
    :return: Dictionary with keys:
        - "text": Full transcription text
        - "language": Detected language code
        - "segments": List of transcription segments with timestamps
        - "is_translated": Whether translation was performed
    """
    
    # Step 1: Validate that the audio file exists
    audio_path = Path(audio_file_path)
    if not audio_path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_file_path}")
    
    print(f"\n{'='*60}")
    print(f"TRANSCRIBING AUDIO")
    print(f"{'='*60}")
    print(f"File: {audio_path.name}")
    
    # Step 2: Load the Whisper model
    # This is the "brain" that understands speech
    model = load_whisper_model(model_size)
    
    # Step 3: Prepare transcription options
    # These options tell Whisper how to process the audio
    transcribe_options = {
        # Language: None means "auto-detect"
        # You can specify: "en" (English), "hi" (Hindi), "es" (Spanish), etc.
        "language": language,
        
        # Task: "transcribe" = keep original language, "translate" = translate to English
        "task": "translate" if translate_to_english else "transcribe",
        
        # Verbose: Show progress during transcription
        "verbose": True,
        
        # Temperature: Controls randomness (0.0 = deterministic, higher = more creative)
        # We use 0.0 for most accurate transcription
        "temperature": 0.0,
    }
    
    # Step 4: Detect language if not specified
    if language is None:
        print("\nDetecting language...")
        try:
            # Load audio file
            audio = whisper.load_audio(str(audio_path))
            
            # Make audio spectrogram (visual representation of sound)
            # Whisper needs this format to understand the audio
            mel = whisper.log_mel_spectrogram(audio).to(model.device)
            
            # Detect the language
            _, probs = model.detect_language(mel)
            detected_language = max(probs, key=probs.get)
            detected_language_name = whisper.tokenizer.LANGUAGES[detected_language]
            
            print(f"  Detected language: {detected_language_name} ({detected_language})")
            
            # Update options with detected language
            transcribe_options["language"] = detected_language
            
        except Exception as e:
            print(f"  Warning: Could not detect language: {e}")
            print("  Proceeding with auto-detection during transcription...")
    
    # Step 5: Transcribe the audio
    # This is where the magic happens!
    print(f"\nTranscribing audio...")
    print("  (This may take a while for long videos)")
    print("  Processing audio in 30-second chunks...")
    
    try:
        # model.transcribe() does the actual transcription
        # It processes the audio file and converts speech to text
        result = model.transcribe(str(audio_path), **transcribe_options)
        
        # Step 6: Extract the results
        # result is a dictionary containing:
        # - "text": The full transcription
        # - "language": The detected language
        # - "segments": List of segments with timestamps
        
        transcription_text = result["text"].strip()
        detected_lang = result.get("language", "unknown")
        is_translated = translate_to_english and detected_lang != "en"
        
        # Step 7: Format the output
        output = {
            "text": transcription_text,
            "language": detected_lang,
            "language_name": whisper.tokenizer.LANGUAGES.get(detected_lang, "Unknown"),
            "segments": result.get("segments", []),
            "is_translated": is_translated,
        }
        
        # Step 8: Display summary
        print(f"\n{'='*60}")
        print(f"TRANSCRIPTION COMPLETE")
        print(f"{'='*60}")
        print(f"Language: {output['language_name']} ({output['language']})")
        if is_translated:
            print(f"Translation: Translated to English")
        print(f"Text length: {len(transcription_text)} characters")
        print(f"Number of segments: {len(output['segments'])}")
        print(f"{'='*60}\n")
        
        return output
        
    except Exception as e:
        raise Exception(f"Transcription failed: {str(e)}")


def get_clean_text(transcription_result: dict) -> str:
    """
    Extract clean text from transcription result.
    
    This is a helper function that just returns the text part,
    making it easier to use the transcription in other modules.
    
    :param transcription_result: Dictionary returned by transcribe_audio()
    :return: Clean transcription text (string)
    """
    return transcription_result.get("text", "")


# Example usage (for testing):
if __name__ == "__main__":
    # This block only runs if you run this file directly (not when imported)
    # It's useful for testing the module
    
    # Test with one of your downloaded audio files
    # Replace with actual path to your audio file
    test_audio = "downloads/Microwave Oven ｜ How does it work？.webm"
    
    if not Path(test_audio).exists():
        print(f"Test audio file not found: {test_audio}")
        print("Please update the path or download an audio file first.")
    else:
        try:
            # Transcribe the audio
            result = transcribe_audio(
                audio_file_path=test_audio,
                model_size="base",  # Use "base" for good balance of speed/accuracy
                translate_to_english=True
            )
            
            # Print the transcription
            print("\n" + "="*60)
            print("TRANSCRIPTION TEXT:")
            print("="*60)
            print(result["text"])
            print("="*60)
            
        except Exception as e:
            print(f"\n✗ Error: {e}")


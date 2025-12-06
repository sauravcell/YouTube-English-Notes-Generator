# YouTube → English Notes Generator

A Python application that downloads YouTube videos, transcribes them, summarizes into study notes, and exports to multiple formats.

## 📖 First Time Setup?

**New to this project?** Start here: **[INSTALLATION.md](../INSTALLATION.md)** - Complete step-by-step installation guide for developers.

## 🎯 Features

- ✅ **Download YouTube Audio** - Downloads audio from any YouTube video
- ✅ **Transcribe Audio** - Converts speech to text using Whisper AI (GPU-accelerated)
- ✅ **Auto-Translate** - Automatically translates non-English audio to English
- ✅ **AI Summarization** - Creates study notes using Google Gemini API
- ✅ **Multiple Export Formats** - Exports to TXT, MD, and PDF
- ✅ **Fully Automated** - Complete pipeline from URL to study notes

## 📋 Requirements

- Python 3.12
- FFmpeg (for audio processing)
- NVIDIA GPU (optional, for faster transcription)
- Google Gemini API Key (for summarization)

## 🚀 Quick Start

> ⚠️ **First time?** Make sure you've completed the [installation guide](../INSTALLATION.md) first!

### 1. Activate Virtual Environment

```powershell
# Windows PowerShell
.\venv\Scripts\Activate.ps1
cd project
```

```bash
# macOS/Linux
source venv/bin/activate
cd project
```

### 2. Set Gemini API Key

See [SETUP_API_KEY.md](SETUP_API_KEY.md) for detailed instructions, or use one of these quick methods:

```powershell
# Option 1: Environment variable (Windows PowerShell)
$env:GEMINI_API_KEY="your_api_key_here"

# Option 2: Create .env file in project folder
echo "GEMINI_API_KEY=your_api_key_here" > .env
```

### 3. Run the Application

**Interactive Mode:**
```powershell
python main.py
```

**Command Line Mode:**
```powershell
python main.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

## 📁 Project Structure

```
project/
├── main.py                 # Main application (run this!)
├── config.py              # API key configuration
├── modules/
│   ├── downloader.py      # Downloads YouTube audio
│   ├── transcriber.py      # Transcribes audio to text
│   ├── summarizer.py      # Creates study notes
│   └── exporter.py        # Exports to multiple formats
├── downloads/             # Output folder
├── test_downloader.py     # Test downloader module
├── test_transcriber.py    # Test transcriber module
├── test_summarizer.py     # Test summarizer module
└── test_exporter.py       # Test exporter module
```

## 🔧 Module Testing

Test individual modules:

```powershell
# Test downloader
python test_downloader.py

# Test transcriber
python test_transcriber.py

# Test summarizer
python test_summarizer.py

# Test exporter
python test_exporter.py
```

## 📝 Usage Examples

### Basic Usage

```python
from main import process_youtube_video

results = process_youtube_video(
    youtube_url="https://www.youtube.com/watch?v=VIDEO_ID"
)
```

### Advanced Usage

```python
results = process_youtube_video(
    youtube_url="https://www.youtube.com/watch?v=VIDEO_ID",
    whisper_model="base",              # tiny, base, small, medium, large
    translate_to_english=True,         # Auto-translate non-English
    summary_style="study_notes",       # study_notes, detailed, concise
    export_formats=["txt", "md", "pdf"] # Export formats
)
```

## 🎨 Output Files

After processing, you'll get:

- `video_title.webm` - Downloaded audio file
- `video_title.txt` - Full transcript
- `video_title.txt` - Study notes (plain text)
- `video_title.md` - Study notes (markdown)
- `video_title.pdf` - Study notes (PDF)

All files are saved in the `downloads/` folder.

## ⚙️ Configuration

### Whisper Models

- **tiny** - Fastest, least accurate (~39 MB)
- **base** - Good balance, recommended (~74 MB)
- **small** - Better accuracy (~244 MB)
- **medium** - High accuracy (~769 MB)
- **large** - Best accuracy, slowest (~1550 MB)

### Summary Styles

- **study_notes** - Organized with bullet points (recommended)
- **detailed** - Comprehensive coverage
- **concise** - Only key points

## 🐛 Troubleshooting

### FFmpeg Not Found
- Install FFmpeg and add to PATH
- See: https://ffmpeg.org/download.html

### GPU Not Used
- Install PyTorch with CUDA: `pip install torch --index-url https://download.pytorch.org/whl/cu124`
- Verify: `python -c "import torch; print(torch.cuda.is_available())"`

### Gemini API Errors
- Check API key is set correctly
- Verify API quota in Google AI Studio
- Check internet connection

### Module Not Found
- Make sure virtual environment is activated
- Install missing packages: `pip install package_name`

## 📚 Dependencies

All dependencies are listed in `requirements.txt`. Install with:
```bash
pip install -r requirements.txt
```

Main packages:
- `yt-dlp` - YouTube downloading
- `openai-whisper` - Audio transcription
- `google-generativeai` - AI summarization
- `torch` - Deep learning (with CUDA for GPU)
- `reportlab` / `fpdf` - PDF generation

See [INSTALLATION.md](../INSTALLATION.md) for complete setup instructions.

## 🔐 Security Notes

- Never commit `config.py` or `.env` files
- Keep your Gemini API key secure
- Don't share API keys publicly

## 📄 License

This project is for educational purposes.

## 🙏 Credits

- OpenAI Whisper for transcription
- Google Gemini for summarization
- yt-dlp for YouTube downloading

---

**Happy Learning! 📚**




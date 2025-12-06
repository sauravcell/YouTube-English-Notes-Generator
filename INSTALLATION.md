# Installation Guide

This guide will help you set up the YouTube → English Notes Generator project on your local machine.

## 📋 Prerequisites

Before you begin, make sure you have the following installed:

- **Python 3.12** (or Python 3.10+)
- **Git** (to clone the repository)
- **FFmpeg** (for audio processing)
- **NVIDIA GPU** (optional, but recommended for faster transcription)

---

## 🚀 Step-by-Step Installation

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd gemini_env
```

### Step 2: Create a Virtual Environment

**On Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**On Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

> 💡 **Tip:** Your terminal prompt should show `(venv)` when the virtual environment is active.

### Step 3: Install Python Dependencies

Navigate to the project folder and install required packages:

```bash
cd project
pip install -r requirements.txt
```

> ⚠️ **Note:** If you encounter any errors, make sure your virtual environment is activated.

### Step 4: Install FFmpeg

FFmpeg is required for audio processing. Follow the instructions for your operating system:

#### Windows:
1. Download FFmpeg from [https://ffmpeg.org/download.html](https://ffmpeg.org/download.html)
2. Extract the zip file
3. Add FFmpeg to your system PATH:
   - Open "Environment Variables" in Windows Settings
   - Add the `bin` folder path to your PATH variable
   - Example: `C:\ffmpeg\bin`
4. Verify installation:
   ```powershell
   ffmpeg -version
   ```

#### macOS:
```bash
brew install ffmpeg
```

#### Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install ffmpeg
```

### Step 5: Set Up Google Gemini API Key

You need a Gemini API key for the summarization feature. Follow these steps:

1. **Get your API key:**
   - Go to [Google AI Studio](https://ai.google.com/studio)
   - Sign in with your Google account
   - Click "Get API Key" or navigate to the API Keys section
   - Create a new API key
   - Copy the API key (it looks like: `AIzaSy...`)

2. **Set the API key** (choose one method):

   **Option A: Using .env file (Recommended)**
   ```bash
   # Create a .env file in the project folder
   echo "GEMINI_API_KEY=your_api_key_here" > .env
   ```
   
   **Option B: Using environment variable**
   
   Windows PowerShell:
   ```powershell
   $env:GEMINI_API_KEY="your_api_key_here"
   ```
   
   Windows Command Prompt:
   ```cmd
   set GEMINI_API_KEY=your_api_key_here
   ```
   
   macOS/Linux:
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   ```

   **Option C: Edit config.py (Not recommended for production)**
   - Open `project/config.py`
   - Replace the empty string with your API key:
     ```python
     GEMINI_API_KEY = "your_api_key_here"
     ```

> ⚠️ **Security Note:** Never commit your API key to Git. The `.env` and `config.py` files are already in `.gitignore`.

### Step 6: Verify Installation

Test that everything is set up correctly:

```bash
# Test downloader
python test_downloader.py

# Test transcriber
python test_transcriber.py

# Test summarizer (requires API key)
python test_summarizer.py

# Test exporter
python test_exporter.py
```

---

## 🎯 Quick Start

Once installation is complete, you can start using the application:

**Interactive Mode:**
```bash
python main.py
```

**Command Line Mode:**
```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

---

## 🔧 Optional: GPU Setup (For Faster Transcription)

If you have an NVIDIA GPU, you can accelerate transcription:

1. **Install CUDA-enabled PyTorch:**
   ```bash
   pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124
   ```

2. **Verify GPU is available:**
   ```bash
   python -c "import torch; print(torch.cuda.is_available())"
   ```
   Should output `True` if GPU is detected.

> 💡 **Note:** GPU setup is optional. The application works fine on CPU, just slower.

---

## 🐛 Troubleshooting

### Problem: "FFmpeg not found"
**Solution:**
- Make sure FFmpeg is installed and added to your PATH
- Restart your terminal after adding FFmpeg to PATH
- Verify with: `ffmpeg -version`

### Problem: "Module not found" errors
**Solution:**
- Make sure your virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`
- Check you're in the correct directory (`project/`)

### Problem: "GEMINI_API_KEY not set"
**Solution:**
- Follow Step 5 above to set your API key
- Make sure the `.env` file is in the `project/` folder (not root)
- Restart your terminal after setting environment variables

### Problem: "CUDA/GPU not working"
**Solution:**
- GPU setup is optional - the app works on CPU
- If you want GPU, make sure you have NVIDIA drivers installed
- Install CUDA-enabled PyTorch (see Optional GPU Setup above)

### Problem: "Permission denied" (macOS/Linux)
**Solution:**
- Use `python3` instead of `python`
- Make sure you have write permissions in the project directory

### Problem: "PowerShell execution policy" (Windows)
**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 📦 Project Structure

After installation, your project should look like this:

```
gemini_env/
├── venv/                    # Virtual environment (don't edit)
├── project/
│   ├── main.py              # Main application
│   ├── config.py           # API configuration
│   ├── requirements.txt    # Python dependencies
│   ├── modules/            # Core modules
│   │   ├── downloader.py
│   │   ├── transcriber.py
│   │   ├── summarizer.py
│   │   └── exporter.py
│   ├── downloads/          # Output folder (created automatically)
│   └── test_*.py           # Test scripts
└── .gitignore
```

---

## ✅ Installation Checklist

Before you start coding, make sure you've completed:

- [ ] Cloned the repository
- [ ] Created and activated virtual environment
- [ ] Installed Python dependencies (`pip install -r requirements.txt`)
- [ ] Installed FFmpeg and added to PATH
- [ ] Set up Gemini API key
- [ ] Tested at least one module (`python test_downloader.py`)
- [ ] Verified the main app runs (`python main.py`)

---

## 🆘 Need Help?

If you're stuck:

1. Check the [README.md](project/README.md) for usage examples
2. Review the [SETUP_API_KEY.md](project/SETUP_API_KEY.md) for API key setup
3. Check the troubleshooting section above
4. Verify all prerequisites are installed correctly

---

## 🎉 You're All Set!

Once you've completed all steps, you're ready to start working on the project. Happy coding!

---

**Last Updated:** 2025


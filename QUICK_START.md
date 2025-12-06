# Quick Start Guide

**For new developers joining this project**

## 🚀 Get Started in 5 Minutes

1. **Read the full installation guide:** [INSTALLATION.md](INSTALLATION.md)
2. **Clone and setup:**
   ```bash
   git clone <repository-url>
   cd gemini_env
   python -m venv venv
   # Activate venv (see INSTALLATION.md for your OS)
   cd project
   pip install -r requirements.txt
   ```
3. **Set API key:**
   ```bash
   # Create .env file in project/ folder
   echo "GEMINI_API_KEY=your_key_here" > .env
   ```
4. **Test it:**
   ```bash
   python test_downloader.py
   ```

## 📚 Documentation

- **[INSTALLATION.md](INSTALLATION.md)** - Complete setup guide
- **[project/README.md](project/README.md)** - Project overview and usage
- **[project/SETUP_API_KEY.md](project/SETUP_API_KEY.md)** - API key setup details

## ✅ Pre-flight Checklist

Before starting work, ensure:
- [ ] Python 3.10+ installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] FFmpeg installed and in PATH
- [ ] Gemini API key configured
- [ ] At least one test script runs successfully

---

**Need help?** Check [INSTALLATION.md](INSTALLATION.md) troubleshooting section.


# How to Set Up Gemini API Key

## Step 1: Get Your API Key

1. Go to [Google AI Studio](https://ai.google.com/studio)
2. Sign in with your Google account
3. Click "Get API Key" or go to API Keys section
4. Create a new API key
5. Copy the API key (it looks like: `AIzaSy...`)

## Step 2: Set the API Key

You have **3 options** to set your API key:

### Option 1: Environment Variable (Recommended)
```powershell
# In PowerShell (temporary - only for current session)
$env:GEMINI_API_KEY="your_api_key_here"

# Or set permanently in Windows:
# System Properties → Environment Variables → Add new variable
```

### Option 2: Create .env File (Easy)
1. Create a file named `.env` in the `project` folder
2. Add this line:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```
3. Replace `your_api_key_here` with your actual API key

### Option 3: Edit config.py (Less Secure)
1. Open `project/config.py`
2. Find the line: `GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")`
3. Change it to: `GEMINI_API_KEY = "your_api_key_here"`

## Step 3: Test It

Run the test script:
```powershell
python test_summarizer.py
```

## Important Notes

- ⚠️ **Never share your API key publicly**
- ⚠️ **Don't commit .env or config.py to Git** (already in .gitignore)
- ✅ **Free tier**: Gemini has a generous free tier
- ✅ **Rate limits**: Check Google AI Studio for current limits




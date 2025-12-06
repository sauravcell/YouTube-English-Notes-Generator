"""
Module 3: Text Summarizer

This module handles:
- Taking transcript text as input
- Using Google Gemini API to create study notes
- Formatting output as clean, structured study notes
- Handling API errors and rate limits

Uses Google Gemini API (requires internet connection)
"""

import os
import sys
from pathlib import Path
import google.generativeai as genai

# Add project root to path to import config
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

try:
    from config import GEMINI_API_KEY
except ImportError:
    # If config.py doesn't exist, try environment variable
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

def setup_gemini(api_key: str = None) -> bool:
    """
    Configure Gemini API with API key.
    
    What this function does:
    - Sets up the Gemini API client
    - Validates the API key
    - Returns True if successful, False otherwise
    
    :param api_key: Gemini API key (if None, uses config or environment variable)
    :return: True if setup successful, False otherwise
    """
    global GEMINI_API_KEY
    
    # Use provided key, or config key, or environment variable
    if api_key:
        GEMINI_API_KEY = api_key
    elif not GEMINI_API_KEY:
        GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    
    if not GEMINI_API_KEY:
        raise ValueError(
            "Gemini API key not found!\n"
            "Please set it in one of these ways:\n"
            "  1. Environment variable: GEMINI_API_KEY=your_key\n"
            "  2. Create config.py with: GEMINI_API_KEY = 'your_key'\n"
            "  3. Pass it directly to setup_gemini(api_key='your_key')"
        )
    
    # Configure Gemini
    genai.configure(api_key=GEMINI_API_KEY)
    return True


def summarize_text(
    transcript_text: str,
    title: str = "Study Notes",
    style: str = "study_notes",
    api_key: str = None
) -> str:
    """
    Summarize transcript text into study notes using Gemini API.
    
    What this function does:
    1. Sets up Gemini API
    2. Creates a prompt for study notes
    3. Sends transcript to Gemini
    4. Formats the response as study notes
    5. Returns formatted summary
    
    :param transcript_text: The transcript text to summarize
    :param title: Title for the study notes (default: "Study Notes")
    :param style: Style of summary ("study_notes", "detailed", "concise")
    :param api_key: Optional API key (if not set in config)
    :return: Formatted study notes as string
    """
    
    # Step 1: Setup Gemini API
    try:
        setup_gemini(api_key)
    except ValueError as e:
        raise ValueError(str(e))
    
    # Step 2: Check if transcript is too long
    # Gemini has token limits, so we may need to chunk long transcripts
    max_chunk_length = 30000  # Characters (roughly 7500 tokens)
    
    if len(transcript_text) > max_chunk_length:
        print(f"⚠ Transcript is long ({len(transcript_text)} chars). Summarizing in chunks...")
        return summarize_long_text(transcript_text, title, style)
    
    # Step 3: Create prompt for Gemini
    prompt = create_summary_prompt(transcript_text, title, style)
    
    # Step 4: Call Gemini API
    print(f"\n{'='*60}")
    print("SUMMARIZING WITH GEMINI")
    print(f"{'='*60}")
    print("Sending request to Gemini API...")
    
    try:
        # Initialize the model (using gemini-2.5-flash - faster and free tier friendly)
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        # Generate summary
        response = model.generate_content(
            prompt,
            generation_config=genai.types.GenerationConfig(
                temperature=0.3,  # Lower = more focused, less creative
                top_p=0.8,
                top_k=40,
            )
        )
        
        # Extract text from response
        summary_text = response.text
        
        print("✓ Summary generated successfully!")
        print(f"{'='*60}\n")
        
        # Step 5: Format the output
        formatted_summary = format_study_notes(summary_text, title)
        
        return formatted_summary
        
    except Exception as e:
        error_msg = str(e)
        if "API_KEY_INVALID" in error_msg or "401" in error_msg:
            raise ValueError("Invalid Gemini API key. Please check your API key.")
        elif "429" in error_msg or "quota" in error_msg.lower():
            raise ValueError("API quota exceeded. Please check your Gemini API limits.")
        elif "503" in error_msg or "unavailable" in error_msg.lower():
            raise ValueError("Gemini API is temporarily unavailable. Please try again later.")
        else:
            raise Exception(f"Error calling Gemini API: {error_msg}")


def summarize_long_text(transcript_text: str, title: str, style: str) -> str:
    """
    Summarize long text by splitting into chunks.
    
    For very long transcripts, we split them into chunks,
    summarize each chunk, then combine the summaries.
    """
    chunk_size = 30000  # Characters per chunk
    chunks = []
    
    # Split text into chunks
    for i in range(0, len(transcript_text), chunk_size):
        chunk = transcript_text[i:i + chunk_size]
        chunks.append(chunk)
    
    print(f"Processing {len(chunks)} chunks...")
    
    # Summarize each chunk
    chunk_summaries = []
    for i, chunk in enumerate(chunks, 1):
        print(f"  Summarizing chunk {i}/{len(chunks)}...")
        prompt = create_summary_prompt(chunk, f"{title} - Part {i}", style)
        
        try:
            model = genai.GenerativeModel('gemini-2.5-flash')
            response = model.generate_content(prompt)
            chunk_summaries.append(response.text)
        except Exception as e:
            print(f"  ⚠ Error in chunk {i}: {e}")
            continue
    
    # Combine summaries
    combined_text = "\n\n".join(chunk_summaries)
    
    # Create final summary of all chunks
    print("Creating final summary...")
    final_prompt = create_summary_prompt(
        combined_text,
        title,
        style,
        is_final=True
    )
    
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(final_prompt)
        return format_study_notes(response.text, title)
    except Exception as e:
        # If final summary fails, return combined summaries
        return format_study_notes(combined_text, title)


def create_summary_prompt(
    text: str,
    title: str,
    style: str,
    is_final: bool = False
) -> str:
    """
    Create a prompt for Gemini to generate study notes.
    
    :param text: Text to summarize
    :param title: Title for the notes
    :param style: Style of summary
    :param is_final: Whether this is a final summary of summaries
    :return: Formatted prompt string
    """
    
    if is_final:
        instruction = """
You are creating a final comprehensive study notes document from multiple summary sections.
Combine and organize all the information into a single, well-structured study notes document.
"""
    else:
        instruction = """
You are an expert at creating study notes from video transcripts.
Your task is to create clear, organized, and comprehensive study notes.
"""
    
    style_instructions = {
        "study_notes": """
Format the study notes with:
- Clear headings and subheadings
- Bullet points for key information
- Organized sections by topic
- Important takeaways highlighted
- Easy to read and study from
""",
        "detailed": """
Create a detailed summary with:
- Comprehensive coverage of all topics
- In-depth explanations
- Examples and context
- Multiple levels of detail
""",
        "concise": """
Create a concise summary with:
- Only the most important points
- Brief explanations
- Key takeaways only
- Maximum 20 bullet points
"""
    }
    
    style_guide = style_instructions.get(style, style_instructions["study_notes"])
    
    prompt = f"""{instruction}

{style_guide}

Create study notes from the following transcript:

Title: {title}

Transcript:
{text}

Please create well-organized study notes with:
1. A clear title
2. Key points as bullet points
3. Organized sections by topic
4. Important takeaways
5. Easy-to-read formatting

Study Notes:
"""
    
    return prompt


def format_study_notes(summary_text: str, title: str) -> str:
    """
    Format the Gemini response as clean study notes.
    
    :param summary_text: Raw summary text from Gemini
    :param title: Title for the notes
    :return: Formatted study notes
    """
    # Add title if not present
    if not summary_text.startswith("#"):
        formatted = f"# {title}\n\n"
    else:
        formatted = ""
    
    formatted += summary_text.strip()
    
    # Ensure proper spacing
    formatted = "\n".join(line for line in formatted.split("\n") if line.strip() or formatted.split("\n").index(line) == 0)
    
    return formatted


# Example usage (for testing):
if __name__ == "__main__":
    # Test with sample text
    sample_text = """
    This is a sample transcript. It contains information about a topic.
    The speaker explains various concepts and ideas. There are multiple points
    discussed throughout the video. The main takeaway is important information.
    """
    
    try:
        # You need to set your API key first!
        # Option 1: Set environment variable
        # os.environ["GEMINI_API_KEY"] = "your_key_here"
        
        # Option 2: Pass directly
        # result = summarize_text(sample_text, api_key="your_key_here")
        
        print("To test, set your GEMINI_API_KEY first!")
        print("Then run: python -c \"from modules.summarizer import summarize_text; print(summarize_text('your text'))\"")
        
    except Exception as e:
        print(f"Error: {e}")



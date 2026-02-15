import os

# Get your free API key from: https://aistudio.google.com/apikey
# Option A: Set environment variable (recommended): set GEMINI_API_KEY=your_key_here
# Option B: Paste your key below (replace the empty string)
API_KEY_FROM_FILE = "AIzaSyCODE0off2Q3OQG7mucEqUtRgBF_al4WvI"

GEMINI_API_KEY = (
    os.environ.get("GEMINI_API_KEY")
    or os.environ.get("GOOGLE_API_KEY")
    or API_KEY_FROM_FILE
)

if not GEMINI_API_KEY or "your_gemini_api_key" in GEMINI_API_KEY.lower():
    print(
        "Error: No valid Gemini API key.\n"
        "1. Go to https://aistudio.google.com/apikey\n"
        "2. Create or copy an API key\n"
        "3. Either set env var: set GEMINI_API_KEY=your_key_here\n"
        "   Or edit config.py and set API_KEY_FROM_FILE = \"your_key_here\""
    )
    raise SystemExit(1)

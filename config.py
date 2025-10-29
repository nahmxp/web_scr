# Configuration file for Web Scraper
# You can modify these settings to customize the app behavior

# Ollama Configuration
OLLAMA_HOST = "http://localhost:11434"
DEFAULT_MODEL = "mistral"

# Available models (add more if you have them installed)
AVAILABLE_MODELS = [
    "mistral",           # Recommended: Fast and accurate
    "neural-chat",       # Good for complex prompts
    "dolphin-mixtral",   # Excellent instruction following
    "llama2",            # General purpose
    "orca-mini",         # Lightweight and fast
]

# Extraction Settings
DEFAULT_TEMPERATURE = 0.3  # Lower = more consistent, Higher = more creative
MAX_PAGE_TEXT_LENGTH = 3000  # Maximum characters to send to AI
EXTRACTION_TIMEOUT = 60  # Seconds

# Web Scraping Settings
REQUEST_TIMEOUT = 10  # Seconds
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
MAX_LINKS_TO_DISPLAY = 10

# UI Settings
PAGE_LAYOUT = "wide"  # "wide" or "centered"
SHOW_DEBUG_INFO = False  # Set to True to see debug information

# Dataset Settings
CSV_SAVE_DIRECTORY = "./"  # Where to save CSV files
INCLUDE_TIMESTAMP_IN_FILENAME = True

# Data Fields to Include in CSV
CSV_COLUMNS = [
    "timestamp",
    "url",
    "page_title",
    "extraction_prompt",
    "extracted_data"
]

# Advanced: Custom extraction system prompt
# You can modify this to change how the AI extracts data
SYSTEM_PROMPT = """You are a data extraction specialist. 
Extract the requested information from the provided webpage content.
Return the extracted data in valid JSON format only.
Do not include any explanations or markdown formatting.
If data cannot be found, use null for missing values."""

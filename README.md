# 🕷️ AI-Powered Web Scraper Dataset Builder

A powerful Streamlit-based web scraper that uses local AI (Ollama) to intelligently extract and organize data from websites into structured datasets.

## ✨ Features

- 🌐 **Browser-like Interface**: Browse websites directly in Streamlit
- 🤖 **AI-Powered Extraction**: Use Ollama models to intelligently extract data
- 📊 **Dataset Building**: Accumulate data across multiple pages
- 🔗 **Link Navigation**: Click through links on pages
- 💾 **CSV Export**: Download your dataset in CSV format
- 📈 **Data Preview**: View extracted data in real-time
- 🎯 **Flexible Prompts**: Define custom extraction rules for each site

## 📋 Requirements

- Python 3.8+
- [Ollama](https://ollama.ai) installed and running locally
- Internet connection for web scraping

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Start Ollama

Make sure Ollama is running in the background:

```bash
# On Windows (if installed)
ollama serve

# Or if Ollama is already running as a service, just skip this step
```

### 3. Pull a Model (if not already done)

```bash
ollama pull mistral
```

Or pull other available models:
```bash
ollama pull neural-chat
ollama pull dolphin-mixtral
ollama pull llama2
```

### 4. Run the Application

```bash
streamlit run main.py
```

The app will open in your default browser at `http://localhost:8501`

## 📖 Usage Guide

### Step 1: Configure Settings
- In the sidebar, set your Ollama host (default: `http://localhost:11434`)
- Select your preferred AI model (recommended: **mistral** for speed and quality)

### Step 2: Enter a Website URL
- Type a website URL in the "Enter Website URL" field
- Press Enter to load the page
- View the page preview in the expandable section

### Step 3: Extract Data
- Describe what data you want to extract in the text area
- Examples:
  - "Extract all product names and prices"
  - "Extract all blog post titles and dates"
  - "Extract all contact information"
- Click **"🚀 Extract Data with AI"** button
- The AI will process the page and return structured data

### Step 4: Navigate and Collect
- Browse available links on the current page
- Click links to visit different pages
- Extract data from each page using custom prompts
- Data accumulates in the dataset

### Step 5: Export Dataset
- View all collected data in the preview table
- Click **"📥 Download CSV"** to export your complete dataset
- Or click **"💾 Save Session"** to save locally

## 🎯 Best Practices

### Model Selection
- **Mistral**: Fast, accurate, good for most tasks (⭐ Recommended)
- **Neural-Chat**: Conversational, good for complex prompts
- **Dolphin-Mixtral**: Excellent instruction following, but slower
- **Llama2**: General purpose, reliable
- **Orca-Mini**: Lightweight, good for simple extractions

### Extraction Prompts
Good prompts are specific and clear:
- ✅ "Extract product names, prices, and availability status"
- ✅ "Extract all article titles, authors, and publication dates"
- ✅ "Extract company names, contact emails, and phone numbers"

### Performance Tips
1. Use **Mistral** for best speed/quality balance
2. Limit page content to relevant sections
3. Use specific, clear extraction instructions
4. Monitor Ollama memory usage for large pages

## 📊 CSV Output Format

The exported CSV contains:
- `timestamp`: When the data was extracted
- `url`: The website URL
- `page_title`: The page title
- `extraction_prompt`: The prompt used
- `extracted_data`: The extracted data (JSON format)

Example CSV structure:
```
timestamp,url,page_title,extraction_prompt,extracted_data
2025-01-15T10:30:45.123456,https://example.com,Example Page,Extract product names,"{""products"": [{""name"": ""Product 1""}]}"
```

## ⚙️ Configuration

### Ollama Host
- Default: `http://localhost:11434`
- Change if Ollama is running on a different machine/port

### Models Available in Ollama
```bash
# List installed models
ollama list

# Pull new models
ollama pull <model-name>

# Remove a model
ollama rm <model-name>
```

## 🐛 Troubleshooting

### "Cannot connect to Ollama at http://localhost:11434"
- Ensure Ollama is running: `ollama serve`
- Check Ollama is accessible at the configured host
- Try restarting Ollama

### "Model not found"
- Pull the model first: `ollama pull <model-name>`
- Verify model name in Ollama: `ollama list`

### Slow Performance
- Switch to a faster model like Mistral
- Reduce page content size
- Upgrade your hardware (GPU recommended)

### Poor Extraction Quality
- Be more specific in your extraction prompt
- Try a different model
- Break complex extractions into smaller tasks

## 💡 Advanced Usage

### Custom Model Parameters
Modify the `temperature` and `stream` parameters in `main.py` line 181 for different extraction behaviors:
- Lower temperature (0.0-0.3): More consistent results
- Higher temperature (0.7-1.0): More creative/diverse results

### Processing Multiple Sites
1. Create different extraction prompts for different sites
2. Document your prompts for consistency
3. Export and combine datasets using pandas

## 📚 Dataset Analysis

After exporting, analyze your dataset:

```python
import pandas as pd
import json

# Load the dataset
df = pd.read_csv('dataset_20250115_103045.csv')

# Parse JSON data
df['data'] = df['extracted_data'].apply(json.loads)

# Analyze results
print(df[['timestamp', 'url', 'page_title']].head())
```

## 🔒 Privacy & Security

- All processing happens locally with Ollama
- No data is sent to external servers
- Data is stored only in your CSV files
- You control what data is extracted and stored

## 📝 License

This project is open source. Feel free to modify and extend it!

## 🤝 Contributing

Have improvements? Feel free to enhance the scraper:
- Better data extraction
- Additional export formats
- Advanced filtering options
- Batch processing

## 📞 Support

- Check the troubleshooting section above
- Review Ollama documentation: https://ollama.ai
- Streamlit docs: https://docs.streamlit.io

---

**Built with ❤️ using Streamlit, Ollama, and Beautiful Soup**

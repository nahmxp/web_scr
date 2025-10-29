# 🚀 Quick Setup Guide

## Prerequisites
- Python 3.8+ installed
- Ollama installed from https://ollama.ai

## Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

## Step 2: Ensure Ollama is Running

### Option A: Start Ollama (if not running as a service)
Double-click `start_ollama.bat` in this folder

### Option B: Use Ollama Service
If Ollama is already installed as a Windows service, it should be running automatically.

### Check Ollama Status
Open a terminal and run:
```bash
ollama list
```
You should see a list of installed models.

## Step 3: Pull a Model (First Time Only)
If this is your first time, pull the recommended model:

```bash
ollama pull mistral
```

**Other options:**
```bash
ollama pull neural-chat
ollama pull dolphin-mixtral
ollama pull llama2
ollama pull orca-mini
```

## Step 4: Run the Web Scraper
Double-click `run.bat` in this folder

Or from terminal:
```bash
streamlit run main.py
```

The app will automatically open in your browser at `http://localhost:8501`

## 🎯 First Run

1. **Configure Model**: Select "mistral" from the sidebar
2. **Enter URL**: Try `https://example.com`
3. **Extract Data**: Type something like "Extract the main heading and description"
4. **Click Button**: "🚀 Extract Data with AI"
5. **View Results**: Check the extracted data
6. **Download**: Click "📥 Download CSV" to save your dataset

## 📊 Example Websites to Try

- **News**: https://example.com
- **Documentation**: https://docs.python.org
- **E-commerce**: Any product page
- **Blog**: Your favorite blog

## ⚡ Performance Tips

- **Mistral**: ⭐ Best balance of speed and quality
- **Neural-Chat**: Good for complex extractions
- **Orca-Mini**: Fastest, good for simple tasks

## 🐛 Common Issues

### "Cannot connect to Ollama"
1. Check if Ollama is running
2. Double-click `start_ollama.bat`
3. Wait 10 seconds and try again

### "Model not found"
Run this command:
```bash
ollama pull mistral
```

### App won't start
1. Check Python is installed: `python --version`
2. Check dependencies: `pip list`
3. Try reinstalling: `pip install -r requirements.txt --force-reinstall`

## 💾 Your Data

- All datasets are saved as CSV files in the project folder
- Timestamps are included in filenames (e.g., `dataset_20250115_103045.csv`)
- Open with Excel, Google Sheets, or Python pandas

## 🎓 Learning Resources

- Streamlit: https://docs.streamlit.io
- Ollama: https://ollama.ai
- BeautifulSoup: https://www.crummy.com/software/BeautifulSoup
- Pandas: https://pandas.pydata.org

---

**Enjoy building your dataset! 🎉**

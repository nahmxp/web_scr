# 🚀 START HERE - Web Scraper Setup

Welcome! Follow these steps to get your AI-powered web scraper running in **2 minutes**.

## ⚡ Quick Start (Copy & Paste)

### 1. Open PowerShell in this folder and run:

```bash
pip install -r requirements.txt
```

### 2. Make sure Ollama is running:

```bash
ollama serve
```

*(Keep this terminal open)*

### 3. Open a NEW terminal in this folder and run:

```bash
streamlit run main.py
```

The browser will open automatically at `http://localhost:8501` ✨

## 🎯 Your First Extraction (30 seconds)

1. **Wait for page to load** - It will refresh automatically
2. **Check sidebar** - You'll see your Ollama models listed
3. **Click on model** - `qwen2.5:7b` is recommended for speed
4. **Enter URL** - Try `https://example.com`
5. **Press Enter** - Wait for page to load
6. **Write prompt** - Example: "Extract the main heading and first paragraph"
7. **Click button** - "🚀 Extract Data with AI"
8. **See results** - Data appears below!
9. **Download CSV** - Click "📥 Download CSV" when done

## 📋 What You Have

```
✅ main.py              - The Streamlit app
✅ config.py            - Customizable settings
✅ requirements.txt     - All dependencies
✅ run.bat              - Double-click to run
✅ start_ollama.bat     - Double-click to start Ollama
✅ README.md            - Full documentation
✅ SETUP_GUIDE.md       - Detailed setup
✅ QUICK_REFERENCE.txt  - Commands cheat sheet
✅ OLLAMA_404_FIX.md    - Fix 404 errors
```

## ⚡ Faster Way (Double-Click)

Instead of terminals, just:

1. Double-click **`start_ollama.bat`** - Starts Ollama
2. Wait 5 seconds
3. Double-click **`run.bat`** - Starts the app

Done! 🎉

## 🤖 Your Installed Models

You have these models ready to use:
- `qwen2.5:14b` - Best quality (but slower)
- `qwen2.5:7b` - **Recommended** (fast & good)
- `deepseek-r1:7b` - Very fast
- `llama2:latest` - Reliable
- `deepseek-coder:latest` - Good for structured data

Just select one from the sidebar!

## 🐛 Getting "404 Error"?

**This means the selected model isn't installed.**

Fix it:
1. Open **OLLAMA_404_FIX.md**
2. Or run: `ollama list` to see your models
3. Select one from the sidebar dropdown

## 📊 How It Works

```
You enter URL
    ↓
App loads website
    ↓
You describe what to extract
    ↓
Ollama AI processes it
    ↓
Data appears in table
    ↓
You click through links
    ↓
Each extraction = 1 CSV row
    ↓
Download complete dataset 💾
```

## 💡 Tips

- **First time?** Try example.com to learn the interface
- **Prompts matter** - Be specific: "Extract product names and prices" works better than "Extract data"
- **Speed vs Quality** - Use `qwen2.5:7b` for balance
- **Want better results?** Use `qwen2.5:14b` (takes longer)
- **Stuck?** Read **QUICK_REFERENCE.txt** - has all answers

## 📚 Documentation

| File | Purpose |
|------|---------|
| **START_HERE.md** | This file - quick start |
| **README.md** | Full features & guide |
| **SETUP_GUIDE.md** | Detailed setup instructions |
| **QUICK_REFERENCE.txt** | Commands & troubleshooting |
| **OLLAMA_404_FIX.md** | Fix 404 errors |
| **PROJECT_SUMMARY.md** | What's included |
| **config.py** | Settings to customize |

## 🆘 Troubleshooting

| Problem | Solution |
|---------|----------|
| **404 Error** | Read OLLAMA_404_FIX.md |
| **Can't start Ollama** | Run `ollama serve` manually |
| **App won't open** | Check if port 8501 is free |
| **No models showing** | Run `ollama list` to verify |
| **Slow extraction** | Switch to faster model in sidebar |

## 🔧 Common Commands

```bash
# List your models
ollama list

# Start Ollama
ollama serve

# Run the web scraper
streamlit run main.py

# Install new model
ollama pull qwen2.5:7b
```

## 🎓 Next Steps

1. **Try it out** - Follow "Your First Extraction" above
2. **Build a dataset** - Extract from 5-10 pages
3. **Download CSV** - Click download button
4. **Analyze data** - Open in Excel or Python
5. **Learn more** - Read README.md for advanced features

## ❓ FAQ

**Q: Do I need internet?**
A: Yes, to load websites. But all AI processing is local.

**Q: Is my data private?**
A: Yes! Everything runs on your computer. No cloud.

**Q: Can I use different sites?**
A: Yes! Any public website works.

**Q: Can I use the same extraction prompt for multiple pages?**
A: Yes! Great for building consistent datasets.

**Q: How do I combine multiple CSV files?**
A: Use Python pandas (see README.md for code).

## 📞 Still Need Help?

1. Check the **QUICK_REFERENCE.txt** - has most answers
2. Read **OLLAMA_404_FIX.md** - for 404 errors
3. Check **SETUP_GUIDE.md** - for setup issues
4. Review **README.md** - for features & advanced use

## 🎉 Ready?

```
1. Run: streamlit run main.py
2. Enter URL: https://example.com
3. Write prompt: "Extract main heading"
4. Click extract
5. See magic happen! ✨
```

---

**Happy web scraping! 🕷️**

Built with ❤️ using Streamlit + Ollama + BeautifulSoup

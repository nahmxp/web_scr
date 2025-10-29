# 🐛 Fixing Ollama 404 Error

If you're getting a **❌ Ollama error: 404** message, here's how to fix it:

## What Does 404 Mean?

A **404 error** means the model you selected is **not installed** in Ollama.

## Solution: Check & Install Models

### Step 1: Check What Models You Have

Open PowerShell or Command Prompt and run:

```bash
ollama list
```

You should see output like:
```
NAME                       ID              SIZE      MODIFIED     
qwen2.5:14b                7cdf5a0187d5    9.0 GB    5 days ago      
deepseek-r1:7b             755ced02ce7b    4.7 GB    2 weeks ago     
llama2:latest              78e26419b446    3.8 GB    8 weeks ago     
```

### Step 2: Use One of Your Installed Models

In the Streamlit app sidebar, select **one of the models from your list above**.

For example:
- ✅ `qwen2.5:14b` (best quality)
- ✅ `llama2:latest` (reliable)
- ✅ `deepseek-r1:7b` (fast)

### Step 3: Try Again

The 404 error should now be fixed!

## Want More Models?

### Option A: Install via Command Line

```bash
# Install qwen2.5
ollama pull qwen2.5:7b

# Install neural-chat
ollama pull neural-chat

# Install orca
ollama pull orca-mini

# Install mistral
ollama pull mistral
```

After installing, restart the Streamlit app and the new model will appear in the dropdown.

### Option B: View Ollama Hub

Visit https://ollama.ai/library to see all available models and their names.

## Quick Reference: Your Models

Based on your Ollama installation, you have:

| Model | Speed | Quality | Best For |
|-------|-------|---------|----------|
| `qwen2.5:14b` | 🐢 Slow | ⭐⭐⭐⭐⭐ Excellent | Complex extractions |
| `qwen2.5:7b` | ⚡ Fast | ⭐⭐⭐⭐ Very Good | Balanced use |
| `deepseek-r1:7b` | ⚡⚡ Very Fast | ⭐⭐⭐⭐ Very Good | Quick tasks |
| `llama2:latest` | ⚡ Fast | ⭐⭐⭐ Good | General purpose |
| `deepseek-coder:latest` | ⚡ Fast | ⭐⭐⭐⭐ Very Good | Code/structured data |

## Recommended Models to Try

**For Best Results:**
1. Start with `qwen2.5:7b` (good balance)
2. Use `qwen2.5:14b` for complex extractions
3. Fall back to `llama2:latest` if issues persist

## Still Getting 404?

### Check if Ollama is Running

```bash
ollama list
```

If this gives an error, Ollama isn't running:

```bash
# Start Ollama
ollama serve
```

Then try again in Streamlit.

### Check Model Name Spelling

Model names are case-sensitive! Use exact names from `ollama list`:
- ✅ `qwen2.5:14b` (correct)
- ❌ `Qwen2.5:14b` (wrong - uppercase)
- ❌ `qwen2.5` (wrong - missing tag)

### Try a Different Model

If one model gives 404, select another from the dropdown and try again.

## Advanced: Test Ollama Directly

To verify Ollama is working:

```bash
# PowerShell
Invoke-WebRequest -Uri "http://localhost:11434/api/tags" | ConvertFrom-Json

# Or using curl (if installed)
curl http://localhost:11434/api/tags
```

You should see your installed models in JSON format.

## Still Stuck?

Try this checklist:

- [ ] Run `ollama list` - do you see models?
- [ ] Select a model from the list above
- [ ] Click "Extract Data" again
- [ ] Check Ollama is running: `ollama list` works?
- [ ] Restart Streamlit app: Press `Ctrl+C` and run `streamlit run main.py` again
- [ ] Restart Ollama: Stop and run `ollama serve` again

## Need Help?

1. **Check SETUP_GUIDE.md** - Has troubleshooting section
2. **Check README.md** - Has FAQ section
3. **Visit Ollama**: https://ollama.ai
4. **Check your internet**: Some models need to be downloaded

---

✅ **Once you select the right model, everything should work!**

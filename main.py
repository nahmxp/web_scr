import streamlit as st
import pandas as pd
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import json
import os
from urllib.parse import urljoin, urlparse
import time

# Configure page
st.set_page_config(page_title="Web Scraper Dataset Builder", layout="wide", initial_sidebar_state="expanded")

# Initialize session state
if "dataset" not in st.session_state:
    st.session_state.dataset = []
if "current_url" not in st.session_state:
    st.session_state.current_url = ""
if "page_content" not in st.session_state:
    st.session_state.page_content = ""
if "extracted_data" not in st.session_state:
    st.session_state.extracted_data = []
if "visited_urls" not in st.session_state:
    st.session_state.visited_urls = set()

# Sidebar configuration
st.sidebar.title("⚙️ Configuration")

ollama_host = st.sidebar.text_input("Ollama Host", value="http://localhost:11434", help="URL where Ollama is running")

# Fetch available models from Ollama
available_models = ["qwen2.5:14b", "llama2:latest", "deepseek-r1:7b", "qwen2.5:7b", "deepseek-coder:latest"]
try:
    models_response = requests.get(f"{ollama_host}/api/tags", timeout=5)
    if models_response.status_code == 200:
        fetched_models = [m["name"] for m in models_response.json().get("models", [])]
        if fetched_models:
            available_models = fetched_models
except Exception as e:
    pass  # Use defaults if API call fails

model_name = st.sidebar.selectbox(
    "Select AI Model",
    available_models,
    help="Choose from your installed Ollama models"
)

st.sidebar.markdown("---")
st.sidebar.title("📊 Dataset Info")
st.sidebar.metric("Total Records", len(st.session_state.dataset))
st.sidebar.metric("Unique URLs Visited", len(st.session_state.visited_urls))

# Main title
st.title("🕷️ AI-Powered Web Scraper Dataset Builder")
st.markdown("*Extract and collect structured data from websites using AI*")

# Create main layout
col1, col2 = st.columns([1, 1], gap="medium")

with col1:
    st.subheader("🌐 Browser")
    
    # URL input
    url_input = st.text_input(
        "Enter Website URL",
        placeholder="https://example.com",
        key="url_input_field",
        label_visibility="collapsed"
    )
    
    if url_input and st.session_state.current_url != url_input:
        st.session_state.current_url = url_input
        st.session_state.visited_urls.add(url_input)
    
    # Display page content
    if st.session_state.current_url:
        with st.spinner(f"Loading {st.session_state.current_url}..."):
            try:
                headers = {
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
                }
                response = requests.get(st.session_state.current_url, headers=headers, timeout=10)
                response.raise_for_status()
                
                st.session_state.page_content = response.text
                
                # Display page preview
                st.success("✅ Page loaded successfully")
                
                with st.expander("📄 Page Preview"):
                    soup = BeautifulSoup(st.session_state.page_content, 'html.parser')
                    # Remove script and style elements
                    for script in soup(["script", "style"]):
                        script.decompose()
                    text = soup.get_text(separator=" ", strip=True)
                    st.markdown(f"**URL:** {st.session_state.current_url}")
                    st.markdown(f"**Page Title:** {soup.title.string if soup.title else 'N/A'}")
                    st.text_area("Page Text", text[:2000], height=150, disabled=True)
                    
            except Exception as e:
                st.error(f"❌ Error loading page: {str(e)}")
    
    # Extract links from current page
    if st.session_state.page_content:
        st.markdown("---")
        st.subheader("🔗 Available Links")
        
        soup = BeautifulSoup(st.session_state.page_content, 'html.parser')
        links = []
        
        for link in soup.find_all('a', href=True):
            href = link['href']
            text = link.get_text(strip=True)[:50]
            if href.startswith('http'):
                full_url = href
            else:
                full_url = urljoin(st.session_state.current_url, href)
            
            if full_url.startswith('http'):
                links.append({"text": text or "Link", "url": full_url})
        
        if links:
            for i, link in enumerate(links[:10]):  # Show first 10 links
                if st.button(f"🔗 {link['text']}", key=f"link_{i}"):
                    st.session_state.current_url = link['url']
                    st.session_state.visited_urls.add(link['url'])
                    st.rerun()
            
            if len(links) > 10:
                st.caption(f"... and {len(links) - 10} more links")

with col2:
    st.subheader("🤖 AI Data Extraction")
    
    if st.session_state.page_content:
        # Extraction prompt
        extraction_prompt = st.text_area(
            "What information do you want to extract?",
            placeholder="e.g., Extract all product names, prices, and descriptions from this page",
            height=100,
            help="Describe what data you want Ollama to extract from the page"
        )
        
        if st.button("🚀 Extract Data with AI", type="primary"):
            if not extraction_prompt:
                st.warning("Please enter an extraction prompt")
            else:
                with st.spinner("🤖 Ollama is processing..."):
                    try:
                        # Prepare page content
                        soup = BeautifulSoup(st.session_state.page_content, 'html.parser')
                        for script in soup(["script", "style"]):
                            script.decompose()
                        clean_text = soup.get_text(separator=" ", strip=True)[:3000]  # Limit text
                        
                        # Call Ollama
                        ollama_prompt = f"""Given the following webpage content, {extraction_prompt}
                        
Please extract the data in JSON format with clear, structured fields.

Webpage content:
{clean_text}

Return ONLY valid JSON, no markdown formatting, no explanations."""
                        
                        st.info(f"📡 Calling: {model_name} at {ollama_host}")
                        
                        response = requests.post(
                            f"{ollama_host}/api/generate",
                            json={
                                "model": model_name,
                                "prompt": ollama_prompt,
                                "stream": False,
                                "temperature": 0.3
                            },
                            timeout=120
                        )
                        
                        if response.status_code == 200:
                            result = response.json()
                            extracted_text = result.get("response", "")
                            
                            # Try to parse JSON
                            try:
                                # Clean up the response
                                json_start = extracted_text.find('{')
                                json_end = extracted_text.rfind('}') + 1
                                if json_start != -1 and json_end > json_start:
                                    json_str = extracted_text[json_start:json_end]
                                    extracted_json = json.loads(json_str)
                                else:
                                    extracted_json = {"raw_extraction": extracted_text}
                            except json.JSONDecodeError:
                                extracted_json = {"raw_extraction": extracted_text}
                            
                            # Add metadata
                            record = {
                                "timestamp": datetime.now().isoformat(),
                                "url": st.session_state.current_url,
                                "extraction_prompt": extraction_prompt,
                                "extracted_data": json.dumps(extracted_json),
                                "page_title": BeautifulSoup(st.session_state.page_content, 'html.parser').title.string or "N/A"
                            }
                            
                            st.session_state.dataset.append(record)
                            st.success("✅ Data extracted and added to dataset!")
                            
                            with st.expander("📊 Extracted Data"):
                                st.json(extracted_json)
                        elif response.status_code == 404:
                            st.error(f"❌ Error 404: Model '{model_name}' not found at {ollama_host}")
                            st.warning(f"📝 Available models: {', '.join(available_models[:5])}")
                            st.info("Try installing: `ollama pull llama2` or select another model from the sidebar")
                        else:
                            st.error(f"❌ Ollama error: {response.status_code} - {response.text}")
                    except requests.exceptions.ConnectionError:
                        st.error(f"❌ Cannot connect to Ollama at {ollama_host}")
                        st.info("Make sure Ollama is running: `ollama serve`")
                    except requests.exceptions.Timeout:
                        st.error("❌ Request timed out. Ollama might be processing a large request.")
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
        
        st.markdown("---")
        st.subheader("📈 Extracted Data Preview")
        
        if st.session_state.dataset:
            df = pd.DataFrame(st.session_state.dataset)
            st.dataframe(df, use_container_width=True, height=300)
        else:
            st.info("No data extracted yet. Use the extraction feature above!")

# Bottom section - Dataset management
st.markdown("---")
st.subheader("💾 Dataset Management")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📥 Download CSV", key="download_csv"):
        if st.session_state.dataset:
            df = pd.DataFrame(st.session_state.dataset)
            csv = df.to_csv(index=False)
            st.download_button(
                label="Download Dataset",
                data=csv,
                file_name=f"dataset_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        else:
            st.warning("No data to download")

with col2:
    if st.button("🗑️ Clear Dataset", key="clear_dataset"):
        st.session_state.dataset = []
        st.success("Dataset cleared")
        st.rerun()

with col3:
    if st.button("💾 Save Session", key="save_session"):
        if st.session_state.dataset:
            filename = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            df = pd.DataFrame(st.session_state.dataset)
            df.to_csv(filename, index=False)
            st.success(f"✅ Session saved to {filename}")
        else:
            st.warning("No data to save")

# Footer
st.markdown("---")
st.caption("🕷️ AI-Powered Web Scraper | Built with Streamlit + Ollama + Beautiful Soup")

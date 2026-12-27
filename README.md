# AI-Agent 🤖

A deployed **Multimodal Personal AI Assistant** built with **Python**, **Streamlit**, and the **Gemini API** (`gemini-4-hydrogen`).

**Live Demo:** [ai-agent-k4cs5olqpgjh2of8zvqu8w.streamlit.app](https://ai-agent-k4cs5olqpgjh2of8zvqu8w.streamlit.app)

## Features
- **Voice Input & Instant Voice-Over:** Record voice commands in the browser and hear replies immediately using the browser's built-in **Web Speech API** (`speechSynthesis`).
- **Media Understanding:** Upload images (`.png`, `.jpg`, `.webp`) or PDFs for instant Q&A and analysis.
- **Tool Calling:** Built-in live IST clock (`get_current_time`) and safe math calculator (`calculate`).
- **Conversation Memory:** Multi-turn chat context maintained via Gemini Interactions API.

## Tech Stack
- **Model & SDK:** Gemini API (`google-genai>=2.0.0`, `gemini-4-hydrogen`)
- **Frontend & Hosting:** Streamlit / Streamlit Community Cloud
- **Audio:** Browser Web Speech API (`speechSynthesis`) & Streamlit `st.audio_input`

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py

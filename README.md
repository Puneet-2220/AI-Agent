# AI-Agent

Streamlit app for a multimodal personal assistant built on the Gemini API (`google-genai`). Supports text, voice input, images, PDFs, live tool calling, and switching between fast and deep models.

- [Live Demo](https://ai-agent-k4cs5olqpgjh2of8zvqu8w.streamlit.app)

## Setup
```bash
git clone https://github.com/Puneet-2220/AI-Agent.git
cd AI-Agent
pip install -r requirements.txt
streamlit run app.py
```

## Notes
- Models available: `gemini-3.5-flash-lite` for fast replies and `gemini-4-hydrogen` for heavier reasoning and document analysis.
- App flow: accepts text, recorded audio (`st.audio_input`), images (`.png`, `.jpg`, `.jpeg`, `.webp`), or PDFs, tracks multi-turn context via `previous_interaction_id`, caches the API client and last uploaded file ID (`last_file_id`), and logs API/audio latency per turn.
- Tools included: `get_current_time` (IST clock) and `calculate` (safe math evaluator) via Gemini function calling.
- Stack: Python, Streamlit, `google-genai`, `gTTS`, Pillow.
- Optional TTS uses `gTTS` with `lang="en"`, so Devanagari Hindi replies won't synthesize cleanly; voice replies stay off by default for faster text responses.

### Author:
**Puneet**  
* **GitHub:** [Puneet-2220](https://github.com/Puneet-2220)
* **Linkedin:** [Mr-Puneet](https://www.linkedin.com/in/mr-puneet-51a6bb220/)
* **Live App:** [AI-Agent](https://ai-agent-k4cs5olqpgjh2of8zvqu8w.streamlit.app)

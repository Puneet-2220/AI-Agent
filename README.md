# AI-Agent (Multimodal Personal AI Assistant)

A deployed **Multimodal Personal AI Assistant** web application built with **Python**, **Streamlit**, and the **Gemini API** (`google-genai`), supporting **text, voice, images, PDFs, live tool calling**, and **dual-model switching** for fast vs. deep reasoning.

👉 [**Live Demo**](https://ai-agent-k4cs5olqpgjh2of8zvqu8w.streamlit.app)

### Key Features:

* **Dual-Model Switcher:** Switch seamlessly between **Fast / Lite (`gemini-3.5-flash-lite`)** for quick replies and **Deep / Heavy (`gemini-4-hydrogen`)** for complex reasoning and detailed document analysis.
* **Multimodal Input Support:** Interact using text, recorded voice commands (`st.audio_input`), images (`.png`, `.jpg`, `.jpeg`, `.webp`), or **PDF documents**—with smart `last_file_id` caching so uploaded files aren't re-encoded on follow-up turns.
* **Voice + Text Replies (gTTS):** Instant text display with optional **`gTTS`** MP3 audio generation saved per message in chat history so past replies can be played, paused, or seeked anytime.
* **Live Tool Calling:** Built-in **IST clock** (`get_current_time`) and safe math evaluator (`calculate`) powered by Gemini function calling.
* **Conversation Memory & Performance Monitoring:** Multi-turn context via Gemini Interactions API (`previous_interaction_id`), cached API client, and real-time latency tracking (`API` & `Audio` generation time).

### Tech Stack:
* **Language:** Python
* **LLM & SDK:** Gemini API (`google-genai>=2.0.0`) — `gemini-3.5-flash-lite` & `gemini-4-hydrogen`
* **Audio / TTS:** `gTTS` (Text-to-Speech) & Streamlit `st.audio_input`
* **Web App & Hosting:** Streamlit, Streamlit Community Cloud, Pillow

### Run Locally:
* Clone: `git clone https://github.com/Puneet-2220/AI-Agent.git`
* Open folder: `cd AI-Agent`
* Install libraries: `pip install -r requirements.txt`
* Run app: `streamlit run app.py`

*(Enter your free Gemini API Key from Google AI Studio in the sidebar to start chatting.)*

### Author:

**Puneet Sharma**  
Final-Year AI & Data Science Student, Rajasthan Technical University

* **GitHub:** [Puneet-2220](https://github.com/Puneet-2220)
* **Linkedin:** [Mr-Puneet](https://www.linkedin.com/in/mr-puneet-51a6bb220/)
* **Hugging Face:** [TechPuneet2220](https://huggingface.co/TechPuneet2220)
* **Live App:** [AI-Agent](https://ai-agent-k4cs5olqpgjh2of8zvqu8w.streamlit.app)

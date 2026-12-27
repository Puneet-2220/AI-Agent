import io
import time
import streamlit as st
from gtts import gTTS
from agent import run_agent

st.set_page_config(page_title="AI-Agent", page_icon="🤖", layout="centered")
st.title("AI-Agent")
st.caption("Multitasking Personal Assistant — Voice • Media • Text • Live Tools")

MODELS = {
    "⚡ Fast / Lite (gemini-3.5-flash-lite)": "gemini-3.5-flash-lite",
    "🧠 Deep / Heavy (gemini-4-hydrogen)": "gemini-4-hydrogen",
}

# Sidebar settings
with st.sidebar:
    st.header("Settings")
    api_key = st.secrets.get("GEMINI_API_KEY", "")
    if not api_key:
        api_key = st.text_input("Gemini API Key", type="password", placeholder="AIza...")
        st.caption("Get a free key from Google AI Studio.")

    selected_label = st.selectbox(
        "Select Mode / Model",
        options=list(MODELS.keys()),
        index=0,
        help="Quick replies ke liye Fast / Lite aur detailed analysis ke liye Deep / Heavy use karein.",
    )
    selected_model = MODELS[selected_label]

    enable_tts = st.toggle("Generate Voice Reply (Audio + Text)", value=False)
    st.caption("OFF rakhne par jawab turant aata hai.")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.session_state.interaction_id = None
        st.session_state.last_audio_bytes = None
        st.session_state.last_file_id = None
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []
if "interaction_id" not in st.session_state:
    st.session_state.interaction_id = None
if "last_audio_bytes" not in st.session_state:
    st.session_state.last_audio_bytes = None
if "last_file_id" not in st.session_state:
    st.session_state.last_file_id = None

# Display chat history (text + saved audio player + timing)
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("audio"):
            st.audio(msg["audio"], format="audio/mp3")
        if msg.get("timing"):
            st.caption(msg["timing"])

# Multimodal inputs
with st.expander("Add Voice or Media (Image / PDF)", expanded=True):
    col1, col2 = st.columns(2)
    with col1:
        audio_input = st.audio_input("Record voice command")
    with col2:
        uploaded_file = st.file_uploader(
            "Upload Image or PDF",
            type=["png", "jpg", "jpeg", "webp", "pdf"],
        )

user_prompt = st.chat_input("Type your message or command...")

# Only treat audio as new if it hasn't been processed yet
new_audio = False
if audio_input is not None:
    audio_bytes = audio_input.getvalue()
    if audio_bytes != st.session_state.last_audio_bytes:
        new_audio = True
        st.session_state.last_audio_bytes = audio_bytes

if user_prompt or new_audio:
    if not api_key:
        st.error("Please enter your Gemini API Key in the sidebar first.")
        st.stop()

    media_bytes = None
    media_mime = None
    display_text = user_prompt or ""

    if new_audio and audio_input is not None:
        media_bytes = audio_input.getvalue()
        media_mime = "audio/wav"
        if not display_text:
            display_text = "🎤 [Voice Command]"
    elif uploaded_file is not None:
        file_id = f"{uploaded_file.name}_{uploaded_file.size}"
        if file_id != st.session_state.last_file_id:
            media_bytes = uploaded_file.getvalue()
            media_mime = uploaded_file.type
            st.session_state.last_file_id = file_id
            if not display_text:
                display_text = f"📎 [Uploaded: {uploaded_file.name}]"

    st.session_state.messages.append({"role": "user", "content": display_text})
    with st.chat_message("user"):
        st.markdown(display_text)

    with st.chat_message("assistant"):
        reply = None
        api_time = 0.0
        with st.spinner(f"Thinking with {selected_model}..."):
            try:
                t0 = time.perf_counter()
                reply, new_id = run_agent(
                    api_key=api_key,
                    model=selected_model,
                    user_text=user_prompt or "Listen to the user's voice command and respond helpfully.",
                    media_bytes=media_bytes,
                    media_mime=media_mime,
                    previous_interaction_id=st.session_state.interaction_id,
                )
                api_time = time.perf_counter() - t0
                st.session_state.interaction_id = new_id
            except Exception as e:
                st.error(f"Error: {e}")

        if reply:
            st.markdown(reply)

            audio_data = None
            audio_time = None
            if enable_tts:
                with st.spinner("Generating audio..."):
                    try:
                        t1 = time.perf_counter()
                        clean_text = reply.replace("*", "").replace("#", "").replace("`", "")
                        tts = gTTS(text=clean_text, lang="en")
                        audio_fp = io.BytesIO()
                        tts.write_to_fp(audio_fp)
                        audio_data = audio_fp.getvalue()
                        audio_time = time.perf_counter() - t1
                        st.audio(audio_data, format="audio/mp3")
                    except Exception as e:
                        st.warning(f"Audio generation failed: {e}")

            timing_text = f"⏱ API: {api_time:.2f}s | Model: {selected_model}"
            if audio_time is not None:
                timing_text += f" | Audio: {audio_time:.2f}s"
            st.caption(timing_text)

            st.session_state.messages.append({
                "role": "assistant",
                "content": reply,
                "audio": audio_data,
                "timing": timing_text,
            })

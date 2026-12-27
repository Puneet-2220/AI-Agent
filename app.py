import json
import streamlit as st
import streamlit.components.v1 as components
from agent import run_agent

st.set_page_config(page_title="AI-Agent", page_icon="🤖", layout="centered")
st.title("AI-Agent")
st.caption("Multitasking Personal Assistant — Voice • Media • Text • Live Tools")


def render_voice_player(text: str, msg_index: int):
    """Har message ke liye apna independent Play / Pause / Stop browser player."""
    clean = text.replace("*", "").replace("#", "").replace("`", "")
    safe_text = json.dumps(clean)
    components.html(
        f"""
        <div style="display:flex; gap:8px; align-items:center; font-family:sans-serif; margin-top:-4px;">
            <button id="play_{msg_index}" onclick="playMsg_{msg_index}()"
                style="padding:4px 10px; border-radius:6px; border:1px solid #555; background:#262730; color:#fff; cursor:pointer; font-size:12px;">
                ▶ Listen
            </button>
            <button onclick="pauseResume_{msg_index}()"
                style="padding:4px 10px; border-radius:6px; border:1px solid #555; background:#262730; color:#fff; cursor:pointer; font-size:12px;">
                ⏸ / ▶ Pause-Resume
            </button>
            <button onclick="stopMsg()"
                style="padding:4px 10px; border-radius:6px; border:1px solid #555; background:#262730; color:#fff; cursor:pointer; font-size:12px;">
                ⏹ Stop
            </button>
        </div>
        <script>
            function playMsg_{msg_index}() {{
                window.parent.speechSynthesis.cancel();
                const msg = new SpeechSynthesisUtterance({safe_text});
                msg.lang = "en-IN";
                msg.rate = 1.1;
                window.parent.speechSynthesis.speak(msg);
            }}
            function pauseResume_{msg_index}() {{
                const synth = window.parent.speechSynthesis;
                if (synth.speaking && !synth.paused) {{
                    synth.pause();
                }} else if (synth.paused) {{
                    synth.resume();
                }}
            }}
            function stopMsg() {{
                window.parent.speechSynthesis.cancel();
            }}
        </script>
        """,
        height=40,
    )


# Sidebar settings
with st.sidebar:
    st.header("Settings")
    api_key = st.secrets.get("GEMINI_API_KEY", "")
    if not api_key:
        api_key = st.text_input("Gemini API Key", type="password", placeholder="AIza...")
        st.caption("Get a free key from Google AI Studio.")

    auto_speak = st.toggle("Auto-speak new replies", value=False)
    st.caption("OFF rakhne par purana audio bina ruke chalta rahega jab tak naya jawab generate ho.")

    if st.button("⏹ Stop All Voice"):
        components.html("<script>window.parent.speechSynthesis.cancel();</script>", height=0)

    if st.button("Clear Chat"):
        components.html("<script>window.parent.speechSynthesis.cancel();</script>", height=0)
        st.session_state.messages = []
        st.session_state.interaction_id = None
        st.session_state.last_audio_bytes = None
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []
if "interaction_id" not in st.session_state:
    st.session_state.interaction_id = None
if "last_audio_bytes" not in st.session_state:
    st.session_state.last_audio_bytes = None

# Display chat history with independent voice controls
for idx, msg in enumerate(st.session_state.messages):
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant":
            render_voice_player(msg["content"], idx)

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
        media_bytes = uploaded_file.getvalue()
        media_mime = uploaded_file.type
        if not display_text:
            display_text = f"📎 [Uploaded: {uploaded_file.name}]"

    st.session_state.messages.append({"role": "user", "content": display_text})
    with st.chat_message("user"):
        st.markdown(display_text)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                reply, new_id = run_agent(
                    api_key=api_key,
                    user_text=user_prompt or "Listen to the user's voice command and respond helpfully.",
                    media_bytes=media_bytes,
                    media_mime=media_mime,
                    previous_interaction_id=st.session_state.interaction_id,
                )
                st.session_state.interaction_id = new_id
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})

                new_idx = len(st.session_state.messages) - 1
                render_voice_player(reply, new_idx)

                if auto_speak and reply:
                    clean = reply.replace("*", "").replace("#", "").replace("`", "")
                    safe_text = json.dumps(clean)
                    components.html(
                        f"""
                        <script>
                            if (!window.parent.speechSynthesis.speaking) {{
                                const msg = new SpeechSynthesisUtterance({safe_text});
                                msg.lang = "en-IN";
                                msg.rate = 1.1;
                                window.parent.speechSynthesis.speak(msg);
                            }}
                        </script>
                        """,
                        height=0,
                    )
            except Exception as e:
                st.error(f"Error: {e}")

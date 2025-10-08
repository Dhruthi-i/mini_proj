# # app.py
# # -------------------------------
# # 🎙️ AI Bi-Directional Communication Web App
# # Works fully in VS Code / GitHub Codespaces
# # -------------------------------

# import streamlit as st
# import whisper
# from gtts import gTTS
# import tempfile
# import os

# # ---------- PAGE CONFIG ----------
# st.set_page_config(
#     page_title="AI Bi-Directional Communication for Hearing & Speech Impaired",
#     page_icon="🤖",
#     layout="centered"
# )

# st.title("🤖 AI-Powered Bi-Directional Communication")
# st.markdown("""
# This app enables **speech-to-text** (for the hearing impaired)  
# and **text-to-speech** (for the speech impaired), powered by AI.
# """)

# # ---------- SPEECH TO TEXT SECTION ----------
# st.header("🎤 Speech to Text (AI Speech Recognition)")
# st.write("Upload an audio file and the AI will convert it to text.")

# audio_file = st.file_uploader("Upload Audio File (.wav, .mp3, .m4a)", type=["wav", "mp3", "m4a"])

# if audio_file is not None:
#     with st.spinner("Transcribing with Whisper AI..."):
#         # Save uploaded file temporarily
#         with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
#             tmp.write(audio_file.read())
#             tmp_path = tmp.name

#         # Load and transcribe
#         model = whisper.load_model("base")
#         result = model.transcribe(tmp_path)
#         text_output = result["text"]

#         st.success("✅ Transcription Complete!")
#         st.text_area("Recognized Text:", text_output, height=150)

#         os.remove(tmp_path)

# # ---------- TEXT TO SPEECH SECTION ----------
# st.header("🔊 Text to Speech (AI Voice Output)")
# user_text = st.text_area("Enter text to convert into speech:")

# if st.button("Convert to Speech"):
#     if user_text.strip() != "":
#         tts = gTTS(text=user_text, lang="en")
#         with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
#             tts.save(tmp.name)
#             audio_path = tmp.name

#         st.audio(audio_path)
#         st.success("✅ Audio generated successfully!")
#     else:
#         st.warning("Please type some text first!")

# # ---------- FOOTER ----------
# st.markdown("---")
# st.caption("Built with ❤️ using Streamlit + Whisper + gTTS")

# app.py
# Run: streamlit run app.py

# import streamlit as st
# import whisper
# from gtts import gTTS
# import tempfile
# import os
# import numpy as np
# import soundfile as sf

# # ---------- PAGE CONFIG ----------
# st.set_page_config(
#     page_title="AI Bi-Directional Communication",
#     page_icon="🎙️",
#     layout="centered"
# )

# # ---------- THEME TOGGLE ----------
# theme = st.sidebar.selectbox("Choose Theme", ["Light 🌞", "Dark 🌙"])

# if theme == "Light 🌞":
#     body_bg = "#fce4ec"
#     section_bg = "#ffffff"
#     text_color = "#222222"
#     button_bg = "linear-gradient(90deg, #36d1dc, #5b86e5)"
#     button_hover = "linear-gradient(90deg, #5b86e5, #36d1dc)"
#     title_color = "#2c3e50"
# else:
#     body_bg = "#121212"
#     section_bg = "#1e1e1e"
#     text_color = "#ffffff"
#     button_bg = "linear-gradient(90deg, #ff5722, #e64a19)"
#     button_hover = "linear-gradient(90deg, #e64a19, #ff5722)"
#     title_color = "#ffcc00"

# # ---------- CUSTOM CSS ----------
# st.markdown(f"""
#     <style>
#     body {{
#         background-color: {body_bg};
#         color: {text_color};
#         font-family: 'Poppins', sans-serif;
#     }}
#     .main-title {{
#         text-align: center;
#         font-size: 2.5em;
#         color: {title_color};
#         margin-bottom: 20px;
#     }}
#     .section {{
#         background-color: {section_bg};
#         padding: 25px;
#         border-radius: 15px;
#         box-shadow: 0 4px 12px rgba(0,0,0,0.4);
#         margin-bottom: 25px;
#     }}
#     .stButton>button {{
#         background: {button_bg};
#         color: white;
#         border-radius: 25px;
#         padding: 0.7em 1.5em;
#         font-size: 1em;
#         transition: all 0.3s ease;
#     }}
#     .stButton>button:hover {{
#         background: {button_hover};
#         transform: translateY(-2px);
#     }}
#     textarea, input {{
#         background-color: {section_bg} !important;
#         color: {text_color} !important;
#         border-radius: 12px !important;
#     }}
#     footer, header {{visibility: hidden;}}
#     </style>
# """, unsafe_allow_html=True)

# # ---------- PAGE HEADER ----------
# st.markdown("<h1 class='main-title'>🎙️ AI Bi-Directional Communication</h1>", unsafe_allow_html=True)
# st.markdown("### Speak → Get Text | Type → Hear Speech (AI-powered)")

# # ---------- LOAD WHISPER MODEL ----------
# @st.cache_resource
# def load_model():
#     return whisper.load_model("tiny")  # use tiny for fast deployment

# model = load_model()

# # ---------- SPEECH → TEXT ----------
# st.markdown("<div class='section'>", unsafe_allow_html=True)
# st.subheader("🎤 Speech → Text")

# # ---- File Upload ----
# audio_file = st.file_uploader("🎧 Upload your speech (.wav, .mp3, .m4a):", type=["wav", "mp3", "m4a"])
# if audio_file is not None:
#     with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
#         tmp.write(audio_file.read())
#         tmp_path = tmp.name
#     st.info("🧠 Processing uploaded audio with Whisper AI...")
#     result = model.transcribe(tmp_path)
#     st.success("✅ Transcription Complete!")
#     st.text_area("Recognized Text:", result["text"], height=150)

# st.markdown("</div>", unsafe_allow_html=True)

# # ---------- TEXT → SPEECH ----------
# st.markdown("<div class='section'>", unsafe_allow_html=True)
# st.subheader("🔊 Text → Speech")

# text_input = st.text_area("📝 Type something to convert to speech:", height=150)
# if st.button("🎧 Convert & Play"):
#     if text_input.strip() != "":
#         tts = gTTS(text_input)
#         temp_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
#         tts.save(temp_audio.name)
#         st.audio(temp_audio.name, format="audio/mp3")
#         st.success("✅ Voice generated successfully!")
#     else:
#         st.warning("⚠️ Please type some text first!")

# st.markdown("</div>", unsafe_allow_html=True)
# st.caption("✨ Built with Whisper • gTTS • Streamlit • AI Magic ✨")


import streamlit as st
from gtts import gTTS
import numpy as np
import soundfile as sf
import tempfile
import os
import whisper

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="🎙️ AI Bi-Directional Communication",
    layout="centered"
)

# ------------------ STYLES ------------------
st.markdown(
    """
    <style>
    .dark-mode {
        background-color: #121212;
        color: #FFFFFF;
    }
    .light-mode {
        background-color: #FFFFFF;
        color: #000000;
    }
    </style>
    """, unsafe_allow_html=True
)

# ------------------ THEME TOGGLE ------------------
theme = st.radio("Select Theme", ["Light", "Dark"])
container_class = "dark-mode" if theme == "Dark" else "light-mode"

# ------------------ LOAD WHISPER MODEL ------------------
@st.cache_resource
def load_model():
    return whisper.load_model("base")

model = load_model()

st.markdown(f"<div class='{container_class}'>", unsafe_allow_html=True)
st.title("🎙️ AI Bi-Directional Communication")
st.write("Speak → Get Text | Type → Hear Speech (AI-powered)")

# ------------------ SPEECH TO TEXT ------------------
st.header("🎤 Speech to Text")
audio_file = st.file_uploader("Upload your audio", type=["mp3", "wav", "m4a"])
if audio_file:
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(audio_file.read())
        tmp_path = tmp.name

    # Transcribe using Whisper
    result = model.transcribe(tmp_path)
    st.text_area("Transcription", value=result["text"], height=150)

# ------------------ TEXT TO SPEECH ------------------
st.header("📝 Text to Speech")
text_input = st.text_area("Enter text to convert to speech")
if st.button("Convert to Speech"):
    if text_input.strip() != "":
        tts = gTTS(text=text_input, lang='en')
        tmp_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        tts.save(tmp_audio.name)
        st.audio(tmp_audio.name)
    else:
        st.warning("Please enter some text to convert!")

st.markdown("</div>", unsafe_allow_html=True)

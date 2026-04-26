import os
import re
import streamlit as st
from yt_dlp import YoutubeDL
from faster_whisper import WhisperModel
from transformers import pipeline


st.set_page_config(
    page_title="YouTube AI Summarizer",
    page_icon="🎬",
    layout="wide"
)

st.markdown("""
<style>
.main-title {
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 0px;
}
.sub-title {
    font-size: 18px;
    color: #666;
    margin-bottom: 30px;
}
.card {
    padding: 24px;
    border-radius: 16px;
    background-color: #f8f9fa;
    border: 1px solid #e5e7eb;
}
.summary-box {
    padding: 22px;
    border-radius: 14px;
    background-color: #ffffff;
    border: 1px solid #d1d5db;
    line-height: 1.7;
    font-size: 16px;
}
.metric-label {
    font-size: 14px;
    color: #666;
}
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_models():
    whisper_model = WhisperModel("base", device="cpu", compute_type="int8")
    summarizer = pipeline(
        "summarization",
        model="sshleifer/distilbart-cnn-12-6"
    )
    return whisper_model, summarizer


def download_audio(video_url):
    output_name = "youtube_audio"

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_name + ".%(ext)s",
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
        "quiet": True
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([video_url])

    return output_name + ".mp3"


def transcribe_audio(audio_path, whisper_model):
    segments, _ = whisper_model.transcribe(audio_path)
    return " ".join(segment.text for segment in segments).strip()


def clean_text(text):
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def split_text(text, max_chars=3000):
    return [text[i:i + max_chars] for i in range(0, len(text), max_chars)]


def limit_to_100_words(text):
    words = text.split()
    return " ".join(words[:100])


def summarize_text(text, summarizer):
    chunks = split_text(text, 3000)
    partial_summaries = []

    for chunk in chunks:
        result = summarizer(
            chunk,
            max_length=120,
            min_length=50,
            do_sample=False
        )
        partial_summaries.append(result[0]["summary_text"])

    combined_summary = " ".join(partial_summaries)

    final_result = summarizer(
        combined_summary,
        max_length=120,
        min_length=80,
        do_sample=False
    )

    return limit_to_100_words(final_result[0]["summary_text"])


def delete_audio_file(audio_path):
    if os.path.exists(audio_path):
        os.remove(audio_path)


st.markdown('<div class="main-title">🎬 YouTube AI Summarizer</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">Convert any YouTube video into a clean 100-word summary using local AI transcription and summarization.</div>',
    unsafe_allow_html=True
)

left_col, right_col = st.columns([1.2, 1])

with left_col:
    st.markdown("### Enter Video URL")
    url = st.text_input(
        "YouTube URL",
        placeholder="https://www.youtube.com/watch?v=...",
        label_visibility="collapsed"
    )

    summarize_clicked = st.button("Generate Summary", use_container_width=True)

    st.markdown("### How it works")
    st.markdown("""
    1. Downloads audio from the YouTube video  
    2. Transcribes audio locally using Whisper  
    3. Summarizes the transcript using a local Hugging Face model  
    4. Returns a short 100-word summary  
    """)

with right_col:
    st.markdown("### Project Stack")
    st.info("""
    **Frontend:** Streamlit  
    **Audio Extraction:** yt-dlp + FFmpeg  
    **Transcription:** faster-whisper  
    **Summarization:** Hugging Face Transformers  
    **API Usage:** None — runs locally
    """)

    st.markdown("### Best For")
    st.success("""
    - Lecture summaries  
    - Podcast notes  
    - Interview recaps  
    - Quick video understanding
    """)


if summarize_clicked:
    if not url:
        st.warning("Please enter a YouTube URL.")
    else:
        try:
            progress = st.progress(0)
            status = st.empty()

            whisper_model, summarizer = load_models()

            status.write("Downloading audio from YouTube...")
            audio_path = download_audio(url)
            progress.progress(30)

            status.write("Transcribing audio locally with Whisper...")
            transcript = transcribe_audio(audio_path, whisper_model)
            transcript = clean_text(transcript)
            progress.progress(65)

            status.write("Generating 100-word summary...")
            summary = summarize_text(transcript, summarizer)
            progress.progress(100)

            delete_audio_file(audio_path)
            status.empty()

            st.divider()
            st.success("Summary generated successfully!")

            col1, col2, col3 = st.columns(3)
            col1.metric("Summary Length", f"{len(summary.split())} words")
            col2.metric("Transcript Length", f"{len(transcript.split())} words")
            col3.metric("Processing", "Local AI")

            st.markdown("## Summary")
            st.markdown(
                f'<div class="summary-box">{summary}</div>',
                unsafe_allow_html=True
            )

            st.download_button(
                label="Download Summary",
                data=summary,
                file_name="youtube_summary.txt",
                mime="text/plain",
                use_container_width=True
            )

            with st.expander("View Full Transcript"):
                st.write(transcript)

        except Exception as e:
            st.error("Something went wrong.")
            st.exception(e)

# import streamlit as st
# from yt_dlp import YoutubeDL
# from faster_whisper import WhisperModel
# from transformers import pipeline

# st.title("YouTube Video Summarizer")
# st.write("Paste a YouTube URL and get a short summary.")

# url = st.text_input("Enter YouTube URL")

# @st.cache_resource
# def load_models():
#     whisper_model = WhisperModel("base", device="cpu", compute_type="int8")
#     summarizer = pipeline(
#         "summarization",
#         model="sshleifer/distilbart-cnn-12-6"
#     )
#     return whisper_model, summarizer

# def download_audio(video_url):
#     ydl_opts = {
#         "format": "bestaudio/best",
#         "outtmpl": "audio.%(ext)s",
#         "postprocessors": [{
#             "key": "FFmpegExtractAudio",
#             "preferredcodec": "mp3",
#         }],
#     }

#     with YoutubeDL(ydl_opts) as ydl:
#         ydl.download([video_url])

#     return "audio.mp3"

# def transcribe_audio(audio_path, whisper_model):
#     segments, info = whisper_model.transcribe(audio_path)

#     transcript = ""
#     for segment in segments:
#         transcript += segment.text + " "

#     return transcript

# def summarize_text(text, summarizer):
#     chunks = [text[i:i+3000] for i in range(0, len(text), 3000)]
#     summaries = []

#     for chunk in chunks:
#         result = summarizer(
#             chunk,
#             max_length=120,
#             min_length=40,
#             do_sample=False
#         )
#         summaries.append(result[0]["summary_text"])

#     combined = " ".join(summaries)

#     final_result = summarizer(
#         combined,
#         max_length=110,
#         min_length=80,
#         do_sample=False
#     )

#     return final_result[0]["summary_text"]

# if st.button("Summarize Video"):
#     if not url:
#         st.warning("Please enter a YouTube URL.")
#     else:
#         whisper_model, summarizer = load_models()

#         with st.spinner("Downloading audio..."):
#             audio_path = download_audio(url)

#         with st.spinner("Transcribing audio..."):
#             transcript = transcribe_audio(audio_path, whisper_model)

#         with st.spinner("Summarizing transcript..."):
#             summary = summarize_text(transcript, summarizer)

#         st.subheader("Summary")
#         st.write(summary)

#         with st.expander("View Full Transcript"):
#             st.write(transcript)
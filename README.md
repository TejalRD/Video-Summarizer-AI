# 🎬 YTSummarAI – AI-Powered YouTube Video Summarizer

AI-powered tool that converts YouTube videos into concise 100-word summaries using local transcription and transformer models.

---

## Overview

YTSummarAI is a lightweight AI application that takes a YouTube video URL, extracts audio, transcribes it locally using Whisper, and generates a concise summary using a transformer-based NLP model.

The entire pipeline runs locally without external APIs, making it efficient, privacy-friendly, and cost-free.

---

## Features

* YouTube audio extraction (yt-dlp + FFmpeg)
* Local transcription using Whisper (faster-whisper)
* Transformer-based summarization (Hugging Face)
* Clean and interactive Streamlit UI
* Downloadable summaries
* Fully local execution (no API usage)

---

## How it works

```
YouTube URL
   ↓
yt-dlp + FFmpeg → audio extraction
   ↓
Whisper → transcription
   ↓
Transformer model → summarization
   ↓
Streamlit → UI
```

---

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/TejalRD/Video-Summarizer-AI.git
cd Video-Summarizer-AI
```

### 2. Create virtual environment (Python 3.11 recommended)

```bash
py -3.11 -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install FFmpeg

FFmpeg is required for audio processing.

* Download from: https://www.gyan.dev/ffmpeg/builds/
* Extract and add `ffmpeg/bin` to your system PATH

Verify installation:

```bash
ffmpeg -version
```

### 5. (Optional) Install Node.js

Improves YouTube extraction reliability.

* Download from: https://nodejs.org

Verify:

```bash
node -v
```

---

## Run the application

```bash
streamlit run app.py
```

---

## Tech Stack

* Python
* Streamlit
* yt-dlp
* FFmpeg
* faster-whisper
* Hugging Face Transformers
* PyTorch

---

## AI Models Used

* Whisper (faster-whisper) → Speech-to-text transcription
* DistilBART (sshleifer/distilbart-cnn-12-6) → Text summarization

---

## Notes

* First run may take time due to model downloads
* Works best with short-to-medium length videos
* Runs completely locally (no API keys required)

---

## Future Improvements

* Improve summary quality using LLM-based prompting
* Add video preview (YouTube embed)
* Support multiple summary styles (bullets, key insights)
* Optimize performance for long videos
* Deploy as a scalable web app

---

## Author

Tejal Rahul Daga
Software Engineer | AI/Backend Enthusiast

---

## Support

If you like this project, consider giving it a star on GitHub.

# 🎬 AI Video & Meeting Assistant

> **End-to-end AI pipeline** that ingests any YouTube URL or local audio file, transcribes speech (English + Hinglish), summarises content, extracts structured insights, and serves a context-aware RAG chat interface — all through a professional Streamlit UI with live backend state updates.

---

## ✨ Key Features

| Capability | Technology |
|---|---|
| YouTube audio extraction | `yt-dlp` |
| Audio format conversion & chunking | `pydub`, `ffmpeg` |
| English speech-to-text | OpenAI `Whisper` (local inference) |
| Hinglish speech-to-text + translation | `Sarvam AI` — `saaras:v2.5` |
| Map-reduce summarisation | `Mistral AI` via `LangChain LCEL` |
| Action items / decisions / questions extraction | `Mistral AI` structured prompting |
| Semantic vector store | `ChromaDB` + `sentence-transformers` |
| RAG question-answering | `LangChain` retrieval chain |
| Live-updating UI with pipeline tracker | `Streamlit` |

---

## 🏗️ Architecture

```
Input (YouTube URL / Local File)
        │
        ▼
┌─────────────────────────────┐
│   utils/audio_processor.py  │  yt-dlp download → ffmpeg WAV conversion → 10-min chunking
└────────────┬────────────────┘
             │  List[AudioSegment chunks]
             ▼
┌─────────────────────────────┐
│   core/transcriber.py       │  Whisper (English) | Sarvam AI (Hinglish)
└────────────┬────────────────┘
             │  Full transcript string
             ▼
     ┌───────┴────────┐
     │                │
     ▼                ▼
┌──────────┐   ┌────────────────────┐
│summarize │   │   extractor.py     │  Action Items
│ .py      │   │                    │  Key Decisions
│          │   │                    │  Open Questions
└──────────┘   └────────────────────┘
                        │
                        ▼
             ┌──────────────────────┐
             │  core/vector_store   │  RecursiveCharacterTextSplitter
             │  .py                 │  → HuggingFace Embeddings (all-MiniLM-L6-v2)
             │                      │  → ChromaDB persistence
             └──────────┬───────────┘
                        │
                        ▼
             ┌──────────────────────┐
             │  core/rag_engine.py  │  Similarity retrieval (k=6) + Mistral LLM chain
             └──────────────────────┘
                        │
                        ▼
             ┌──────────────────────┐
             │      app.py          │  Streamlit UI — live pipeline tracker
             └──────────────────────┘
```

---

## 🧠 Technical Deep-Dive

### Speech-to-Text Pipeline
- **English**: OpenAI Whisper runs fully **locally** (no API cost). Model size is configurable via `WHISPER_MODEL` env var (`tiny` → `large`).
- **Hinglish**: Audio is sent to **Sarvam AI's** `saaras:v2.5` model which performs speech-to-text **and** real-time translation to English in a single API call, handling code-switching seamlessly.
- Long audio is split into **10-minute chunks** before transcription to stay within API/memory limits.

### Summarisation — Map-Reduce Pattern
LangChain's `MapReduceDocumentsChain` is used:
1. **Map phase** — each transcript chunk is independently summarised by Mistral AI.
2. **Reduce phase** — partial summaries are combined into one final professional bullet-point summary.

This avoids context-window overflow on long videos without losing information.

### RAG (Retrieval-Augmented Generation)
- Transcript is split into overlapping chunks (`chunk_size=1000`, `chunk_overlap=200`) via `RecursiveCharacterTextSplitter`.
- Chunks are embedded using `sentence-transformers/all-MiniLM-L6-v2` (runs locally, no API cost).
- Embeddings are stored in a persistent **ChromaDB** collection (`meetings_transcript`).
- At query time, top-`k=6` semantically similar chunks are retrieved and passed to Mistral AI as grounded context, preventing hallucination.

### Structured Extraction
Three independent LangChain chains extract:
- **Action items** — tasks, owners, deadlines
- **Key decisions** — conclusions reached
- **Open questions** — unresolved topics

Each uses a dedicated system prompt with Mistral AI, returning structured markdown output.

---

## 📁 Project Structure

```
AIVideoAssistant/
├── app.py                  # Streamlit UI — main entry point
├── main.py                 # CLI pipeline orchestrator
├── test.py                 # Development test script
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── .streamlit/
│   └── config.toml         # Streamlit theme configuration
├── core/
│   ├── transcriber.py      # Whisper + Sarvam AI STT
│   ├── summarize.py        # Map-reduce summarisation + title generation
│   ├── extractor.py        # Action items / decisions / questions
│   ├── rag_engine.py       # RAG chain (retrieval + generation)
│   └── vector_store.py     # ChromaDB build / load / retriever
└── utils/
    └── audio_processor.py  # YouTube download, WAV conversion, chunking
```

---

## ⚙️ Setup & Installation

### Prerequisites
- Python **3.10 – 3.13**
- `ffmpeg` installed and available on `$PATH`

```bash
# macOS
brew install ffmpeg

# Ubuntu / Debian
sudo apt install ffmpeg
```

### 1. Clone & create virtual environment

```bash
git clone https://github.com/ARCHITVARMA15/AI_Video-Meeting_Assistant.git
cd AI_Video-Meeting_Assistant
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

```bash
cp .env.example .env
# Edit .env and fill in your API keys
```

| Variable | Description | Where to get |
|---|---|---|
| `MISTRAL_API_KEY` | Mistral AI API key | [console.mistral.ai](https://console.mistral.ai) |
| `WHISPER_MODEL` | Whisper model size (`small` recommended) | — |
| `SARVAM_API_KEY` | Sarvam AI key (Hinglish only) | [dashboard.sarvam.ai](https://dashboard.sarvam.ai) |
| `SARVAM_SST_MODEL` | Sarvam model name | `saaras:v2.5` |

### 4. Run the Streamlit app

```bash
streamlit run app.py
```

Open **http://localhost:8501** in your browser.

---

## 🖥️ Usage

1. **Expand the sidebar** (click `>` top-left)
2. Paste a **YouTube URL** or upload a local audio/video file
3. Select **language** — English (Whisper) or Hinglish (Sarvam AI)
4. Click **🚀 Analyse Video**
5. Watch the **live pipeline tracker** as each backend step completes
6. Browse results across tabs: Summary · Action Items · Key Decisions · Open Questions · Transcript
7. Use the **💬 RAG Chat** to ask any question grounded in the video content

---

## 🔧 CLI Usage (without UI)

```bash
python main.py
```

Prompts for a YouTube URL / file path and language, then prints all results to stdout.

---

## 📦 Dependencies

```
openai-whisper          Local ASR (English)
yt-dlp                  YouTube audio extraction
pydub / ffmpeg-python   Audio processing
langchain / langchain-community / langchain-mistralai
                        LLM orchestration & LCEL chains
mistralai               Mistral AI client
chromadb                Local vector store
langchain-chroma        LangChain ↔ ChromaDB integration
sentence-transformers   Local embedding model
langchain-huggingface   HuggingFace embeddings wrapper
tiktoken                Token counting
streamlit               Web UI
python-dotenv           Environment variable management
audioop-lts             Python 3.13 audioop backport
```

---

## 🗺️ Roadmap

- [ ] Speaker diarisation (multi-speaker identification)
- [ ] Timestamped transcript with chapter markers
- [ ] Export results to PDF / Notion
- [ ] Support for Zoom / Google Meet recordings
- [ ] Batch processing of multiple videos

---

## 📄 License

MIT License — free to use, modify, and distribute.

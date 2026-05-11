import os
import tempfile

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="VideoAI — AI Video Intelligence",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

*, *::before, *::after { font-family: 'Inter', sans-serif; box-sizing: border-box; }
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
.main .block-container { padding-top: 1.8rem; padding-bottom: 2rem; max-width: 1100px; }

/* ── Sidebar ── */
[data-testid="stSidebar"] > div:first-child {
    background: linear-gradient(170deg, #0c0c18 0%, #13132a 100%);
    border-right: 1px solid rgba(255,255,255,0.05);
}
.sidebar-logo {
    font-size: 1.55rem; font-weight: 800; letter-spacing: -0.5px;
    background: linear-gradient(135deg, #7c3aed 0%, #2563eb 60%, #06b6d4 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
}
.sidebar-tagline { font-size: 0.72rem; color: #475569; margin-top: 2px; margin-bottom: 1.4rem; }
.tech-badges { display: flex; flex-wrap: wrap; gap: 5px; margin-top: 0.6rem; }
.tech-badge {
    background: rgba(124,58,237,0.12); border: 1px solid rgba(124,58,237,0.22);
    color: #a78bfa; border-radius: 6px; padding: 2px 8px; font-size: 0.68rem; font-weight: 500;
}

/* ── Hero ── */
.hero-wrap { text-align: center; padding: 3.5rem 1rem 2rem; }
.hero-title {
    font-size: 3.2rem; font-weight: 800; line-height: 1.1; letter-spacing: -1px;
    background: linear-gradient(135deg, #7c3aed 0%, #2563eb 50%, #06b6d4 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
    margin-bottom: 1rem;
}
.hero-sub {
    font-size: 1.1rem; color: #475569; max-width: 580px;
    margin: 0 auto 2rem; line-height: 1.7;
}
.feature-card {
    background: #f8fafc; border: 1px solid #e2e8f0;
    border-radius: 14px; padding: 1.25rem; transition: border-color 0.2s, background 0.2s;
}
.feature-card:hover { border-color: rgba(124,58,237,0.45); background: rgba(124,58,237,0.04); }
.fc-icon { font-size: 1.6rem; margin-bottom: 0.5rem; }
.fc-title { font-size: 0.88rem; font-weight: 600; color: #0f172a; margin-bottom: 0.3rem; }
.fc-desc  { font-size: 0.78rem; color: #64748b; line-height: 1.55; }

/* ── Pipeline tracker ── */
.pipeline-wrap { padding: 0.2rem 0 1rem; }
.pipe-header {
    font-size: 0.7rem; font-weight: 700; letter-spacing: 0.12em;
    text-transform: uppercase; color: #475569; margin-bottom: 0.8rem;
}
.step-row {
    display: flex; align-items: center; gap: 12px;
    padding: 0.7rem 1rem; border-radius: 10px; margin-bottom: 5px;
    transition: all 0.25s ease;
}
.step-row.pending  { background: #f8fafc; border: 1px solid #e2e8f0; opacity: 0.6; }
.step-row.active   { background: rgba(124,58,237,0.13); border: 1px solid rgba(124,58,237,0.38); box-shadow: 0 0 18px rgba(124,58,237,0.14); }
.step-row.done     { background: rgba(16,185,129,0.07);  border: 1px solid rgba(16,185,129,0.24); }
.step-row.error    { background: rgba(239,68,68,0.08);   border: 1px solid rgba(239,68,68,0.28); }
.step-icon  { font-size: 1.15rem; min-width: 26px; text-align: center; }
.step-info  { flex: 1; }
.step-name  { font-size: 0.88rem; font-weight: 500; color: #1e293b; }
.step-det   { font-size: 0.75rem; color: #64748b; margin-top: 1px; }
.step-badge { font-size: 0.78rem; font-weight: 600; min-width: 28px; text-align: right; }
.pulse-dot {
    width: 7px; height: 7px; border-radius: 50%; background: #7c3aed;
    display: inline-block; margin-right: 5px;
    animation: pulse 1.1s ease-in-out infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50%       { opacity: 0.4; transform: scale(0.75); }
}

/* ── Results ── */
.result-card {
    background: #f8fafc; border: 1px solid #e2e8f0;
    border-radius: 16px; padding: 1.5rem; margin-bottom: 1rem;
}
.card-label {
    font-size: 0.68rem; font-weight: 700; letter-spacing: 0.13em;
    text-transform: uppercase; color: #7c3aed; margin-bottom: 0.75rem;
    display: flex; align-items: center; gap: 0.45rem;
}
.video-title { font-size: 1.75rem; font-weight: 700; color: #0f172a; line-height: 1.3; }
.stat-pill {
    display: inline-flex; align-items: center; gap: 5px;
    border-radius: 8px; padding: 4px 12px; font-size: 0.78rem; font-weight: 500;
    margin-right: 8px; margin-top: 10px;
}
.pill-purple { background: rgba(124,58,237,0.13); border: 1px solid rgba(124,58,237,0.28); color: #a78bfa; }
.pill-green  { background: rgba(16,185,129,0.1);  border: 1px solid rgba(16,185,129,0.27); color: #34d399; }
.pill-blue   { background: rgba(59,130,246,0.1);  border: 1px solid rgba(59,130,246,0.27); color: #60a5fa; }
.transcript-box {
    background: #f1f5f9; border: 1px solid #e2e8f0;
    border-radius: 10px; padding: 1rem 1.1rem;
    font-size: 0.82rem; line-height: 1.75; color: #334155;
    font-family: 'JetBrains Mono', 'Courier New', monospace;
    max-height: 320px; overflow-y: auto; white-space: pre-wrap;
}
.g-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(124,58,237,0.35), transparent);
    margin: 1.8rem 0;
}
/* ── Sidebar text visibility (light theme → dark sidebar fix) ── */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] div,
[data-testid="stSidebar"] small,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p,
[data-testid="stSidebar"] .stRadio label { color: #cbd5e1 !important; }
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3, [data-testid="stSidebar"] h4,
[data-testid="stSidebar"] strong { color: #e2e8f0 !important; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(124,58,237,0.28); border-radius: 2px; }
</style>
""", unsafe_allow_html=True)

# ── Session state ──────────────────────────────────────────────────────────────
for key, default in {
    "result": None,
    "transcript": None,
    "chat_history": [],
    "processing": False,
}.items():
    if key not in st.session_state:
        st.session_state[key] = default

# ── Pipeline step definitions ──────────────────────────────────────────────────
PIPELINE_STEPS = [
    ("download",   "📥", "Acquiring Audio",          "Downloading from YouTube / converting file"),
    ("chunk",      "✂️",  "Chunking Audio",            "Splitting into 10-minute segments"),
    ("model",      "🧠",  "Loading AI Engine",         "Initialising Whisper / Sarvam AI"),
    ("transcribe", "🎙️", "Transcribing Speech",       "Converting audio to text"),
    ("title",      "🏷️", "Generating Title",          "Mistral AI — detecting topic"),
    ("summary",    "📋",  "Summarising Content",       "Mistral AI — map-reduce summarisation"),
    ("actions",    "✅",  "Extracting Action Items",   "Mistral AI — tasks & owners"),
    ("decisions",  "🔑",  "Extracting Key Decisions",  "Mistral AI — decisions made"),
    ("questions",  "❓",  "Identifying Open Questions","Mistral AI — unresolved topics"),
    ("rag",        "🔍",  "Building RAG Knowledge Base","Embedding transcript → ChromaDB"),
]


def render_pipeline(placeholder, statuses: dict, live_detail: str = ""):
    rows = ""
    for sid, icon, name, detail in PIPELINE_STEPS:
        s = statuses.get(sid, "pending")
        if s == "active":
            badge = '<span class="pulse-dot"></span>Running'
            det   = live_detail or detail
        elif s == "done":
            badge = "✓"
            det   = detail
        elif s == "error":
            badge = "✗"
            det   = detail
        else:
            badge = "—"
            det   = detail
        rows += f"""
        <div class="step-row {s}">
            <div class="step-icon">{icon}</div>
            <div class="step-info">
                <div class="step-name">{name}</div>
                <div class="step-det">{det}</div>
            </div>
            <div class="step-badge">{badge}</div>
        </div>"""
    placeholder.markdown(
        f'<div class="pipeline-wrap"><div class="pipe-header">⚡ Live Pipeline</div>{rows}</div>',
        unsafe_allow_html=True,
    )


# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sidebar-logo">🎬 VideoAI</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-tagline">AI-Powered Video Intelligence</div>', unsafe_allow_html=True)
    st.divider()

    st.markdown("#### 📌 Input Source")
    input_type = st.radio("src", ["YouTube URL", "Local File"], label_visibility="collapsed")

    source   = None
    tmp_path = None

    if input_type == "YouTube URL":
        source = st.text_input(
            "url", placeholder="https://www.youtube.com/watch?v=...",
            label_visibility="collapsed",
        )
    else:
        uploaded = st.file_uploader(
            "file", type=["mp4", "mp3", "wav", "m4a", "webm"],
            label_visibility="collapsed",
        )
        if uploaded:
            suffix = os.path.splitext(uploaded.name)[1]
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
            tmp.write(uploaded.read())
            tmp.flush()
            source   = tmp.name
            tmp_path = tmp.name
            st.success(f"✓ {uploaded.name}")

    st.markdown("#### 🌐 Language")
    language = st.selectbox(
        "lang",
        ["english", "hinglish"],
        format_func=lambda x: "🇬🇧 English — Whisper (local)" if x == "english"
                              else "🇮🇳 Hinglish — Sarvam AI (cloud)",
        label_visibility="collapsed",
    )

    st.markdown("")
    process_btn = st.button(
        "🚀  Analyse Video",
        use_container_width=True,
        type="primary",
        disabled=(not source) or st.session_state.processing,
    )

    if st.session_state.result:
        st.markdown("")
        if st.button("🔄  New Analysis", use_container_width=True):
            st.session_state.result       = None
            st.session_state.transcript   = None
            st.session_state.chat_history = []
            st.session_state.processing   = False
            st.rerun()

    st.divider()
    st.markdown("**Built With**")
    st.markdown("""
    <div class="tech-badges">
        <span class="tech-badge">Whisper</span><span class="tech-badge">Sarvam AI</span>
        <span class="tech-badge">LangChain</span><span class="tech-badge">Mistral AI</span>
        <span class="tech-badge">ChromaDB</span><span class="tech-badge">yt-dlp</span>
        <span class="tech-badge">pydub</span><span class="tech-badge">HuggingFace</span>
    </div>""", unsafe_allow_html=True)


# ── Hero (idle state) ──────────────────────────────────────────────────────────
if not st.session_state.result and not process_btn:
    st.markdown("""
    <div class="hero-wrap">
        <div class="hero-title">AI Video Intelligence</div>
        <div class="hero-sub">
            Drop any YouTube link or audio file and get a full AI-powered breakdown —
            transcription, smart summary, action items, key decisions, and a RAG chat assistant.
        </div>
    </div>""", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    cards = [
        ("🎙️", "Speech-to-Text",    "OpenAI Whisper for English. Sarvam AI for Hinglish with real-time translation to English."),
        ("📋", "Smart Summary",     "Map-reduce summarisation pipeline via Mistral AI. Handles long videos with auto-chunking."),
        ("🔍", "RAG Chat Assistant","Ask anything. Answers are retrieved from the transcript via ChromaDB semantic search."),
    ]
    for col, (icon, title, desc) in zip([c1, c2, c3], cards):
        col.markdown(f"""
        <div class="feature-card">
            <div class="fc-icon">{icon}</div>
            <div class="fc-title">{title}</div>
            <div class="fc-desc">{desc}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align:center; margin-top:2.5rem; color:#475569; font-size:0.85rem;">
        ← Paste a YouTube URL or upload a file in the sidebar to get started
    </div>""", unsafe_allow_html=True)


# ── Processing ─────────────────────────────────────────────────────────────────
if process_btn and source:
    from utils.audio_processor import download_youtube_audio, convert_to_wav, chunk_audio
    from core.transcriber import transcribe_all, load_model
    from core.summarize import summarize, generate_title
    from core.extractor import extract_action_items, extract_key_decisions, extract_questions
    from core.rag_engine import build_rag_chain

    st.session_state.processing   = True
    st.session_state.result       = None
    st.session_state.chat_history = []

    statuses = {sid: "pending" for sid, *_ in PIPELINE_STEPS}

    st.markdown("### ⚡ Processing Pipeline")
    st.caption("Each step updates live as the backend completes it.")
    pipe_ph = st.empty()
    info_ph = st.empty()
    render_pipeline(pipe_ph, statuses)

    try:
        # 1 — Download / Convert
        statuses["download"] = "active"
        render_pipeline(pipe_ph, statuses,
                        "Downloading audio from YouTube..." if source.startswith("http") else "Converting to WAV...")
        is_url = source.startswith("http://") or source.startswith("https://")
        wav_path = download_youtube_audio(source) if is_url else convert_to_wav(source)
        statuses["download"] = "done"

        # 2 — Chunk
        statuses["chunk"] = "active"
        render_pipeline(pipe_ph, statuses, "Splitting audio into segments...")
        chunks = chunk_audio(wav_path)
        statuses["chunk"] = "done"
        info_ph.info(f"✂️ Created **{len(chunks)}** audio chunk(s) — each up to 10 minutes")

        # 3 — Load AI model
        statuses["model"] = "active"
        engine_name = "Sarvam AI (cloud)" if language == "hinglish" else "Whisper (loading weights...)"
        render_pipeline(pipe_ph, statuses, f"Initialising {engine_name}")
        if language == "english":
            load_model()
        statuses["model"] = "done"

        # 4 — Transcribe
        statuses["transcribe"] = "active"
        render_pipeline(pipe_ph, statuses,
                        f"Transcribing {len(chunks)} chunk(s) via {'Sarvam AI' if language == 'hinglish' else 'Whisper'}...")
        transcript = transcribe_all(chunks, language=language)
        st.session_state.transcript = transcript
        word_count = len(transcript.split())
        statuses["transcribe"] = "done"
        info_ph.info(f"🎙️ Transcribed **{word_count:,}** words across **{len(chunks)}** chunk(s)")

        # 5 — Title
        statuses["title"] = "active"
        render_pipeline(pipe_ph, statuses, "Asking Mistral AI to extract the video topic...")
        title = generate_title(transcript)
        statuses["title"] = "done"

        # 6 — Summary
        statuses["summary"] = "active"
        render_pipeline(pipe_ph, statuses, "Running map-reduce summarisation...")
        summary = summarize(transcript)
        statuses["summary"] = "done"

        # 7 — Action items
        statuses["actions"] = "active"
        render_pipeline(pipe_ph, statuses, "Identifying tasks, owners, and deadlines...")
        action_items = extract_action_items(transcript)
        statuses["actions"] = "done"

        # 8 — Key decisions
        statuses["decisions"] = "active"
        render_pipeline(pipe_ph, statuses, "Extracting decisions made in this video...")
        decisions = extract_key_decisions(transcript)
        statuses["decisions"] = "done"

        # 9 — Open questions
        statuses["questions"] = "active"
        render_pipeline(pipe_ph, statuses, "Finding unresolved topics and open questions...")
        questions = extract_questions(transcript)
        statuses["questions"] = "done"

        # 10 — RAG index
        statuses["rag"] = "active"
        render_pipeline(pipe_ph, statuses, "Embedding transcript chunks into ChromaDB...")
        rag_chain = build_rag_chain(transcript)
        statuses["rag"] = "done"
        render_pipeline(pipe_ph, statuses)

        info_ph.success("🎉 All steps complete! Your results are ready below.")

        st.session_state.result = {
            "title":       title,
            "summary":     summary,
            "action_items": action_items,
            "decisions":   decisions,
            "questions":   questions,
            "rag_chain":   rag_chain,
            "word_count":  word_count,
            "chunk_count": len(chunks),
        }

    except Exception as exc:
        for sid, *_ in PIPELINE_STEPS:
            if statuses[sid] == "active":
                statuses[sid] = "error"
        render_pipeline(pipe_ph, statuses)
        st.error(f"❌ Pipeline error: {exc}")

    finally:
        st.session_state.processing = False
        if tmp_path and os.path.exists(tmp_path):
            os.remove(tmp_path)

    st.rerun()


# ── Results ────────────────────────────────────────────────────────────────────
if st.session_state.result:
    r = st.session_state.result

    # Header card
    st.markdown(f"""
    <div class="result-card">
        <div class="card-label">📌 Video Title</div>
        <div class="video-title">{r["title"]}</div>
        <div style="margin-top:0.4rem;">
            <span class="stat-pill pill-purple">🎙️ {r["word_count"]:,} words transcribed</span>
            <span class="stat-pill pill-green">✂️ {r["chunk_count"]} audio chunk(s)</span>
            <span class="stat-pill pill-blue">🔍 RAG index ready</span>
        </div>
    </div>""", unsafe_allow_html=True)

    # Results tabs
    t1, t2, t3, t4, t5 = st.tabs([
        "📋 Summary", "✅ Action Items", "🔑 Key Decisions", "❓ Open Questions", "📝 Transcript"
    ])
    with t1:
        st.markdown(r["summary"])
    with t2:
        st.markdown(r["action_items"])
    with t3:
        st.markdown(r["decisions"])
    with t4:
        st.markdown(r["questions"])
    with t5:
        st.markdown(
            f'<div class="transcript-box">{st.session_state.transcript or ""}</div>',
            unsafe_allow_html=True,
        )

    st.markdown('<div class="g-divider"></div>', unsafe_allow_html=True)

    # ── RAG Chat ──────────────────────────────────────────────────────────────
    st.markdown("### 💬 Chat with Your Video")
    st.caption("Answers are grounded in the transcript via semantic retrieval — not hallucinated.")

    for msg in st.session_state.chat_history:
        avatar = "🧑" if msg["role"] == "user" else "🤖"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])

    if prompt := st.chat_input("Ask anything about the video..."):
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user", avatar="🧑"):
            st.markdown(prompt)
        with st.chat_message("assistant", avatar="🤖"):
            with st.spinner("Searching transcript..."):
                answer = r["rag_chain"].invoke(prompt)
            st.markdown(answer)
        st.session_state.chat_history.append({"role": "assistant", "content": answer})
        st.rerun()

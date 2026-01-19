# 🎙️ Meeting AI Processor  
**Automatic Meeting Processing with AI & LangGraph**

Transform meeting recordings or messy notes into **clean, structured business documentation** using AI workflows.

---

## ✨ What does this project do?

This tool takes **meeting inputs** (video, audio, or text) and automatically generates:

- 👥 **Participants list**
- 🧠 **Main discussion topics (3–5)**
- ✅ **Action items with owners**
- 📝 **Formal meeting minutes**
- 📌 **Executive summary**
- 📊 **Confidence scores & warnings**

All powered by **LangGraph**, **LLMs**, and **Whisper**.

---

## 📂 Supported Inputs

| Type | Formats |
|----|----|
| 🎥 Video | mp4, mov, webm, mkv |
| 🎧 Audio | mp3, wav, m4a |
| 📄 Text | txt, md |

---

## 📤 Outputs

For every input file, the system generates:

out/
├── meeting_name.md ← Human-readable (English)
└── meeting_name.json ← Structured data


---

## 🧠 High-Level Architecture

```text
┌─────────────┐
│ Input File  │
│ (media/text)│
└──────┬──────┘
       │
       ▼
┌──────────────────┐
│ Transcription    │  (Whisper, if media)
└──────┬───────────┘
       │
       ▼
┌──────────────────────────────┐
│ LangGraph AI Workflow        │
│                              │
│ 1️⃣ Participants Extraction  │
│ 2️⃣ Topics Detection         │
│ 3️⃣ Action Items Extraction  │
│ 4️⃣ Minutes Generation       │
│ 5️⃣ Executive Summary        │
└──────┬──────────────────────┘
       │
       ▼
┌──────────────────┐
│ Export Outputs   │
│ (MD + JSON)      │
└──────────────────┘

---------------------------------------------------------------------------------------------
*********************************************************************************************
---------------------------------------------------------------------------------------------

⏳ IMPORTANT — Execution Time Warning ⚠️

This tool MAY TAKE SEVERAL MINUTES to complete.

When processing audio or video, the pipeline includes transcription and multiple AI steps.

You will see a progress indicator like:

Processing:  25% |███▎        | 1/4 | Transcribing media
🚨 DO NOT STOP THE PROCESS

Even if it looks “stuck”

Even if it stays on 1/4 for a while

Even if your CPU fan turns on

⏱️ Execution time depends on video length:

Short audio → ~30–60 seconds

Long meetings → several minutes

👉 Let it finish. Interrupting will lose all progress.


---------------------------------------------------------------------------------------------
*********************************************************************************************
---------------------------------------------------------------------------------------------

▶️ How to Run
1️⃣ Setup environment
python -m venv venv
source venv/bin/activate
pip install -e .

2️⃣ Configure environment variables
cp .env.example .env
# edit .env and add your OPENAI_API_KEY

3️⃣ Run the processor
python -m meeting_ai.main <input_file> <output_dir>

Examples
python -m meeting_ai.main samples/meeting.mp4 out
python -m meeting_ai.main samples/notes.md out/results

🧪 Progress Feedback (CLI)

The system shows step-based progress:

Detecting input type

Transcribing media

Running AI pipeline

Writing outputs

This prevents guessing whether the process is running.

⚙️ Tech Stack

🧠 LangGraph – workflow orchestration

🤖 OpenAI GPT models – information extraction & summarization

🎧 Whisper API – audio/video transcription

🐍 Python 3.9+

📦 Editable package (pip install -e .)

📊 tqdm – progress bar

🛑 Known Constraints

No GUI (CLI-first by design)

Requires internet access (LLM + Whisper APIs)

Large videos take time (expected behavior)

🚀 Why this design?

✅ Production-style architecture
✅ Modular, testable workflow
✅ Portable across systems
✅ Docker-ready
✅ Portfolio-grade project
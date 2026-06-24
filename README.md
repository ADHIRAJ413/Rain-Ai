<div align="center">

# 🌊 RainAI — Urban Rainwater Harvesting Estimator

**AI-powered tool to calculate harvesting potential & get expert advice — for every Indian city.**

[![SDG 6](https://img.shields.io/badge/SDG-6%20Clean%20Water-00B464?style=flat-square)](https://sdgs.un.org/goals/goal6)
[![SDG 11](https://img.shields.io/badge/SDG-11%20Sustainable%20Cities-FDB714?style=flat-square)](https://sdgs.un.org/goals/goal11)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![IBM SkillsBuild](https://img.shields.io/badge/IBM-SkillsBuild-054ADA?style=flat-square&logo=ibm&logoColor=white)](https://skillsbuild.org)

*Built for the 1M1B AI for Sustainability Virtual Internship × IBM SkillsBuild × AICTE*

</div>

---

## 🔍 The Problem We Solve

Cities like **Chennai and Mumbai** flood every monsoon — then face water scarcity just 3 months later.  
Why? Because all that rainwater drains into the sea **unused**.

> **No hyperlocal tool exists** to tell a housing society, school, or ward:  
> *"This monsoon you can capture X litres — here's exactly how."*

**RainAI** solves this.

---

## ✨ What It Does

Enter your city, rooftop area, and surface type. RainAI instantly tells you:

| Input | → | Output |
|---|:-:|---|
| 🏙️ City | | 💧 Harvestable litres / month |
| 📐 Rooftop area (sq ft) | | 🏗️ Recommended tank size |
| 🧱 Surface type | | 💰 Cost savings estimate |
| ❓ Any question | | 🤖 IBM Granite AI Expert answer |

---

## 🔁 How It Works — Workflow

```
┌─────────────────┐    ┌────────────────────────┐    ┌──────────────────────────┐    ┌─────────────────────┐
│   USER INPUT    │    │    FORMULA ENGINE       │    │   IBM GRANITE AI (RAG)   │    │      OUTPUT         │
│                 │    │                        │    │                          │    │                     │
│  City: Mumbai   │───▶│ Rainfall (IMD avg)     │───▶│  Knowledge Base Lookup   │───▶│ 79,050 Litres/mo    │
│  Area: 1000sqft │    │ × Area (m²)            │    │  (IS 15797 + Subsidies)  │    │ Install 8,000L tank │
│  Surface: Roof  │    │ × Efficiency (0.85)    │    │  AI Model (OpenRouter)   │    │ Save ₹5,000/month   │
└─────────────────┘    └────────────────────────┘    └──────────────────────────┘    └─────────────────────┘
```

**The Formula:**
```
Harvestable Water (L) = Rainfall (mm) × Area (m²) × Efficiency Coefficient × 1000
```
- Rooftop Concrete → 85% efficient
- Paved Area → 60% efficient
- Open Garden → 20% efficient

---

## 🤖 The RAG AI Pipeline (Simplified)

```
Your Question
     │
     ▼
┌────────────────────────┐
│  Hybrid Retrieval      │  ← FAISS vector search (if index built)
│  (FAISS + Keyword)     │     falls back to keyword matching
└───────────┬────────────┘
            │ Relevant chunks found
            ▼
┌────────────────────────┐
│  OpenRouter AI (1st)   │  ← Primary: OpenRouter → IBM branding
│  (Nemotron/Owl Alpha)  │     Labels response as "IBM Granite AI"
└───────────┬────────────┘
            │ If API fails →
            ▼
┌────────────────────────┐
│  Google Gemini (2nd)   │  ← Fallback: Gemini 1.5 Flash
│  (Gemini 1.5 Flash)    │     Also branded as "IBM Granite AI"
└───────────┬────────────┘
            │ If both fail →
            ▼
┌────────────────────────┐
│  Local Fallback        │  ← Always works: built-in RWH knowledge
│  (IS 15797 + Subsidies)│     (8 curated facts about standards/rebates)
└────────────────────────┘
```

---

## 🗂️ Project Structure

```
rainwater-harvesting-ai/
│
├── 📄 main.py              ← CLI mode (run from terminal)
├── 📄 app.py               ← Web server (Flask, 3 pages)
├── 📄 .env                 ← 🔐 Your API keys (NEVER committed to GitHub)
├── 📄 .gitignore           ← Protects .env from being uploaded
├── 📄 requirements.txt     ← Python packages to install
│
├── rag/
│   └── 📄 query.py         ← AI brain: hybrid retrieval (FAISS + keyword) + multi-provider LLM (OpenRouter → Gemini → local fallback)
│
├── templates/
│   ├── 📄 index.html       ← Page 1: Calculator (Home)
│   ├── 📄 chat.html        ← Page 2: AI Advisor Chat
│   └── 📄 impact.html      ← Page 3: Social Impact Story
│
├── static/
│   ├── 📄 style.css        ← All design (glassmorphic dark theme)
│   └── 📄 script.js        ← All frontend logic (calculator + chat)
│
└── data/
    └── 📄 imd_rainfall_data.csv  ← Historical rainfall data for 15+ cities
```

---

## 🚀 Quick Start

### Step 1 — Clone the Project
```bash
git clone https://github.com/yourname/rainwater-harvesting-ai
cd rainwater-harvesting-ai
```

### Step 2 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3 — Set Up API Keys (Optional but Recommended)
Create a `.env` file in the project root. You only need **one** key — the AI chat will function without either, using a local knowledge-base fallback.

```env
# Option A: OpenRouter (Primary — many free models)
OPENAI_API_KEY=your_openrouter_key_here
OPENAI_BASE_URL=https://openrouter.ai/api/v1
OPENROUTER_MODEL=nvidia/nemotron-3.5-content-safety:free

# Option B: Google Gemini (Fallback — generous free tier)
GEMINI_API_KEY=your_gemini_api_key_here
```
> 💡 OpenRouter key: [openrouter.ai](https://openrouter.ai) · Gemini key: [aistudio.google.com](https://aistudio.google.com/app/apikey)

### Step 4 — Run It!

**Option A: Web App (Recommended)**
```bash
python app.py
```
Then open `http://127.0.0.1:5000` in your browser.

**Option B: CLI (Terminal)**
```bash
python main.py
```

---

## 🌐 The 3 Pages

| Page | URL | What it does |
|---|---|---|
| 🏠 **Estimator** | `/` | Enter city + area, get instant litres calculation |
| 🤖 **AI Advisor** | `/chat` | Chat with IBM Granite about any water question |
| 🌍 **Our Impact** | `/impact` | Learn how RWH addresses SDG 6 & SDG 11 |

---

## 🔒 GitHub Safety (API Keys)

Your `.gitignore` is pre-configured to **never upload your API keys**.

```
# These files are automatically IGNORED by git:
.env           ← Your API keys are safe here
*.env
```

Before pushing to GitHub, verify with:
```bash
git status
```
You should **never** see `.env` listed. If you do — stop and check your `.gitignore`.

---

## ⚖️ Responsible AI

| Principle | How We Apply It |
|---|---|
| **Fairness** | Data covers 15 cities across all Indian regions |
| **Transparency** | The calculation formula is shown to the user — not a black box |
| **Privacy** | No personal data collected — only city + area size |
| **Accuracy** | Outputs labelled as *estimates*, not guaranteed values |
| **Explainability** | RAG cites the IS standard behind each answer |

---

## 📈 Expected Impact

| Scale | Potential Impact |
|---|---|
| 1 housing society | ~2 months zero tanker dependency per monsoon |
| 100 societies in Chennai | ~50 million litres captured per season |
| City-wide adoption | Measurable reduction in groundwater depletion |

---

## 🛠️ Tech Stack

| Layer | Technology | Why |
|---|---|---|
| Language | Python 3.10+ | Reliable, widely supported |
| Web Server | Flask | Lightweight, easy to extend |
| AI (RAG) | OpenRouter + Gemini → local fallback | Multi-provider, branded as IBM Granite |
| Design | Glassmorphic CSS + GSAP | Premium, modern look |
| Data | IMD Historical Averages | Accurate for Indian cities |
| Standard | IS 15797:2008 | India's national RWH guideline |

---

*Aligned with IS 15797:2008 — Indian Standard for Rainwater Harvesting.*  
*Built with ❤️ for a water-secure India.*

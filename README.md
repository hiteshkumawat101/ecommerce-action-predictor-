# 🧠 Next-Action Prediction Engine

An AI-powered system that predicts the next user action in an e-commerce journey using a **Hybrid Markov Chain + Deep Learning (LSTM)** model. Features a React interactive frontend, FastAPI backend, Streamlit dashboard, RAG-based retrieval, and LLM-powered explanations.

---

## 📌 Features

- **Markov Chain Model** — Predicts next action based on transition probabilities
- **Deep Learning (LSTM) Model** — Uses sequence context (last 3 actions) for prediction
- **Hybrid Model** — Combines Markov + LSTM with configurable alpha weighting
- **React Frontend** — Interactive e-commerce simulation with real-time predictions, glowing action cards, transition graph, and prediction sidebar
- **Streamlit Dashboard** — Transition graph visualization, predictions, sandbox mode, and LLM explanations
- **FastAPI Backend** — REST API serving predictions (`/predict`, `/actions`)
- **RAG Retrieval** — TF-IDF based sequence retriever for context-aware explanations
- **LLM Explainer** — Groq-powered natural language explanations of predictions

---

## 🏗️ Project Structure

```
project/
├── api/
│   └── main.py                # FastAPI prediction API
├── data/
│   ├── generate_sequences.py  # Synthetic sequence generator
│   └── sequences.json         # Training data (e-commerce action sequences)
├── frontend/
│   └── streamlit_app.py       # Streamlit dashboard
├── llm/
│   ├── explainer.py           # LLM-powered prediction explainer (Groq API)
│   └── schema.py              # Pydantic schema for LLM output
├── models/
│   ├── markov_model.py        # Markov Chain model
│   ├── deep_model.py          # LSTM model (training + architecture)
│   ├── hybrid_model.py        # Hybrid Markov + Deep model
│   ├── markov_model.pkl       # Trained Markov model
│   ├── deep_model.pt          # Trained LSTM weights
│   └── vocab.json             # Action vocabulary
├── rag/
│   └── retrieval.py           # TF-IDF sequence retriever
├── react-frontend/            # React + Vite interactive UI
│   └── src/
│       ├── App.jsx
│       └── components/
│           ├── ActionGrid.jsx
│           ├── PredictionSidebar.jsx
│           ├── SequenceTimeline.jsx
│           └── TransitionGraph.jsx
└── utils/
    ├── deep_predict.py        # LSTM inference helper
    ├── graph_builder.py       # PyVis graph generator
    └── vocab.py               # Vocabulary utilities
```

---

## 🔧 Setup

### Prerequisites

- Python 3.11+
- Node.js 18+ (for React frontend)

### 1. Clone & Install Python Dependencies

```bash
git clone https://github.com/hitsehkumawat101/next-action-prediction-engine.git
cd next-action-prediction-engine
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS/Linux

pip install torch streamlit fastapi uvicorn pydantic scikit-learn openai
```

### 2. Install React Dependencies

```bash
cd project/react-frontend
npm install
```

---

## 🚀 Running the Application

### Start FastAPI Backend (port 8000)

```bash
cd project
uvicorn api.main:app --host 127.0.0.1 --port 8000
```

### Start React Frontend (port 5173)

```bash
cd project/react-frontend
npm run dev
```

Open **http://localhost:5173** in your browser.

### Start Streamlit Dashboard (port 8501)

```bash
cd project/frontend
set GROQ_API_KEY=your_groq_api_key_here
streamlit run streamlit_app.py
```

---

## 🎮 How It Works

### User Actions (Vocabulary)

| Action | Description |
|--------|-------------|
| `login` | User logs in |
| `logout` | User logs out |
| `search` | Search for products |
| `browse_home` | Browse homepage |
| `view_product` | View a product page |
| `add_to_cart` | Add item to cart |
| `remove_from_cart` | Remove item from cart |
| `checkout` | Proceed to checkout |
| `payment` | Complete payment |

### Prediction Modes

| Mode | Description |
|------|-------------|
| **Markov** | Uses only the last action to predict next (transition matrix) |
| **Deep** | LSTM model considers last 3 actions for context |
| **Hybrid** | Weighted combination: `α × Markov + (1-α) × Deep` (default α=0.5) |

### React UI Features

- **Action Cards** — Click to simulate user actions; cards glow based on prediction probability
- **Transition Graph** — SVG graph shows weighted edges from current action to predicted next actions
- **Prediction Sidebar** — Ranked probability bars for all possible next actions
- **Sequence Timeline** — Visual history of your click journey
- **Mode Selector** — Switch between Markov, Deep Learning, and Hybrid modes

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/actions` | Returns list of all 9 actions |
| `POST` | `/predict` | Returns predictions for a given sequence |

### Example Request

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"sequence": ["login", "search", "view_product"], "mode": "hybrid"}'
```

### Example Response

```json
{
  "predictions": {
    "add_to_cart": 0.33,
    "search": 0.21,
    "browse_home": 0.16,
    "view_product": 0.06,
    "logout": 0.06,
    "checkout": 0.05,
    "login": 0.05,
    "remove_from_cart": 0.04,
    "payment": 0.04
  },
  "top_action": "add_to_cart"
}
```

---

## 🧪 Testing

```bash
cd project
python utils/test_markov.py
python utils/test_deep.py
python utils/test_hybrid.py
python utils/test_rag.py
python utils/test_llm.py
```

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Markov Model | Python (collections, pickle) |
| Deep Model | PyTorch (LSTM) |
| Backend API | FastAPI + Uvicorn |
| React Frontend | React 19 + Vite + Framer Motion + Axios |
| Streamlit Dashboard | Streamlit + PyVis |
| RAG Retrieval | scikit-learn (TF-IDF) |
| LLM Explainer | Groq API (Llama 3.3 70B) |

---
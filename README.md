# Workflow-Bot-for-Collecting-Personal-Details

A Streamlit-based chatbot that collects personal details step by step and supports **Gemini** is used.

---

## 📦 Setup Instructions

### 1. Create and activate a virtual environment

```bash
# Create virtual environment
python3 -m venv .venv

# Activate virtual environment (Linux/macOS)
source .venv/bin/activate

# Activate virtual environment (Windows PowerShell)
.venv\Scripts\activate
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

> Make sure you have **Python 3.10+** installed.

---

### 3. Configure environment variables

Create a `.env` file in the project root:

```ini
# Gemini API key
GEMINI_API_KEY=your_gemini_api_key_here

```

---

## 📂 Project Structure

```
ai-agent-connector/
│── .venv/                  # Virtual environment
│── .env                    # Environment variables
│── requirements.txt        # Python dependencies
│── README.md               # Project documentation
│── app.py                  # Main Streamlit chatbot app
│
├── workflow/               # Workflow logic
│   ├── __init__.py
│   ├── nodes.py            # Question/processing nodes
│   ├── state.py            # State management
│
├── utils/                  # Utility functions
│   ├── __init__.py
│   ├── validation.py       # Input validation functions
│   ├── llm_client.py       # LLM provider setup (Gemini/Anthropic/OpenAI)
```

---

## ▶️ Run the Streamlit App

Once your environment is ready, start the bot with:

```bash
streamlit run app.py
```

Then open your browser at:
👉 [http://localhost:8501](http://localhost:8501)

---

## ✅ Features

* Step-by-step collection of personal details:

  * Name
  * Age
  * Gender
  * Email
  * Mobile
  * Country
  * Profession

* Strict input validation (alphabetic name, proper email, 10-digit mobile, etc.)

* Supports multiple LLM providers (**Gemini default**, optional Anthropic/OpenAI)

* Final summary displayed in a clean **table format**

* Option to restart the conversation

---

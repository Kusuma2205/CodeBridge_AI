
## 📘 README.md — CodeBridge AI

# 🔄 CodeBridge AI

CodeBridge AI is a Streamlit-powered web application that translates code between Python and Java, with step-by-step explanations. It uses Hugging Face's hosted models via their Inference API to generate translations and logic breakdowns.

---

## 🚀 Features

- Translate code between Python ↔ Java
- Explain syntax and logic transformations
- Detect and correct potential errors
- Simple, user-friendly Streamlit interface
- Uses Hugging Face Inference API with secure `.env` key

---

## 🧰 Technologies Used

- Python 3.10+
- Streamlit
- Hugging Face Inference API
- dotenv
- requests

---

## 📁 Project Structure

```
CodeBridge_AI/
├── app.py                   # Streamlit frontend
├── .env                    # Stores Hugging Face API key (excluded from Git)
├── .gitignore              # Prevents secrets from being pushed
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── modules/
    ├── __init__.py         # Makes 'modules' a package
    └── ai_translator.py    # Backend logic for translation
```

---

## 🔐 Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/Kusuma2205/CodeBridge_AI.git
   cd CodeBridge_AI
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # or .venv\Scripts\activate on Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create a `.env` file**
   ```
   HF_API_KEY=your_huggingface_api_key_here
   ```

5. **Run the app**
   ```bash
   streamlit run app.py
   ```

---

## 🧠 How It Works

- User selects translation direction (Python → Java or Java → Python)
- Inputs code into a text area
- On clicking "Translate", the app sends a prompt to Hugging Face
- The model returns translated code with explanations
- Output is displayed in a readable format

---



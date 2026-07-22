# AI_assistant
# 🤖 PY Assistant – AI-Powered Virtual Assistant

PY Assistant is a web-based AI virtual assistant built with **Python, Flask, SQLAlchemy, SQLite, HTML, CSS, and JavaScript**. It combines rule-based automation with **Groq AI (Llama 3.1)** to provide intelligent conversations and useful everyday utilities through a modern, responsive interface.

---

## ✨ Features

- 🔐 User Registration & Secure Login
- 🤖 AI Chat powered by Groq (Llama 3.1)
- 💬 Chat History Management
- 🎤 Voice Command Support
- 📚 Wikipedia Search
- 🌦️ Weather Lookup
- ▶️ Play Videos on YouTube
- 🖥️ Open Desktop Applications (Windows)
- 🌐 Open Popular Websites
- 😊 Random Motivation Quotes & Jokes
- 🗑️ Delete Individual Chats
- 🧹 Clear Complete Chat History
- 🎨 Modern Futuristic UI with Animated Effects

---

## 🛠️ Tech Stack

### Backend

- Python
- Flask
- SQLAlchemy
- SQLite
- Groq API (Llama 3.1)
- Werkzeug Security

### Frontend

- HTML5
- CSS3
- JavaScript

### Libraries Used

- Flask
- Flask-SQLAlchemy
- Groq
- Wikipedia
- PyWhatKit
- Werkzeug
- datetime
- random
- os
- webbrowser
- time

---

## 📂 Project Structure

```text
PY-Assistant/
│── app.py
│── assistant.db
│── requirements.txt
│── templates/
│   ├── index.html
│   ├── login.html
│   └── register.html
│── static/
│   ├── css/
│   ├── js/
│   └── images/
│── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YuvikaSharma2909/py_assistant.git
cd py_assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Add Your Groq API Key

Replace:

```python
client = Groq(api_key="YOUR_GROQ_API_KEY")
```

with your own API key.

> **Security Note:** Never hardcode API keys in production. Store them in environment variables or a `.env` file.

### 6. Run the Project

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## 💡 How It Works

```text
User
   │
   ▼
Frontend (HTML, CSS, JS)
   │
   ▼
Flask Backend
   │
   ▼
process_command()
   │
   ├── SQLite Database
   ├── Groq AI
   ├── Wikipedia
   ├── Weather
   ├── YouTube
   └── System Commands
   │
   ▼
Response
   │
   ▼
User
```

---

## 📸 Screenshots

Add screenshots here:

- 🔐 Login Page
- <img width="780" height="538" alt="image" src="https://github.com/user-attachments/assets/5fa00203-e741-4162-a5a3-8eb0589502f8" />

- 📝 Registration Page
- <img width="549" height="524" alt="image" src="https://github.com/user-attachments/assets/19e6be58-5fa2-43e7-9e97-44b815c5b726" />

- 🤖 Chat Interface
- <img width="1359" height="652" alt="image" src="https://github.com/user-attachments/assets/a548bdc8-1db5-47ca-9aee-08515ea61ba2" />

- 💬 Chat History Sidebar
- <img width="297" height="701" alt="image" src="https://github.com/user-attachments/assets/4fe94f36-7358-442a-b96b-dcec82bcb963" />

- 🧠 AI Conversation
<img width="812" height="615" alt="image" src="https://github.com/user-attachments/assets/6ae6530c-fd5b-4b91-b230-3feaa4f4a5c6" />

---

## 🚀 Future Improvements

- 🔊 Text-to-Speech (Voice Output)
- 🌍 Multi-language Support
- 📄 PDF Summarization
- 🖼️ AI Image Generation
- ☁️ Cloud Deployment
- 📧 Email Integration
- 🧠 Context-Aware AI Memory

---

## 👨‍💻 Author

**Yuvika Sharma**

- 🐍 Python Developer
- 🌐 Full Stack Web Developer (Learning React & Django)

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ **Star** on GitHub!

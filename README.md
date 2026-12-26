# 🤖 AI Personal Assistant – Flask & Gemini API

An AI-powered personal assistant built using **Python, Flask, and Google Gemini API**. This application provides intelligent question answering and email summarization through a simple and interactive web interface.

The project demonstrates how Generative AI can be integrated into a Flask backend to build practical AI-powered applications.

---

## ✨ Features

### 💬 1. Ask Anything
- Ask questions on different topics.
- Receive intelligent AI-generated responses.
- Powered by Google's Gemini API.

### 📧 2. Email Summarizer
- Submit lengthy email content.
- Generate concise summaries in 2–3 sentences.
- Uses a specialized email assistant system instruction.

### ⚡ 3. Backend Features
- Flask-based backend architecture.
- REST API endpoints.
- JSON responses.
- Input validation.
- Exception handling.
- Secure API key management using environment variables.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Backend web framework |
| Google Gemini API | AI response generation |
| Google GenAI SDK | Gemini integration |
| HTML | Frontend structure |
| JavaScript | Frontend interaction |
| Python-dotenv | Environment variable management |

---

## 📚 Concepts Implemented

Through this project, I explored:

- Generative AI and Large Language Models (LLMs).
- Google Gemini API integration.
- Flask application development.
- REST API development.
- HTTP POST requests.
- JSON request and response handling.
- Prompt engineering.
- System instructions.
- Temperature and token configuration.
- Environment variable management.
- Backend and frontend integration.
- Exception handling.

---

## 📂 Project Structure

```text
AI-Personal-Assistant-Flask/
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── app.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

*Note: The structure is a suggested layout. Adjust it according to your actual project files.*

---

## ⚙️ Installation & Setup

Follow these steps to run the application locally.

### 1. Clone the Repository

```bash
git clone https://github.com/ronyadhikary250905-cloud/AI-Personal-Assistant-Flask.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Personal-Assistant-Flask
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never upload your `.env` file or API credentials to GitHub.

### 7. Run the Application

```bash
python app.py
```

### 8. Open in Browser

```text
http://127.0.0.1:5000/
```

---

## 🔗 API Endpoints

The application provides the following endpoints:

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Loads the frontend interface |
| `/ask` | POST | Generates AI-powered answers |
| `/summarize` | POST | Summarizes email content |

### 1. Ask Anything

**POST `/ask`**

Request:

```text
question=What is Artificial Intelligence?
```

Successful response:

```json
{
    "response": "Artificial Intelligence is..."
}
```

### 2. Email Summarizer

**POST `/summarize`**

Request:

```text
email=Your complete email content here
```

Successful response:

```json
{
    "response": "Here is a concise summary of your email..."
}
```

---

## 🎯 Project Objective

The primary objective of this project is to gain practical experience in developing AI-powered backend applications using Flask and Google Gemini API.

Through this project, I learned how to:

- Integrate Large Language Models into Python applications.
- Build backend services using Flask.
- Create REST API endpoints for AI functionalities.
- Design task-specific prompts for different AI features.
- Connect frontend interfaces with backend APIs.
- Handle API responses and errors.
- Manage sensitive credentials securely.

---

## 🚀 Future Enhancements

- 🧠 Conversational memory.
- 🎙️ Voice-based AI interaction.
- 📄 PDF and document summarization.
- 📧 Email drafting and rewriting.
- 👤 User authentication.
- 💾 Database integration.
- 🛠️ AI agent capabilities and tool calling.

---

## 👨‍💻 Developer

**Rony Adhikary**

Aspiring AI/ML Engineer | Full-Stack Developer

🔗 GitHub: [ronyadhikary250905-cloud](https://github.com/ronyadhikary250905-cloud)

---

## ⭐ Support

If you find this project interesting, consider giving it a ⭐ on GitHub!

**Built with Python, Flask, and Google Gemini AI.** 🚀

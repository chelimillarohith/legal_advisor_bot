
# ⚖️ LexCourt AI – Legal Simulation System

LexCourt AI is an AI-powered legal simulation platform designed to simulate courtroom proceedings, legal arguments, and judicial decision-making. The system provides an interactive environment for students, researchers, and individuals interested in understanding legal proceedings through artificial intelligence.

## 🚀 Features

- **Dashboard:** Centralized interface for accessing legal simulation features.
- **Courtroom Mode:** Simulates legal arguments between opposing parties using AI.
- **Judge Mode:** Analyzes case details and generates simulated judicial decisions.
- **Case Management:** Create and manage legal cases.
- **Case History:** Interface for accessing previous legal simulations.
- **AI Integration:** Generates legal arguments and responses using Groq API.
- **Interactive Interface:** Modern and user-friendly web application.

## 🛠️ Technology Stack

| Component | Technology |
|-----------|------------|
| Programming Language | Python, JavaScript |
| Frontend | HTML, CSS, JavaScript, Vite |
| Backend | Django |
| Database | SQLite |
| AI Integration | Groq API |
| LLM Model | Llama 3.3 70B |
| API Communication | REST APIs, JSON |
| Version Control | Git, GitHub |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Frontend Interface]
    B --> C[Django Backend]
    C --> D[Case Processing]
    D --> E[Groq API]
    E --> F[Llama 3.3 LLM]
    F --> D
    D --> G[Courtroom Mode]
    D --> H[Judge Mode]
    C <--> I[(SQLite Database)]
    G --> B
    H --> B
```

## 📂 Project Structure

```text
LexCourt-AI/
│
├── backend/
│   ├── cases/
│   ├── config/
│   ├── .env.example
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── index.html
│   ├── package.json
│   └── package-lock.json
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python
- Node.js and NPM
- Git
- Groq API Key

### 1. Clone the Repository

```bash
git clone https://github.com/chelimillarohith/LexCourt-AI.git
cd LexCourt-AI
```

### 2. Backend Setup

Navigate to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create the environment configuration file:

```powershell
Copy-Item .env.example .env
```

Open the `.env` file and configure your Groq API key using the variable names provided in `.env.example`.

Get your API key from:

https://console.groq.com/keys

Apply database migrations:

```bash
python manage.py migrate
```

Start the Django backend server:

```bash
python manage.py runserver
```

Backend URL:

http://127.0.0.1:8000/

### 3. Frontend Setup

Open a new terminal and navigate to the frontend folder from the project root:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the frontend development server:

```bash
npm run dev
```

Open the URL displayed in the terminal, typically:

http://localhost:5173/

## 📖 How It Works

1. The user enters a case title and case details.
2. The user selects Courtroom Mode or Judge Mode.
3. The Django backend processes the case information.
4. The Groq API generates AI-powered legal arguments or simulated judgments.
5. The generated responses are displayed through the frontend interface.
6. The case history interface provides access to previous simulations where persistence is enabled.

## 🎯 Project Objectives

- Simplify the understanding of legal proceedings.
- Provide an interactive legal simulation environment.
- Generate AI-powered legal arguments and simulated judgments.
- Support digital case management.
- Demonstrate the application of generative AI in the legal domain.

## 🔮 Future Enhancements

- User authentication and role-based access.
- Voice-enabled courtroom simulations.
- Legal document upload and analysis.
- PDF report generation.
- Legal knowledge retrieval using RAG.
- Multilingual support.
- Cloud deployment.
- Advanced case analytics.

## 🔒 Security

- API keys are managed using environment variables.
- Sensitive configuration files are excluded from version control.
- Local database files should not be uploaded to public repositories.

## ⚠️ Disclaimer

LexCourt AI is developed for educational and research purposes only. AI-generated legal arguments and judgments are simulations and should not be considered professional legal advice or actual judicial decisions.

## 👨‍💻 Developer

**Rohith Chelimilla**

- GitHub: https://github.com/chelimillarohith
- LinkedIn: https://www.linkedin.com/in/rohith-chelimilla/
- Email: rohithchelimilla@gmail.com

---

⭐ If you find this project useful, consider starring the repository!

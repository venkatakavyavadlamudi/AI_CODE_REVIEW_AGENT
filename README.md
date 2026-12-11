# 🤖 AI Code Review Agent

An AI-powered code review system built using **Python, LangChain, LangGraph, Groq LLM, and SQLite**. It analyzes submitted source code against predefined programming requirements, evaluates code quality, identifies potential bugs, and generates an automated review decision.

## 📌 Project Overview

The AI Code Review Agent automates the initial code review process by analyzing source code based on user-defined requirements.

Users can create projects, provide programming requirements, and submit source code files for review. The agent analyzes the submitted code and generates a detailed report with quality scores, requirement coverage, potential issues, and recommendations.

## ✨ Features

- **Project Management:** Create projects and store programming requirements.
- **Code Quality Analysis:** Evaluate readability, naming conventions, code structure, maintainability, and coding practices.
- **Requirement Coverage Analysis:** Identify covered, partially covered, and missing requirements.
- **Bug Identification:** Identify potential logical errors, runtime issues, input validation problems, and other concerns.
- **Automated Review Decision:** Classify submitted code into:
  - Approved
  - Needs Review
  - Rework
- **Conditional Workflow:** Use LangGraph conditional edges to determine the final review decision.
- **SQLite Database:** Store project requirements and completed review reports.
- **Multiple Language Support:** Accept source files written in different programming languages.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM integration and prompt management |
| LangGraph | AI agent workflow orchestration |
| Groq | Language model inference |
| SQLite | Database and persistent storage |
| python-dotenv | Environment variable management |

## 🏗️ Project Architecture

The project follows a modular architecture.

```text
AI_CODE_REVIEW_AGENT/
│
├── agent/
│   ├── __init__.py
│   ├── state.py
│   ├── nodes.py
│   └── workflow.py
│
├── database.py
├── code_parser.py
├── main.py
│
├── requirements.txt
├── .env
├── .gitignore
│
├── sample_code.py
└── sample_requirements.txt
```

### File Descriptions

| File | Description |
|---|---|
| `main.py` | Main entry point and terminal interface |
| `database.py` | SQLite database operations |
| `code_parser.py` | Reads and validates submitted source files |
| `agent/state.py` | Defines shared LangGraph state |
| `agent/nodes.py` | Contains AI analysis and decision nodes |
| `agent/workflow.py` | Defines the LangGraph workflow |
| `requirements.txt` | Lists project dependencies |
| `.env` | Stores the Groq API key |
| `.gitignore` | Excludes sensitive and unnecessary files |
| `sample_code.py` | Sample source code for testing |
| `sample_requirements.txt` | Sample programming requirements |

## 🔄 Workflow

The agent follows a sequential analysis workflow with conditional routing.

```mermaid
flowchart TD
    A([Start]) --> B[Enter Project Requirements]
    B --> C[Save Requirements in SQLite]
    C --> D[Submit Source Code File]
    D --> E[Read and Validate Code]
    E --> F[Analyze Code Quality]
    F --> G[Check Requirement Coverage]
    G --> H[Identify Potential Bugs]
    H --> I{Evaluate Results}
    I -->|High/Critical Severity or Coverage < 50%| J[Rework]
    I -->|Coverage >= 85%, Quality >= 80%, Severity None/Low| K[Approved]
    I -->|Other Conditions| L[Needs Review]
    J --> M[Display Review Report]
    K --> M
    L --> M
    M --> N[Save Completed Review in SQLite]
    N --> O([End])
```

### Analysis Components

**1. Code Quality Analysis**

Evaluates:
- Code readability
- Naming conventions
- Code structure
- Maintainability
- Error handling
- Coding best practices

**2. Requirement Coverage Analysis**

Compares submitted source code against project requirements and identifies:
- Covered requirements
- Partially covered requirements
- Missing requirements

**3. Bug Identification**

Analyzes potential:
- Logical errors
- Runtime issues
- Input validation problems
- Edge cases
- Security concerns

**4. Final Decision**

The agent uses LangGraph conditional routing to generate one of three decisions:

| Decision | Description |
|---|---|
| Approved | Code meets the configured quality and coverage thresholds |
| Needs Review | Code requires further examination |
| Rework | Significant issues need to be addressed |

## 💾 Database Design

The project uses SQLite for persistent storage.

**1. Projects Table**

Stores project information and programming requirements.

**2. Code Reviews Table**

Stores:
- Project ID
- Submitted filename
- Programming language
- Source code
- Quality score
- Requirement coverage score
- Final decision
- Recommendations
- Complete review report
- Review timestamp

Database file: `code_review.db`

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later
- VS Code or another Python IDE
- Groq API key
- Internet connection

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI_CODE_REVIEW_AGENT
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual GitHub repository URL.

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your actual Groq API key.

### Step 5: Run the Application

```bash
python main.py
```

## ▶️ How to Use

When you execute the application, the following menu appears:

```text
========== AI CODE REVIEW AGENT ==========

1. Add project requirements
2. Review source code
3. Exit

Choose an option:
```

**Option 1: Add Project Requirements**

- Enter the project title.
- Enter programming requirements.
- Type `END` on a new line to finish.
- Requirements are saved in SQLite.

**Option 2: Review Source Code**

- Select an existing project.
- Enter the full path of your source code file.
- The agent reads and analyzes the code.
- View the code quality score, requirement coverage, potential issues, and final decision.
- Completed review reports are saved in SQLite.

**Option 3: Exit**

Exit the application.

## 📂 Supported File Extensions

The code parser supports the following extensions:

`.py`, `.js`, `.jsx`, `.ts`, `.tsx`, `.java`, `.cpp`, `.c`, `.cs`, `.go`, `.php`, `.rb`, `.sql`

The current parser also enforces a 30,000-character source-code limit.

## 🔐 Security

- Store API keys in environment variables.
- Never expose your Groq API key in public repositories.
- Do not commit `.env` files.
- The current version performs static AI-based analysis and does not execute submitted source code.

## 🚀 Future Enhancements

- Automated test-case generation.
- Safe code execution using an isolated sandbox.
- AI-powered code correction suggestions.
- Review history and comparison.
- Streamlit-based interactive dashboard.
- Downloadable code review reports.
- More advanced code quality and security analysis.

## 🎯 Project Objective

The objective of this project is to simplify the initial software code review process using AI agents and workflow orchestration. By combining LangGraph, LangChain, Groq, and SQLite, the system provides a modular approach to analyzing source code and evaluating its compliance with programming requirements.

---

**Developed using Python, LangChain, LangGraph, Groq, and SQLite.**

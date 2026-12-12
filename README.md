
# AI-Powered Customer Support Ticket Workflow

An AI-powered customer support automation system built using Python, LangGraph, LangChain, Google Gemini API, RAG, FAISS, HuggingFace, and Streamlit.

The system automatically classifies customer support tickets, retrieves relevant information from company knowledge documents, generates AI-powered responses, and uses Human-in-the-Loop approval before sending or escalating tickets.

## 🚀 Features

- **AI Ticket Classification:** Automatically classifies customer tickets by category, priority, and intent using Google Gemini.
- **RAG-Based Knowledge Retrieval:** Retrieves relevant information from PDF and TXT knowledge documents.
- **Semantic Search:** Uses HuggingFace embeddings and FAISS for similarity-based document retrieval.
- **AI Response Generation:** Generates professional and context-aware customer support responses using Gemini.
- **Human-in-the-Loop Approval:** Allows human reviewers to approve or reject AI-generated responses.
- **Workflow Interrupt and Resume:** Uses LangGraph's interrupt and resume functionality to pause and continue workflows after human decisions.
- **Conditional Routing:** Sends approved responses through a simulated sending process and escalates rejected tickets.
- **Streamlit Interface:** Provides a web interface for submitting tickets and reviewing generated responses.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| LangGraph | AI workflow orchestration and state management |
| LangChain | LLM and RAG integrations |
| Google Gemini API | Ticket classification and response generation |
| HuggingFace | Text embeddings |
| Sentence Transformers | Semantic text representation |
| FAISS | Vector similarity search |
| Streamlit | Web application interface |
| PyPDF | PDF document loading |

## 🏗️ Project Architecture

```text
Customer Support Ticket
          |
          v
   Ticket Classification
          |
          v
    Knowledge Retrieval
       (RAG + FAISS)
          |
          v
   Response Generation
      (Gemini API)
          |
          v
    Human Approval
          |
      +---+---+
      |       |
   Approve  Reject
      |       |
      v       v
  Send      Escalate
 Response    Ticket
(Simulation)
```

## 📂 Project Structure

```text
AI-powered-Customer-Support-Ticket-Workflow/
│
├── documents/
│   └── Support_Knowledge.txt
│
├── src/
│   ├── __init__.py
│   ├── state.py
│   ├── classifier.py
│   ├── retriever.py
│   ├── response_generator.py
│   ├── approval.py
│   ├── nodes.py
│   └── graph.py
│
├── app.py
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Ankit2236/AI-powered-Customer-Support-Ticket-Workflow.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-powered-Customer-Support-Ticket-Workflow
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API Key

Create a `.env` file in the project root directory:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Get your API key from Google AI Studio:

https://aistudio.google.com/apikey

**Important:** Never upload your `.env` file or API key to GitHub.

### 6. Add Knowledge Documents

Place your company knowledge documents inside the `documents/` directory.

Supported formats:
- PDF
- TXT

### 7. Build the FAISS Knowledge Base

Run:

```bash
python -m src.test_retriever
```

This creates the local FAISS vector index from the available knowledge documents.

### 8. Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 🔄 How It Works

### Step 1: Ticket Submission
The user submits a support ticket containing customer details and the issue description.

### Step 2: Ticket Classification
Gemini analyzes the customer message and identifies:
- Category
- Priority
- Intent

### Step 3: Knowledge Retrieval
The RAG pipeline searches the FAISS vector store and retrieves relevant information from company documents.

### Step 4: Response Generation
Gemini generates a professional customer response using the retrieved knowledge and ticket details.

### Step 5: Human Approval
The workflow pauses using LangGraph's `interrupt()` function and waits for a human reviewer.

### Step 6: Conditional Routing

- **Approved:** The workflow resumes and simulates sending the generated response.
- **Rejected:** The workflow captures reviewer feedback and escalates the ticket.

## 🧠 Key Concepts Implemented

- Retrieval-Augmented Generation (RAG)
- Large Language Model (LLM) Integration
- Text Embeddings
- Vector Similarity Search
- LangGraph StateGraph
- Workflow Nodes and Edges
- Conditional Routing
- Human-in-the-Loop
- Interrupt and Resume
- Checkpointing
- Streamlit Application Development

## 🔮 Future Improvements

- Integrate Gmail or an email service for actual customer response delivery.
- Add PostgreSQL or SQLite for persistent ticket storage.
- Implement persistent LangGraph checkpointing.
- Add authentication and role-based access control.
- Improve ticket routing based on priority and category.
- Add logging, monitoring, and AI response evaluation.

## 👨‍💻 Author

**Ankit Kumar**

GitHub: https://github.com/Ankit2236

Project Repository:

https://github.com/Ankit2236/AI-powered-Customer-Support-Ticket-Workflow

---

⭐ If you find this project useful, consider giving the repository a star.

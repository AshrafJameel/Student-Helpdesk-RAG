# Student Helpdesk – AI-Powered RAG Chatbot

**Developed by: Ashraf Jameel**

## 1. Project Overview

Student Helpdesk is an AI-powered chatbot that helps students find information about academic services, examinations, scholarships, attendance, placements, and other student support activities.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from a student FAQ dataset and generate answers using a Large Language Model.

It provides answers based strictly on the available dataset.

## 2. Project Objectives

- Provide quick answers to student-related queries.
- Retrieve relevant information using semantic search.
- Generate context-based responses using an LLM.
- Maintain conversation history using SQLite.
- Display retrieved FAQ sources to improve transparency.
- Avoid generating unsupported answers.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Pandas | Dataset loading and cleaning |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| Groq API | AI response generation |
| Streamlit | User interface |
| SQLite | Conversation history |
| NumPy | Numerical operations |

## 4. System Architecture

The application follows this workflow:

1. Load student FAQ records from a CSV dataset.
2. Clean and preprocess the dataset.
3. Convert FAQ questions into numerical embeddings.
4. Store embeddings in a FAISS vector database.
5. Convert the user's question into an embedding.
6. Retrieve relevant FAQ records using similarity search.
7. Pass the retrieved context to the Groq language model.
8. Generate a context-grounded answer.
9. Display the answer and retrieved sources in Streamlit.
10. Store conversation messages in SQLite.

## 5. Project Structure

```text
Student-Helpdesk-RAG/
│
├── dataset/
│   └── student_faq.csv
│
├── database/
│   └── chat_history.db
│
├── screenshots/
│
├── app.py
├── chatbot.py
├── chat_history.py
├── data_loader.py
├── embeddings.py
├── retrieval.py
├── vector_store.py
│
├── student_faq.index
├── student_documents.pkl
├── requirements.txt
├── .gitignore
└── README.md
```

## 6. Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/skrafi2004/Student-Helpdesk-RAG.git
```

### Step 2: Navigate to the project directory

```bash
cd Student-Helpdesk-RAG
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the Groq API key

Create a `.env` file in the project directory:

```text
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own API key.

### Step 6: Build the vector database

```bash
python vector_store.py
```

### Step 7: Launch the application

```bash
streamlit run app.py
```

## 7. Main Features

- AI-powered student support chatbot.
- Semantic question retrieval.
- FAISS vector database.
- Context-based answer generation.
- Retrieved source display.
- Persistent chat history using SQLite.
- Clear conversation history.
- Interactive Streamlit dashboard.
- Fallback response for unavailable information.

## 8. Testing

The application can be tested using questions related to:

- Student admissions
- Attendance
- Scholarships
- Examination hall tickets
- Examination results
- College fees
- Library services
- Placements
- Internships
- Student support

Unsupported questions should return:

`I could not find this information in the provided dataset.`

## 9. Future Enhancements

- Support for PDF document uploads.
- Student login and authentication.
- Multiple dataset support.
- Multilingual chatbot responses.
- Admin dashboard for FAQ management.
- Cloud deployment.

## 10. Developer

**Name:** Ashraf Jameel

**Project:** Student Helpdesk – AI-Powered RAG Chatbot

**GitHub:** https://github.com/AshrafJameel
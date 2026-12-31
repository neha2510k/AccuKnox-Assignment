# AccuKnox - AI Security Engineer Trainee

## Problem Statement 1

### 1.1 API Data Retrieval and Storage
[View Python Code](books.py)

### 1.2 Data Processing and Visualization
[View Python Code](scores.py)

[View Bar Chart](student_scores.png)

### 1.3 CSV Data Import to Database
[View Python Code](import_users.py)

### 1.4 Most Complex Python Code

Project: MediVault

[Anomaly Detection Service](https://github.com/neha2510k/MediVault/blob/main/ai-service/services/anomaly_service.py)

### 1.5 Most Complex Database Code

Project: MediVault

[MySQL Database Schema](https://github.com/neha2510k/MediVault/blob/main/database/schema.sql)

## Assumptions

- **1.1** Since no specific API was mentioned, I used the Open Library API to fetch five books by George Orwell.

- **1.2** Since no dataset was provided, I created sample data for six students with marks out of 100 and used a local HTTP server to fetch the data.

- **1.3** I considered email addresses as unique identifiers. Duplicate entries, missing details and invalid email formats are skipped during insertion.

## How to Run

### Requirements
- Python 3.12
- Matplotlib
- Internet connection for the Books API

### Install Dependencies
`python -m pip install matplotlib`

### 1.1 API Data Retrieval and Storage
`python books.py`

### 1.2 Data Processing and Visualization

Start the local server in Terminal 1.

`python -m http.server 8000 --bind 127.0.0.1 --directory data`

Open Terminal 2 and run the following command.

`python scores.py`

Press Ctrl+C in Terminal 1 to stop the server.

### 1.3 CSV Data Import
`python import_users.py`

## Problem Statement 2

## Problem Statement 2

### 2.1 Self-Assessment

| Technology | Rating |
|------------|--------|
| Large Language Models (LLMs) | B |
| Deep Learning | C |
| Artificial Intelligence (AI) | B |
| Machine Learning (ML) | B |

- B – Can code under supervision.
- C – Have a limited understanding of the subject.

### 2.2 Architecture of an LLM-Based Chatbot

An LLM-based chatbot allows users to ask questions in
everyday language and receive meaningful responses.

Consider a college chatbot that helps students find
information about examination schedules, attendance
requirements and college notices.

#### Key Components

1. **User Interface** – Provides a chat window where
   students can ask questions and view responses.
   React can be used to build the interface.

2. **Backend Service** – Handles incoming requests and
   manages communication between the frontend, database
   and language model. FastAPI can be used for this purpose.

3. **Knowledge Base** – Stores information from college
   circulars, academic calendars and student handbooks.
   A vector database helps retrieve relevant information
   based on the meaning of a question.

4. **Prompt Management** – Combines the student's question
   with relevant information and previous conversations
   to provide context to the language model.

5. **Large Language Model** – Processes the given information
   and generates a response. A model such as Gemini can
   be integrated through its API.

6. **Security and Validation** – Manages user authentication,
   restricts access to confidential information and checks
   responses before displaying them.

#### High-Level Working Approach

Suppose a student asks about the upcoming semester
examinations. The backend searches the knowledge base
for the relevant timetable and sends the retrieved
information along with the student's question to the LLM.

The model generates a response, which is checked and
displayed in the chat window. If the timetable is
unavailable, the chatbot should inform the student
instead of guessing the examination dates.


### 2.3 Vector Databases and Their Applications

A vector database stores and searches numerical
representations of data called embeddings. These
embeddings help identify similarities between pieces
of information based on their meaning.

This is particularly useful when two sentences have
similar meanings but use different words.

#### Hypothetical Problem Scenario

Consider the college chatbot discussed above. A student
might ask, "When is the last day to pay my exam fees?"

However, the official college circular might use the
heading "Examination Fee Payment Schedule."

A vector database can help identify the relevant circular
even though the student's question and the document use
different wording.

#### Choice of Vector Database – ChromaDB

For this application, I would choose ChromaDB for the
following reasons.

- **Local Storage** – It supports storing data locally,
  making it suitable for developing and testing a small
  application without setting up a separate cloud database.

- **Python Integration** – It is open-source and can be
  integrated with a Python-based backend.

- **Semantic Search** – It helps retrieve relevant
  documents based on the meaning of a student's question.

- **Metadata Filtering** – Documents can be tagged with
  details such as department, semester and academic year.
  These details can be used to narrow down search results.

#### Working Approach with ChromaDB

1. **Indexing** – College documents would be divided into
   smaller sections and converted into embeddings using
   a model such as all-MiniLM-L6-v2. These embeddings
   would be stored in ChromaDB along with the document
   sections and their metadata.

2. **Retrieval** – When a student asks a question, it
   would be converted into an embedding using the same
   model. ChromaDB would then retrieve the most relevant
   document sections.

3. **Generation** – The retrieved information and the
   student's question would be passed to Gemini to
   generate an understandable response.

This approach is known as Retrieval-Augmented Generation
(RAG). It helps the chatbot provide answers based on
college documents and reduces the chances of generating
incorrect information.

## Problem Statement 3

### Project I Am Proud Of – MediVault

[View MediVault on GitHub](https://github.com/neha2510k/MediVault)

### Why It Was Challenging
-Balancing patient privacy with emergency access was challenging.
-Timestamp differences between Java and MySQL caused audit log verification issues.
-Integrating the AI service required handling failures without disrupting the application.
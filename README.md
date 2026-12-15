# Intelligent College Helpdesk Assistant

## 1. Project Overview

The Intelligent College Helpdesk Assistant is an NLP-based chatbot designed to answer common student questions related to college information.

The application uses a predefined knowledge base and Natural Language Processing techniques to identify relevant questions and retrieve suitable answers.

Students can interact with the chatbot through a Streamlit web interface.

The system supports six major categories:

- Admissions
- Academics
- Placements
- Scholarships
- Examinations
- Campus Facilities

## 2. Project Objectives

- Develop an intelligent college FAQ chatbot.
- Build a knowledge base containing at least 50 question-and-answer pairs.
- Process student queries using text normalization and stop-word removal.
- Retrieve relevant answers using TF-IDF and cosine similarity.
- Handle minor spelling errors and different question formulations.
- Identify ambiguous and unsupported questions.
- Display answers, categories, similarity scores and related questions.
- Evaluate chatbot performance using a separate test dataset.

## 3. Technologies Used

| Technology   | Purpose                                 |
| ------------ | --------------------------------------- |
| Python       | Core programming language               |
| Streamlit    | Web application interface               |
| NLTK         | Stop-word processing                    |
| Scikit-learn | TF-IDF and cosine similarity            |
| Pandas       | Evaluation and result analysis          |
| NumPy        | Numerical operations                    |
| JSON         | Knowledge base and test dataset storage |

## 4. Project Architecture

The application follows a modular architecture.

1. **User Interface:** Accepts student questions through Streamlit.
2. **Chatbot Module:** Validates questions and manages responses.
3. **Preprocessing Module:** Normalizes text, tokenizes words and removes stop words.
4. **Retrieval Module:** Uses TF-IDF and cosine similarity to identify relevant FAQ records.
5. **Knowledge Base:** Stores questions, variations, categories and answers.
6. **Evaluation Module:** Tests the chatbot using a separate dataset and calculates performance metrics.

## 5. Project Structure

```text
Smart-College-Helpdesk/
│
├── data/
│   ├── knowledge_base.json
│   └── test_queries.json
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── retrieval.py
│   └── chatbot.py
│
├── evaluation/
│   ├── evaluate.py
│   └── results/
│       ├── evaluation_results.csv
│       ├── baseline_results.csv
│       └── final_evaluation_results.csv
│
├── screenshots/
│
├── app.py
├── requirements.txt
├── README.md
└── technical_report.md
```

## 6. Installation and Setup

### Prerequisites

- Python 3.11 or a compatible Python version.
- Visual Studio Code.
- pip package manager.

### Step 1: Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Smart-College-Helpdesk
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Download NLTK stop words

```bash
python -c "import nltk; nltk.download('stopwords')"
```

## 7. Running the Application

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

Enter a college-related question in the chat input to receive an answer.

The interface displays the answer, category, similarity score and related questions when available.

## 8. Running Individual Modules

To test the knowledge base loader:

```bash
python -m src.data_loader
```

To test text preprocessing:

```bash
python -m src.preprocessing
```

To test the retrieval engine:

```bash
python -m src.retrieval
```

To test the chatbot through the command line:

```bash
python -m src.chatbot
```

## 9. Evaluation

The chatbot is evaluated using a separate dataset containing 30 test queries.

The test dataset includes:

- Normal questions.
- Paraphrased questions.
- Questions containing spelling errors.
- Ambiguous questions.
- Out-of-scope questions.

The evaluation measures supported and unsupported query decisions, category prediction accuracy and performance across different query types.

### Final Evaluation Results

| Metric                                 |     Result |
| -------------------------------------- | ---------: |
| Total test queries                     |         30 |
| Correct decisions                      |         30 |
| Decision accuracy                      |       100% |
| Supported category accuracy            |       100% |
| Correctly rejected unsupported queries | 6 out of 6 |
| Normal query accuracy                  |       100% |
| Paraphrase accuracy                    |       100% |
| Spelling-error accuracy                |       100% |
| Ambiguous query accuracy               |       100% |
| Out-of-scope query accuracy            |       100% |

These results represent performance on the current 30-query test dataset and should not be interpreted as a guarantee of performance on all possible student questions.

Detailed results are available in:

```text
evaluation/results/final_evaluation_results.csv
```

## 10. Limitations

- The chatbot uses a predefined knowledge base and cannot automatically answer questions outside its stored information.
- Retrieval performance depends on the quality and coverage of the knowledge base.
- Spelling correction uses vocabulary-based fuzzy matching and may not correct every possible spelling error.
- Category detection uses predefined keywords and phrases.
- The current evaluation dataset contains only 30 queries, so further testing with real student questions is required.
- The chatbot does not currently generate new answers using a generative AI model.

## 11. Future Enhancements

- Expand the knowledge base with institution-specific information.
- Improve intent detection and semantic search.
- Integrate sentence embeddings for better understanding of student queries.
- Add multilingual support.
- Introduce an administrative interface to manage FAQs.
- Explore integration with generative AI for more flexible responses.

## 12. Acknowledgements

This project was developed as part of a B.Tech technical assignment. AI-assisted development and external references should be disclosed in the final submission according to the assignment instructions.

---

**Project:** Intelligent College Helpdesk Assistant  
**Language:** Python  
**Interface:** Streamlit  
**Retrieval:** TF-IDF and Cosine Similarity

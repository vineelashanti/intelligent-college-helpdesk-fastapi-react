# TECHNICAL REPORT

# Intelligent College Helpdesk Assistant

## 1. Introduction

Educational institutions receive many questions from students regarding admissions, academics, placements, scholarships, examinations and campus facilities.

Students may need to contact different departments to obtain answers to these questions. This can take time, particularly when the same questions are repeatedly asked.

The Intelligent College Helpdesk Assistant is developed to provide automated responses to common college-related questions using Natural Language Processing (NLP) and information retrieval techniques.

The application accepts questions in natural language, processes the input, identifies the relevant category and retrieves the most suitable answer from a predefined knowledge base.

The chatbot is implemented using Python and Streamlit.

## 2. Problem Statement

Students often face difficulties obtaining information about college procedures and facilities.

Traditional helpdesk systems may require students to contact administrative staff or search through different information sources.

The objective of this project is to develop an intelligent chatbot that can understand different formulations of student questions and retrieve relevant answers from a structured knowledge base.

The system should also handle minor spelling errors, identify unsupported questions and avoid providing unreliable responses when a suitable answer cannot be found.

## 3. Project Objectives

The main objectives are:

1. Develop a college helpdesk chatbot using Python.
2. Create a knowledge base containing at least 50 question-and-answer records.
3. Organize information into six categories.
4. Apply NLP preprocessing techniques to student questions.
5. Handle different formulations and minor spelling errors.
6. Implement TF-IDF and cosine similarity for question retrieval.
7. Display the answer, category and similarity score.
8. Provide related questions when relevant.
9. Implement a configurable similarity threshold and fallback mechanism.
10. Evaluate the application using a separate test dataset.

## 4. Technologies Used

| Technology   | Purpose                                    |
| ------------ | ------------------------------------------ |
| Python       | Application development                    |
| Streamlit    | User interface                             |
| NLTK         | English stop-word processing               |
| Scikit-learn | TF-IDF vectorization and cosine similarity |
| Pandas       | Evaluation results and analysis            |
| NumPy        | Numerical operations                       |
| JSON         | Knowledge base and test dataset storage    |
| VS Code      | Development environment                    |

## 5. Knowledge Base Design

The knowledge base is stored in:

`data/knowledge_base.json`

It contains 60 question-and-answer records organized into six categories, with 10 records per category.

The six categories are:

1. Admissions
2. Academics
3. Placements
4. Scholarships
5. Examinations
6. Campus Facilities

Each knowledge-base record contains the following fields:

- `id`: Unique identifier for the record.
- `category`: Category to which the question belongs.
- `question`: Main question.
- `variations`: Alternative formulations of the question.
- `answer`: Response associated with the question.

Question variations help the retrieval system recognize different ways of asking the same question.

The knowledge base is stored separately from the core Python implementation, making it possible to add or modify FAQ records without changing the retrieval algorithm.

## 6. System Architecture

The application follows a modular architecture.

### 6.1 User Interface Module

File: `app.py`

The Streamlit application provides the interface through which students interact with the chatbot.

It provides:

- A welcome message.
- A chat input field.
- Chat history.
- A similarity threshold setting.
- A clear chat option.
- Display of retrieved answers.
- Category and similarity score information.
- Related questions.

### 6.2 Data Loader Module

File: `src/data_loader.py`

The data loader reads the knowledge base from the JSON file.

It also validates the structure of the knowledge base.

The validation process checks:

- Whether the knowledge-base file exists.
- Whether the JSON data is valid.
- Whether required fields are available.
- Whether question and answer values are valid.
- Whether record identifiers are unique.

### 6.3 Text Preprocessing Module

File: `src/preprocessing.py`

The preprocessing module prepares student questions for retrieval.

The main operations include:

**Text normalization:** Converts text into lowercase and removes unnecessary special characters and extra spaces.

**Tokenization:** Splits the normalized question into individual words.

**Stop-word removal:** Removes common English words that may contribute less to retrieval. Important negation words such as "no", "not", "nor" and "never" are preserved.

**Text preparation:** Combines the remaining tokens into processed text for the retrieval model.

These operations help standardize questions before similarity calculation.

### 6.4 Retrieval Module

File: `src/retrieval.py`

The retrieval module identifies the most relevant questions from the knowledge base.

It uses two TF-IDF vectorization approaches:

**Word-based TF-IDF**

- Uses word-level features.
- Uses unigram and bigram features.
- Helps identify important words and short phrases in questions.

**Character-based TF-IDF**

- Uses character n-grams.
- Uses character sequences of different lengths.
- Helps identify questions containing minor spelling differences.

The retrieval system combines both similarity scores using the following weighted formula:

Combined Similarity = (0.70 × Word Similarity) + (0.30 × Character Similarity)

Cosine similarity is used to calculate the similarity between the student's question and the stored FAQ questions.

The system keeps the highest score for each original FAQ record, ranks the records and returns up to three relevant results.

The retrieval module also identifies the intended college category using predefined keywords and phrases. Category-based filtering helps prevent questions from unrelated categories from becoming the selected answer.

### 6.5 Chatbot Module

File: `src/chatbot.py`

The chatbot module connects the retrieval engine with the response mechanism.

Its responsibilities include:

- Validating user input.
- Handling empty questions.
- Retrieving relevant FAQ records.
- Checking the similarity threshold.
- Returning the best matching answer.
- Providing related questions.
- Returning a fallback response when a reliable match is unavailable.

The default similarity threshold is 0.30.

If the best matching score is below the configured threshold, the chatbot does not provide the retrieved FAQ answer.

Instead, it displays a fallback message asking the student to ask a question related to the supported college categories.

### 6.6 Evaluation Module

File: `evaluation/evaluate.py`

The evaluation module tests the chatbot using a separate dataset stored in:

`data/test_queries.json`

It executes each test query and compares the chatbot's output with the expected result.

It calculates decision accuracy, supported category accuracy, correct rejections and performance across different query types.

Detailed evaluation results are saved as a CSV file.

## 7. Working Methodology

The chatbot follows the following sequence:

1. A student enters a question through the Streamlit interface.
2. The question is passed to the chatbot module.
3. The preprocessing module normalizes and prepares the text.
4. The retrieval module identifies the intended category.
5. Word-based and character-based TF-IDF vectors are generated.
6. Cosine similarity is calculated against stored FAQ questions.
7. The similarity scores are combined using the weighted formula.
8. The best matching FAQ records are ranked.
9. The chatbot checks the similarity threshold.
10. If a reliable match is available, the answer and related questions are displayed.
11. Otherwise, the chatbot returns a fallback or clarification response.

## 8. Confidence Threshold and Fallback Mechanism

A similarity threshold is used to determine whether a retrieved answer is sufficiently relevant.

The default threshold is 0.30.

A configurable threshold is available in the Streamlit sidebar.

A higher threshold requires a closer match and can reduce incorrect answers, but it may also reject some valid questions.

When no reliable answer is available, the chatbot displays a fallback response.

This mechanism is important because the chatbot should not confidently provide unrelated answers to unsupported questions.

The similarity score is a retrieval relevance score, not a calibrated probability of correctness.

## 9. User Interface

The application is developed using Streamlit.

The interface includes:

- Application title and welcome message.
- Chat input for student questions.
- Chat history.
- Similarity threshold control.
- Clear chat functionality.
- Retrieved answer display.
- Category information.
- Similarity score.
- Matched FAQ question.
- Related question suggestions.

The interface allows students to interact with the chatbot without requiring command-line knowledge.

## 10. Testing and Evaluation

The chatbot was evaluated using 30 test queries.

The dataset contains five types of questions:

| Query Type      | Number of Queries |
| --------------- | ----------------: |
| Normal          |                 6 |
| Paraphrase      |                12 |
| Spelling errors |                 6 |
| Ambiguous       |                 3 |
| Out of scope    |                 3 |
| Total           |                30 |

### 10.1 Evaluation Metrics

**Decision Accuracy**

Decision Accuracy = (Number of Correct Supported/Unsupported Decisions / Total Test Queries) × 100

**Supported Category Accuracy**

Supported Category Accuracy = (Number of Correctly Classified Supported Queries / Total Supported Queries) × 100

Correct rejection of unsupported questions is also measured separately.

### 10.2 Final Evaluation Results

The final evaluation was performed with a similarity threshold of 0.30.

| Metric                                   | Result |
| ---------------------------------------- | -----: |
| Total test queries                       |     30 |
| Supported queries                        |     24 |
| Unsupported queries                      |      6 |
| Correct decisions                        |     30 |
| Decision accuracy                        |   100% |
| Supported category accuracy              |   100% |
| Correctly rejected unsupported queries   |      6 |
| Incorrectly accepted unsupported queries |      0 |
| Incorrectly rejected supported queries   |      0 |

### 10.3 Results by Query Type

| Query Type      | Total | Correct | Accuracy |
| --------------- | ----: | ------: | -------: |
| Normal          |     6 |       6 |     100% |
| Paraphrase      |    12 |      12 |     100% |
| Spelling errors |     6 |       6 |     100% |
| Ambiguous       |     3 |       3 |     100% |
| Out of scope    |     3 |       3 |     100% |

The final evaluation achieved 100% decision accuracy on the current test dataset.

All supported questions were correctly classified, and all unsupported questions were correctly rejected.

These results are limited to the 30 test queries used in this evaluation. Additional testing with real student questions is necessary to assess performance on a broader range of inputs.

The detailed results are available in:

`evaluation/results/final_evaluation_results.csv`

## 11. Challenges and Solutions

### Challenge 1: Different Question Formulations

Students may ask the same question using different words.

**Solution:** Added alternative question variations to the knowledge base and used word-level TF-IDF retrieval.

### Challenge 2: Minor Spelling Errors

Misspelled words can reduce the similarity between a user question and a stored FAQ.

**Solution:** Used character-level TF-IDF features and spelling correction in the query-processing workflow.

### Challenge 3: Incorrect Category Matching

Questions from different categories may share words.

**Solution:** Added category intent detection and category-based retrieval filtering.

### Challenge 4: Unsupported Questions

Unrelated questions can sometimes match individual words in the knowledge base.

**Solution:** Added phrase-based category detection, category filtering, a configurable similarity threshold and fallback responses.

### Challenge 5: Reliable Evaluation

Testing only a few normal questions is insufficient to assess chatbot behavior.

**Solution:** Created a separate dataset containing normal, paraphrased, misspelled, ambiguous and out-of-scope questions.

## 12. Limitations

- The chatbot depends on its predefined knowledge base.
- It cannot automatically provide verified information that is not stored in the knowledge base.
- Category detection uses predefined keywords and phrases.
- Spelling correction may not handle every possible spelling error.
- TF-IDF retrieval does not provide full semantic understanding.
- The evaluation dataset contains only 30 queries.
- The current application does not use a generative AI model to create new answers.

## 13. Future Enhancements

The following improvements can be considered:

1. Expand the knowledge base using actual college information.
2. Integrate sentence embeddings for improved semantic retrieval.
3. Improve intent detection using machine learning.
4. Add support for multiple languages.
5. Provide an administrative interface to manage FAQ records.
6. Integrate a database for dynamic knowledge-base management.
7. Explore generative AI integration for more flexible responses.
8. Evaluate the application using a larger dataset of real student questions.

## 14. Conclusion

The Intelligent College Helpdesk Assistant was developed to automate responses to common college-related questions.

The system combines NLP preprocessing, TF-IDF vectorization, cosine similarity, category detection and a configurable fallback mechanism.

A Streamlit interface provides an interactive way for students to ask questions and receive relevant answers.

The final evaluation achieved 100% decision accuracy and 100% supported category accuracy on the 30-query test dataset.

The project demonstrates how NLP and information retrieval techniques can be combined to build a modular FAQ-based chatbot.

## 15. Development Tools and Assistance

The project was developed using Python and Visual Studio Code.

The implementation uses open-source Python libraries, including Streamlit, NLTK, Scikit-learn, Pandas and NumPy.

AI assistance was used during development for learning, code guidance, debugging and documentation preparation. The implementation was tested and evaluated locally.

---

**Project Name:** Intelligent College Helpdesk Assistant  
**Programming Language:** Python  
**Application Framework:** Streamlit  
**Retrieval Technique:** TF-IDF and Cosine Similarity  
**Evaluation Dataset:** 30 Queries

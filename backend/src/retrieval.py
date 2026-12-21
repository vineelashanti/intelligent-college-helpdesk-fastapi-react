
from difflib import get_close_matches

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.data_loader import load_knowledge_base
from src.preprocessing import normalize_text, preprocess_text

CATEGORY_KEYWORDS = {
    "Admissions": [
        "admission", "admissions", "apply",
        "application", "enroll", "enrollment",
        "register", "registration", "join",
        "admission process", "entrance exam",
        "admission documents"
    ],

    "Academics": [
        "academic", "academics", "course",
        "courses", "syllabus", "subject",
        "subjects", "curriculum", "timetable",
        "class", "classes", "faculty",
        "teacher", "teachers", "laboratory",
        "lab", "transcript"
    ],

    "Placements": [
        "placement", "placements", "job",
        "jobs", "company", "companies",
        "recruitment", "interview", "career",
        "training", "internship", "employment",
        "salary"
    ],

    "Scholarships": [
        "scholarship", "scholarships",
        "financial assistance", "financial aid",
        "financial support", "stipend",
        "education loan", "fee reimbursement",
        "funding", "scholarship documents",
        "scholarship eligibility"
    ],

    "Examinations": [
        "exam", "exams", "examination",
        "examinations", "hall ticket",
        "exam ticket", "exam result",
        "results", "marks", "grades",
        "question paper", "semester exam",
        "internal exam"
    ],

    "Campus Facilities": [
        "campus", "facility", "facilities",
        "hostel", "accommodation",
        "library", "transport",
        "transportation", "bus service",
        "canteen", "campus food",
        "sports", "wifi", "internet",
        "parking", "laboratory facilities"
    ]
}

class QuestionRetrieval:

    def __init__(self, knowledge_base=None):

        if knowledge_base is None:
            knowledge_base = load_knowledge_base()

        if not knowledge_base:
            raise ValueError("Knowledge base is empty.")

        self.knowledge_base = knowledge_base

        self.documents = []
        self.record_indexes = []

        for record_index, record in enumerate(self.knowledge_base):

            questions = [record["question"]]
            questions.extend(record["variations"])

            for question in questions:
                self.documents.append(question)
                self.record_indexes.append(record_index)

        self.vocabulary = set()

        for question in self.documents:
            self.vocabulary.update(normalize_text(question).split())

        for keywords in CATEGORY_KEYWORDS.values():
            for keyword in keywords:
                self.vocabulary.update(normalize_text(keyword).split())

        self.word_vectorizer = TfidfVectorizer(
            analyzer="word",
            ngram_range=(1, 2),
            sublinear_tf=True
        )

        self.char_vectorizer = TfidfVectorizer(
            analyzer="char_wb",
            ngram_range=(3, 5),
            sublinear_tf=True
        )

        word_documents = [
            preprocess_text(question)
            for question in self.documents
        ]

        char_documents = [
            normalize_text(question)
            for question in self.documents
        ]

        self.word_matrix = self.word_vectorizer.fit_transform(
            word_documents
        )

        self.char_matrix = self.char_vectorizer.fit_transform(
            char_documents
        )

    def correct_spelling(self, question):

        """
        Corrects common minor spelling errors using the
        vocabulary collected from the knowledge base.
        """

        words = normalize_text(question).split()
        corrected_words = []

        for word in words:

            if word in self.vocabulary or len(word) < 4:
                corrected_words.append(word)
                continue

            matches = get_close_matches(
                word,
                self.vocabulary,
                n=1,
                cutoff=0.82
            )

            if matches:
                corrected_words.append(matches[0])
            else:
                corrected_words.append(word)

        return " ".join(corrected_words)

    
    def get_category_intent(self, question):

        """
        Identifies the intended college category.

        Specific phrases are checked before individual keywords
        to avoid incorrect category detection.
        """

        normalized_question = self.correct_spelling(question)

        if any(phrase in normalized_question for phrase in [
            "financial assistance",
            "financial aid",
            "financial support",
            "scholarship",
            "scholarships",
            "scholership"
        ]):
            return ["Scholarships"]

        if any(phrase in normalized_question for phrase in [
            "admission",
            "admissions",
            "enroll",
            "enrollment",
            "apply for admission",
            "admission application"
        ]):
            return ["Admissions"]

        if any(phrase in normalized_question for phrase in [
            "flight ticket",
            "book a flight",
            "book flight",
            "order food",
            "food delivery",
            "deliver food",
            "deliver it to my home",
            "food to my home"
        ]):
            return []

        matched_categories = []

        for category, keywords in CATEGORY_KEYWORDS.items():

            for keyword in keywords:

                normalized_keyword = normalize_text(keyword)

                if normalized_keyword in normalized_question:

                    matched_categories.append(category)
                    break

        return matched_categories

    def search(self, user_question, top_k=3):

        if not isinstance(user_question, str):
            raise TypeError("Question must be a string.")

        if not user_question.strip():
            return []

        if top_k <= 0:
            raise ValueError("top_k must be greater than zero.")

        corrected_question = self.correct_spelling(user_question)

        processed_question = preprocess_text(corrected_question)
        normalized_question = normalize_text(corrected_question)

        if not processed_question:
            return []

        word_query = self.word_vectorizer.transform(
            [processed_question]
        )

        char_query = self.char_vectorizer.transform(
            [normalized_question]
        )

        word_scores = cosine_similarity(
            word_query,
            self.word_matrix
        )[0]

        char_scores = cosine_similarity(
            char_query,
            self.char_matrix
        )[0]

        combined_scores = (
            0.60 * word_scores +
            0.40 * char_scores
        )

        intended_categories = self.get_category_intent(
            corrected_question
        )

        best_scores = {}

        for index, score in enumerate(combined_scores):

            record_index = self.record_indexes[index]
            record = self.knowledge_base[record_index]

            if (
                intended_categories
                and record["category"] not in intended_categories
            ):
                continue

            adjusted_score = float(score)

            if (
                record_index not in best_scores
                or adjusted_score > best_scores[record_index]
            ):
                best_scores[record_index] = adjusted_score


        ranked_records = sorted(
            best_scores.items(),
            key=lambda item: item[1],
            reverse=True
        )

        results = []

        for record_index, score in ranked_records[:top_k]:

            record = self.knowledge_base[record_index]

            results.append({
                "record": record,
                "score": score
            })

        return results


if __name__ == "__main__":

    retrieval = QuestionRetrieval()

    test_questions = [
        "How can I apply for admission?",
        "How to applly for admision?",
        "Where can I get academik information?",
        "What are the placment oppertunities?",
        "How to applly for scholership?",
        "Can you book a flight ticket for me?"
    ]

    for question in test_questions:

        print("\n" + "=" * 60)
        print("Student Question:", question)

        corrected = retrieval.correct_spelling(question)

        print("Corrected Question:", corrected)

        print(
            "Detected Categories:",
            retrieval.get_category_intent(question)
        )

        results = retrieval.search(question, top_k=3)

        for rank, result in enumerate(results, start=1):

            record = result["record"]

            print(f"\nMatch {rank}")
            print("Question:", record["question"])
            print("Category:", record["category"])
            print("Similarity Score:", round(result["score"], 4))


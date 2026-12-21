

from src.retrieval import QuestionRetrieval


DEFAULT_SIMILARITY_THRESHOLD = 0.30


class CollegeHelpdeskChatbot:

    def __init__(self, threshold=DEFAULT_SIMILARITY_THRESHOLD):

        if not isinstance(threshold, (int, float)):
            raise TypeError("Threshold must be a number.")

        if not 0 <= threshold <= 1:
            raise ValueError("Threshold must be between 0 and 1.")

        self.threshold = float(threshold)

        self.retrieval_engine = QuestionRetrieval()

        self.fallback_message = (
            "Sorry, I could not find a reliable answer to your question. "
            "Please ask something related to college admissions, academics, "
            "placements, scholarships, examinations or campus facilities."
        )

        self.clarification_message = (
            "Could you please provide more details about your question? "
            "You can ask about admissions, academics, placements, "
            "scholarships, examinations or campus facilities."
        )

    def get_response(self, user_question):

        if not isinstance(user_question, str):
            raise TypeError("Question must be a string.")

        if not user_question.strip():

            return {
                "status": "invalid",
                "answer": "Please enter a question.",
                "category": None,
                "similarity_score": 0.0,
                "matched_question": None,
                "suggestions": []
            }

        
        intended_categories = (
            self.retrieval_engine.get_category_intent(user_question)
        )

        
        vague_phrases = [
            "tell me everything",
            "everything about the college",
            "i need some help",
            "help me",
            "explain that information",
            "tell me more",
            "give me information"
        ]

        normalized_question = user_question.lower().strip()

        if (
            not intended_categories
            or any(
                phrase in normalized_question
                for phrase in vague_phrases
            )
        ):

            return {
                "status": "clarification",
                "answer": self.clarification_message,
                "category": None,
                "similarity_score": 0.0,
                "matched_question": None,
                "suggestions": []
            }

        
        results = self.retrieval_engine.search(
            user_question,
            top_k=3
        )

        if not results:

            return {
                "status": "not_found",
                "answer": self.fallback_message,
                "category": None,
                "similarity_score": 0.0,
                "matched_question": None,
                "suggestions": []
            }

        best_result = results[0]

        best_record = best_result["record"]
        best_score = best_result["score"]
        
        if best_record["category"] not in intended_categories:

            return {
                "status": "not_found",
                "answer": self.fallback_message,
                "category": None,
                "similarity_score": round(best_score, 4),
                "matched_question": None,
                "suggestions": []
            }
        
        if best_score < self.threshold:

            return {
                "status": "not_found",
                "answer": self.fallback_message,
                "category": None,
                "similarity_score": round(best_score, 4),
                "matched_question": None,
                "suggestions": []
            }

        suggestions = []

        for result in results:

            record = result["record"]
           
            if record["category"] in intended_categories:

                suggestions.append({
                    "question": record["question"],
                    "category": record["category"],
                    "similarity_score": round(result["score"], 4)
                })

        return {
            "status": "success",
            "answer": best_record["answer"],
            "category": best_record["category"],
            "similarity_score": round(best_score, 4),
            "matched_question": best_record["question"],
            "suggestions": suggestions
        }


if __name__ == "__main__":

    chatbot = CollegeHelpdeskChatbot()

    print("=" * 60)
    print("       INTELLIGENT COLLEGE HELPDESK ASSISTANT")
    print("=" * 60)

    print("Ask your college-related questions.")
    print("Type 'exit' to stop the chatbot.")

    while True:

        user_question = input("\nYou: ").strip()

        if user_question.lower() in ["exit", "quit"]:

            print("\nChatbot: Thank you for using the College Helpdesk!")
            break

        response = chatbot.get_response(user_question)

        print("\nChatbot:")
        print(response["answer"])

        if response["status"] == "success":

            print("\nCategory:", response["category"])
            print("Similarity Score:", response["similarity_score"])
            print("Matched Question:", response["matched_question"])

            print("\nRelated Questions:")

            for index, suggestion in enumerate(
                response["suggestions"],
                start=1
            ):

                print(
                    f"{index}. {suggestion['question']} "
                    f"(Score: {suggestion['similarity_score']})"
                )

        elif response["status"] == "not_found":

            print(
                "\nBest Similarity Score:",
                response["similarity_score"]
            )


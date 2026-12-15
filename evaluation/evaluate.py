
import json
from pathlib import Path

import pandas as pd

from src.chatbot import CollegeHelpdeskChatbot

BASE_DIR = Path(__file__).resolve().parent.parent

TEST_FILE = BASE_DIR / "data" / "test_queries.json"

RESULTS_DIR = BASE_DIR / "evaluation" / "results"

RESULTS_FILE = RESULTS_DIR / "evaluation_results.csv"

THRESHOLD = 0.30

def load_test_queries():

    if not TEST_FILE.exists():
        raise FileNotFoundError(
            f"Test dataset not found: {TEST_FILE}"
        )

    with open(TEST_FILE, "r", encoding="utf-8") as file:
        test_queries = json.load(file)

    if not isinstance(test_queries, list):
        raise ValueError(
            "Test dataset must contain a list of test records."
        )

    if len(test_queries) < 30:
        raise ValueError(
            "The assignment requires at least 30 test queries."
        )

    required_fields = [
        "id",
        "query",
        "expected_category",
        "expected_supported",
        "query_type"
    ]

    seen_ids = set()

    for index, item in enumerate(test_queries):

        for field in required_fields:
            if field not in item:
                raise ValueError(
                    f"Missing field '{field}' in test record {index}."
                )

        if item["id"] in seen_ids:
            raise ValueError(
                f"Duplicate test ID: {item['id']}"
            )

        seen_ids.add(item["id"])

        if not isinstance(item["query"], str) or not item["query"].strip():
            raise ValueError(
                f"Invalid query in test record {index}."
            )

        if not isinstance(item["expected_supported"], bool):
            raise ValueError(
                f"expected_supported must be true or false in record {index}."
            )

        if item["expected_supported"] and not item["expected_category"]:
            raise ValueError(
                f"Supported test record {index} needs an expected category."
            )

        if not item["expected_supported"] and item["expected_category"] is not None:
            raise ValueError(
                f"Unsupported test record {index} should have a null category."
            )

    return test_queries

def evaluate_chatbot():

    test_queries = load_test_queries()

    chatbot = CollegeHelpdeskChatbot(
        threshold=THRESHOLD
    )

    results = []

    for test in test_queries:

        query = test["query"]

        expected_supported = test["expected_supported"]

        expected_category = test["expected_category"]

        response = chatbot.get_response(query)

        actual_supported = response["status"] == "success"

        actual_category = response["category"]
       
        decision_correct = (
            expected_supported == actual_supported
        )
        
        category_correct = (
            expected_supported
            and actual_supported
            and expected_category == actual_category
        )
       
        results.append({

            "test_id": test["id"],

            "query": query,

            "query_type": test["query_type"],

            "expected_supported": expected_supported,

            "actual_supported": actual_supported,

            "expected_category": expected_category,

            "actual_category": actual_category,

            "similarity_score": response["similarity_score"],

            "matched_question": response["matched_question"],

            "decision_correct": decision_correct,

            "category_correct": category_correct

        })
    
    results_df = pd.DataFrame(results)

    total_queries = len(results_df)

    supported_count = int(
        results_df["expected_supported"].sum()
    )

    unsupported_count = total_queries - supported_count

    decision_correct_count = int(
        results_df["decision_correct"].sum()
    )

    category_correct_count = int(
        results_df["category_correct"].sum()
    )

    decision_accuracy = (
        decision_correct_count / total_queries
    ) * 100

    category_accuracy = (
        category_correct_count / supported_count * 100
        if supported_count else 0
    )

    correct_rejections = int(
        (
            (~results_df["expected_supported"])
            & (~results_df["actual_supported"])
        ).sum()
    )

    false_acceptances = int(
        (
            (~results_df["expected_supported"])
            & results_df["actual_supported"]
        ).sum()
    )

    missed_supported = int(
        (
            results_df["expected_supported"]
            & (~results_df["actual_supported"])
        ).sum()
    )

    print("\n" + "=" * 60)

    print("INTELLIGENT COLLEGE HELPDESK - EVALUATION REPORT")

    print("=" * 60)

    print("\nThreshold:", THRESHOLD)

    print("Total test queries:", total_queries)

    print("Supported queries:", supported_count)

    print("Unsupported queries:", unsupported_count)

    print("\n--- Evaluation Metrics ---")

    print(
        "Decision Accuracy:",
        f"{decision_accuracy:.2f}%"
    )

    print(
        "Supported Category Accuracy:",
        f"{category_accuracy:.2f}%"
    )

    print("\n--- Classification Results ---")

    print(
        "Correct Decisions:",
        decision_correct_count
    )

    print(
        "Correctly Rejected Unsupported Queries:",
        correct_rejections
    )

    print(
        "Unsupported Queries Incorrectly Accepted:",
        false_acceptances
    )

    print(
        "Supported Queries Incorrectly Rejected:",
        missed_supported
    )
 
    print("\n--- Results by Query Type ---")

    type_summary = results_df.groupby("query_type").agg(
        total_queries=("test_id", "count"),
        correct_decisions=("decision_correct", "sum")
    )

    type_summary["accuracy_percentage"] = (
        type_summary["correct_decisions"]
        / type_summary["total_queries"]
    ) * 100

    print(type_summary.to_string())
   
    RESULTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    results_df.to_csv(
        RESULTS_FILE,
        index=False
    )

    print("\nDetailed results saved to:")

    print(RESULTS_FILE)
    
    incorrect_results = results_df[
        ~results_df["decision_correct"]
        | (
            results_df["expected_supported"]
            & ~results_df["category_correct"]
        )
    ]

    print("\n--- Questions Requiring Review ---")

    if incorrect_results.empty:

        print("No incorrect decisions or category predictions.")

    else:

        for _, row in incorrect_results.iterrows():

            print("\nQuestion:", row["query"])

            print("Query Type:", row["query_type"])

            print("Expected Category:", row["expected_category"])

            print("Actual Category:", row["actual_category"])

            print("Similarity Score:", row["similarity_score"])

            print("Matched Question:", row["matched_question"])

    print("\nEvaluation completed successfully!")

if __name__ == "__main__":

    evaluate_chatbot()

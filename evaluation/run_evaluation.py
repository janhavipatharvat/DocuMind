import json
from pathlib import Path

from src.rag_pipeline import create_vector_database
from src.embedding import model


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

PDF_PATH = PROJECT_ROOT / "data" / "uploaded_documents" / "think_python.pdf"
DATASET_PATH = PROJECT_ROOT / "evaluation" / "test_dataset.json"


# Evaluation settings
TOP_K = 10
SIMILARITY_THRESHOLD = 0.40


def load_dataset():

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def retrieve_pages(index, chunks, question):

    query_embedding = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores, results = index.search(
        query_embedding.astype("float32"),
        k=min(TOP_K, len(chunks))
    )

    retrieved_pages = []
    retrieved_scores = []

    for rank, chunk_index in enumerate(results[0]):

        if chunk_index < 0:
            continue

        score = float(scores[0][rank])

        if score < SIMILARITY_THRESHOLD:
            continue

        page = chunks[chunk_index]["page"]

        if page not in retrieved_pages:
            retrieved_pages.append(page)
            retrieved_scores.append(score)

    return retrieved_pages, retrieved_scores


def evaluate_question(question_data, index, chunks):

    question = question_data["question"]
    relevant_pages = set(question_data["relevant_pages"])
    answerable = question_data["answerable"]

    retrieved_pages, scores = retrieve_pages(
        index,
        chunks,
        question
    )

    retrieved_set = set(retrieved_pages)

    if answerable:

        relevant_retrieved = retrieved_set.intersection(relevant_pages)

        # Page-level precision with a fixed TOP_K denominator
        precision = len(relevant_retrieved) / TOP_K

        recall = (
            len(relevant_retrieved) / len(relevant_pages)
            if relevant_pages else 0
        )

        reciprocal_rank = 0

        for rank, page in enumerate(retrieved_pages, start=1):

            if page in relevant_pages:
                reciprocal_rank = 1 / rank
                break

        hit = 1 if relevant_retrieved else 0

        return {
            "id": question_data["id"],
            "question": question,
            "expected_pages": sorted(relevant_pages),
            "retrieved_pages": retrieved_pages,
            "similarity_scores": scores,
            "page_precision_at_k": precision,
            "recall": recall,
            "reciprocal_rank": reciprocal_rank,
            "hit": hit,
            "status": "PASS" if hit else "MISS"
        }

    else:

        false_positive = len(retrieved_pages) > 0

        return {
            "id": question_data["id"],
            "question": question,
            "expected_pages": [],
            "retrieved_pages": retrieved_pages,
            "similarity_scores": scores,
            "false_positive": false_positive,
            "status": (
                "FALSE POSITIVE"
                if false_positive
                else "CORRECT ABSTENTION"
            )
        }


def main():

    print("\n========== DOCUMIND EVALUATION ==========\n")

    if not PDF_PATH.exists():
        raise FileNotFoundError(f"PDF not found: {PDF_PATH}")

    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATASET_PATH}")

    dataset = load_dataset()

    print(f"Loaded {len(dataset)} evaluation questions.")

    print("\nBuilding vector database...")

    index, chunks = create_vector_database(str(PDF_PATH))

    print(f"Vector database ready. Total chunks: {len(chunks)}")

    results = []

    for question_data in dataset:

        result = evaluate_question(
            question_data,
            index,
            chunks
        )

        results.append(result)

        print(
            f"{result['id']} | {result['status']} | "
            f"Retrieved: {result['retrieved_pages']}"
        )

    # Separate answerable and unanswerable questions
    answerable_results = [
        result for result in results
        if "page_precision_at_k" in result
    ]

    unanswerable_results = [
        result for result in results
        if "false_positive" in result
    ]

    total = len(answerable_results)

    # Calculate evaluation metrics
    if total:

        avg_precision = sum(
            r["page_precision_at_k"] for r in answerable_results
        ) / total

        avg_recall = sum(
            r["recall"] for r in answerable_results
        ) / total

        mrr = sum(
            r["reciprocal_rank"] for r in answerable_results
        ) / total

        hit_rate = sum(
            r["hit"] for r in answerable_results
        ) / total

    else:

        avg_precision = 0
        avg_recall = 0
        mrr = 0
        hit_rate = 0

    # Calculate abstention results
    false_positives = sum(
        r["false_positive"] for r in unanswerable_results
    )

    correct_abstentions = (
        len(unanswerable_results) - false_positives
    )

    # Display evaluation summary
    print("\n========== EVALUATION SUMMARY ==========")

    print(f"Total questions: {len(results)}")
    print(f"Answerable questions: {total}")
    print(f"Unanswerable questions: {len(unanswerable_results)}")

    print(
        f"\nPage Precision@{TOP_K} (fixed denominator): "
        f"{avg_precision:.4f}"
    )

    print(f"Recall:      {avg_recall:.4f}")
    print(f"MRR:         {mrr:.4f}")
    print(f"Hit Rate:    {hit_rate:.4f}")

    print("\nUnanswerable question results:")

    print(f"Correct abstentions: {correct_abstentions}")
    print(f"False positives:     {false_positives}")

    # Save detailed evaluation results
    output_path = (
        PROJECT_ROOT / "evaluation" / "evaluation_results.json"
    )

    with open(output_path, "w", encoding="utf-8") as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"\nDetailed results saved to: {output_path}")


if __name__ == "__main__":
    main()
import requests


def generate_answer(context, question):

    prompt = f"""
    You are DocuMind, a document question-answering assistant.

    Answer the question using ONLY the information provided
    in the context.

    If the answer is not available in the context,
    say: "The information is not available in the document."

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5:3b",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]


if __name__ == "__main__":

    context = """
    Skills:
    Python, Java, C++.

    Projects:
    Driver Drowsiness Detection using Python,
    CNN, OpenCV and MediaPipe.
    """

    question = "Which programming languages are mentioned?"

    answer = generate_answer(context, question)

    print("\nQuestion:", question)
    print("\nDocuMind Answer:", answer)
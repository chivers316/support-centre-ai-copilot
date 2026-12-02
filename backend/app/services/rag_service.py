from app.services.vector_store import collection

from openai import OpenAI
from dotenv import load_dotenv

import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

NOT_FOUND_ANSWER = "I could not find that information in the uploaded documents."


class EmptyAnswerError(RuntimeError):
    pass


def _is_not_found_answer(answer: str) -> bool:
    normalized_answer = " ".join(answer.casefold().split())
    return any(
        phrase in normalized_answer
        for phrase in (
            "i could not find that information",
            "i couldn't find that information",
            "i cannot find that information",
            "i don't have enough information",
            "not enough information in the provided context"
        )
    )


def retrieve_context(
    question: str,
    selected_documents: list[str] | None = None
):
    
    results = collection.query(
        query_texts=[question],
        n_results=10
    )

    documents_found = results["documents"][0]
    metadatas = results["metadatas"][0]

    print("DOCUMENTS FOUND:")
    print(documents_found)

    print("SELECTED DOCUMENTS:")
    print(selected_documents)

    print("METADATAS FOUND:")
    print(metadatas)

    filtered_documents = []
    filtered_metadatas = []

    if selected_documents is not None:

        for doc, metadata in zip(
            documents_found,
            metadatas
        ):

            if (
                metadata and
                metadata.get("source") in selected_documents
            ):
                filtered_documents.append(doc)
                filtered_metadatas.append(metadata)

        documents_found = filtered_documents
        metadatas = filtered_metadatas

    source = None

    if metadatas:
        first_metadata = metadatas[0]

        if (
            first_metadata and
            "source" in first_metadata
        ):
            source = first_metadata["source"]

    return {
        "context": "\n\n".join(documents_found),
        "source": source
    }


def generate_answer(
    question: str,
    documents: list[str] | None = None,
    history: list[dict[str, str]] | None = None
):
    history = history or []

    history_text = ""

    for message in history[-6:]:

        history_text += (
            f"{message['role']}: "
            f"{message['content']}\n"
        )

    previous_user_question = next(
        (
            message["content"]
            for message in reversed(history)
            if message.get("role") == "user" and message.get("content")
        ),
        None
    )
    retrieval_question = (
        f"{previous_user_question}\n{question}"
        if previous_user_question
        else question
    )
    result = retrieve_context(retrieval_question, documents)

    context = result["context"]
    source = result["source"]

    if not context.strip() and not history_text.strip():
        return {
            "answer": NOT_FOUND_ANSWER,
            "source": None
        }

    prompt = f"""
You are a support centre AI assistant.

Use both the supplied context and the conversation history. If the context is
empty, answer only when the conversation history directly supports the answer.

Answer the user's question in a complete sentence.

If the answer cannot be found in the context or conversation history, respond
exactly with:

{NOT_FOUND_ANSWER}

Conversation History:

{history_text}

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    answer = response.choices[0].message.content

    if not answer or not answer.strip():
        raise EmptyAnswerError("The answer provider returned an empty response.")

    return {
        "answer": answer,
        "source": None if answer and _is_not_found_answer(answer) else source
    }
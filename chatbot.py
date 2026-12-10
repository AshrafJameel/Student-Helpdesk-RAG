import os
from groq import Groq
from dotenv import load_dotenv

from retrieval import retrieve_information

# Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

# Initialize Groq client
client = Groq(api_key=api_key)


def generate_answer(question):

    # Retrieve relevant information
    results = retrieve_information(question)

    # Check whether relevant information exists
    if not results:
        return "I could not find this information in the provided dataset."

    # Prepare context
    context = "\n".join(
        result["content"] for result in results
    )

    prompt = f"""
You are an intelligent Student Helpdesk Assistant.

Answer the user's question using ONLY the information
provided in the context.

Rules:
1. Do not use outside knowledge.
2. Do not invent information.
3. Give clear and simple answers.
4. If the answer is unavailable, say:
I could not find this information in the provided dataset.

Context:
{context}

Question:
{question}

Answer:
"""

    # Generate AI response
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content


if __name__ == "__main__":

    print("\nSTUDENT HELPDESK AI CHATBOT")
    print("---------------------------")

    while True:

        question = input("\nAsk your question (type exit to stop): ")

        if question.lower() == "exit":
            print("Thank you for using Student Helpdesk!")
            break

        answer = generate_answer(question)

        print("\nChatbot:", answer)
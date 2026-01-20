import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Load setup guide
with open("data/setup_guide.txt", "r", encoding="utf-8") as file:
    knowledge = file.read()

print("Software Setup Chatbot (Groq AI)")
print("Type 'exit' to quit\n")

while True:
    user_question = input("You: ")

    if user_question.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant that guides beginners through software setup and usage. Answer ONLY the user's question. Do NOT summarize unrelated tools or topics unless explicitly asked. Be concise when the user asks to shorten."
            },
            {
                "role": "user",
                "content": f"Use the following setup guide to answer the question:\n\n{knowledge}\n\nQuestion: {user_question}"
            }
        ]
    )

    print("Chatbot:", response.choices[0].message.content)

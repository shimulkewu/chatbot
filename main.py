from library import data_library

print("Chatbot started. Type 'exit' to stop.")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        break

    answer = data_library.get_answer(question)

    if answer:
        print("Bot:", answer)
    else:
        print("Bot: I don't know the answer.")
        new_answer = input("Teach me: ")
        data_library.add_knowledge(question, new_answer)
        print("Bot: Thanks! I learned something new.")
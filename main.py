print("🤖 NIKHIL AI CHAT")
print("Welcome Nikhil!")

while True:
    message = input("You: ")

    if message.lower() == "exit":
        print("AI: Bye!")
        break

    elif message.lower() == "hello":
        print("AI: Hello Nikhil!")

    else:
        print("AI: I received:", message)

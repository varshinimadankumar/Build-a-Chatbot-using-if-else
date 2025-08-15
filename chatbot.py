# Simple Rule-Based Chatbot

print("Chatbot: Hi! I'm your friendly chatbot. Type 'bye' to end the chat.")

while True:
    user_input = input("You: ").lower()  # convert input to lowercase for easier matching

    if "hello" in user_input or "hi" in user_input:
        print("Chatbot: Hello there! How can I help you today?")
    
    elif "how are you" in user_input:
        print("Chatbot: I'm just a bunch of code, but I'm feeling chatty!")
    
    elif "your name" in user_input:
        print("Chatbot: I'm a simple Python chatbot. You can call me PyBot.")
    
    elif "weather" in user_input:
        print("Chatbot: I can’t check live weather yet, but it’s always sunny in my code world!")
    
    elif "bye" in user_input or "exit" in user_input:
        print("Chatbot: Goodbye! Have a great day!")
        break
    
    else:
        print("Chatbot: Hmm... I’m not sure how to respond to that.")

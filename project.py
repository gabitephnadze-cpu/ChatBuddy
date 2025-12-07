from difflib import SequenceMatcher
from datetime import datetime

predefined_inputs_to_responeses = {
    "what's your name": "I'm ChatBuddy, your virtual assistant.",
    "how old are you": "I'm ageless! But I was coded quite recently.",
    "what can you do": "I can chat with you and tell you the time!",
    "tell me the time": "GET_TIME",
    "who created you": "A Python programmer brought me to life.",
    "goodbye": "See you later, Take care!",
    "thank you": "You're welcome!",
    "what's the weather like": "I'm not sure, but it's always sunny in my world"
}

print("Hi! I'm ChatBuddy. Ask me anything or type 'quit' to leave.")

while True:
    user_message = input('You: ')
    if user_message.lower() in ('quit', 'exit'):
        print('ChatBuddy: Bye')
        break

    best_match_response = "Sorry, I did not understand that question."
    best_match_score = 0.0

    for known_input in predefined_inputs_to_responeses:
        similarity_score = SequenceMatcher(
            a=user_message.lower(), 
            b=known_input.lower()
        ).ratio()
        
        if similarity_score > best_match_score:
            best_match_score = similarity_score
            best_match_response = predefined_inputs_to_responeses[known_input]

    if best_match_response == "GET_TIME":
        best_match_response = f"The current time is: {datetime.now():%H:%M}"

    if best_match_score < best_match_score:
        best_match_response = "Sorry, I did not understand that question."

    print(f'ChatBuddy: {best_match_response} (similarity: {best_match_score:.2%})')

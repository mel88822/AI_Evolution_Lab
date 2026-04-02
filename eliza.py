from nltk.chat.util import Chat, reflections
import nltk

pairs = [
    [
        r"I am (.*)",
        ["Why are you %1?", "How lomg ahave you been %1?"]
    ],
    [
        r"(.*) mother (.*)",
        ["Tell me more about your mother.", "How is your relationship with her?"]
    ],
    [
        r"I feel (.*)",
        ["Do you often feel %1?", "Why do you feel that way?"]
    ],
    [
        r"Hello|Hi|Hey",
        ["Hello! How can I help you today?"]
    ],
    [
        r"I need (.*)",
        ["Why do you need %1?", "Would it help you if you got %1?"]
    ],
    [
        r"I quit",
        ["Goodbye! Stay safe.", "See you later! Let me know if you  need anything else."]
    ],
]
 #We created the chatbot using my custom rules
eliza_chatbot = Chat(pairs, reflections)

def get_eliza_response(user_input: str) -> str:
    return eliza_chatbot.respond(user_input)

if __name__ == "__main__":
    print("ELIZA Chatbot (Customized)")
    print("Type 'quit' to stop.")
    eliza_chatbot.converse()     

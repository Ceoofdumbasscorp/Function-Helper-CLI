from dotenv import load_dotenv

load_dotenv()

from anthropic import Anthropic

client = Anthropic()

model = "claude-haiku-4-5"


from colorama import Fore
import pyfiglet


def add_messages(messages, text):
    user_message = {"role" : "user", "content" : text}
    messages.append(user_message)

def claude_messages(messages, text):
    assistant_message = {"role" : "assistant", "content" : text}
    messages.append (assistant_message)

def chat(messages, system = None, temperature = 1.0, stop_sequences = None):
    params = {
        "model" : model,
        "max_tokens" : 2000,
        "messages" : messages,
        "temperature" : temperature
    }
    
    if system:
        params["system"] = system
    
    with client.messages.stream(**params) as stream:
        full_text = ""

        for text in stream.text_stream:
            print(text, end="", flush=True)
            full_text += text

    return full_text


print(Fore.RED + pyfiglet.figlet_format("CO-RESOLVE"))

messages = []

while True:
    userInput = input("\n> ")
    userInput = userInput.upper()
    if userInput == "EXIT":
        break

    add_messages(messages, userInput)
    answer = chat(messages, system="You ONLY respond with Python code. Always return a working function. No explanations, no markdown titles.", stop_sequences=["```"])
    claude_messages(messages, answer.strip())
    







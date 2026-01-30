import tkinter as tk
import re

def get_response(user_input):
    user_input = user_input.lower().strip()

    if re.search(r"\b(hi|hello|hey)\b", user_input):
        return "Hello! How can I help you?"

    elif re.search(r"\b(name|who are you)\b", user_input):
        return "I am a simple rule-based chatbot."

    elif re.search(r"\b(help|support)\b", user_input):
        return "You can greet me, ask my name, or type bye."
    
    elif re.search(r"\b(functions|uses)\b", user_input):
        return "I can give replies to some basic questions"

    elif re.search(r"\b(bye|exit|quit)\b", user_input):
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I did not understand that."

def send_message():
    user_text = entry.get()
    if not user_text.strip():
        return

    chat_area.insert(tk.END, "You: " + user_text + "\n")
    response = get_response(user_text)
    chat_area.insert(tk.END, "Bot: " + response + "\n\n")

    entry.delete(0, tk.END)
    chat_area.see(tk.END)

root = tk.Tk()
root.title("Rule-Based Chatbot")
root.geometry("400x450")

chat_area = tk.Text(root, height=20, width=48)
chat_area.pack(padx=10, pady=10)
chat_area.config(state=tk.NORMAL)

entry = tk.Entry(root, width=35)
entry.pack(side=tk.LEFT, padx=10, pady=5)

send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack(side=tk.RIGHT, padx=10, pady=5)

root.mainloop()

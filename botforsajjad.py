import tkinter as tk
from tkinter.scrolledtext import ScrolledText
import random
from datetime import datetime

# ==========================
# Questions & Answers
# ==========================

qa_pairs = {
    "what is your name": "My name is Sajjad Hussain.",
    "who are you": "I am a chatbot developed for Sajjad Hussain.",
    "what do you do": "Sajjad Hussain is a businessman from Muzaffargarh.",
    "where are you located": "We are located in Muzaffargarh, Punjab, Pakistan.",
    "contact number": "You can contact us at 03057680220.",
    "phone number": "Our contact number is 03057680220.",
    "what products do you sell": "We deal in different business products and services.",
    "delivery available": "Yes, delivery service is available.",
    "price": "Please tell me the product name for pricing information.",
    "hello": "Hello! How can I help you today?",
    "hi": "Hi! Welcome to Sajjad Hussain Business Chatbot.",
    "good morning": "Good Morning! Have a great day.",
    "good evening": "Good Evening! How may I help you?",
    "thank you": "You're welcome!",
    "bye": "Goodbye! Have a nice day."
}

# ==========================
# Default Responses
# ==========================

default_responses = [
    "Sorry, I don't understand your question.",
    "Please contact us at 03057680220 for more information.",
    "Can you ask your question in another way?",
    "I could not find an answer to that question."
]

# ==========================
# Response Function
# ==========================

def get_response(user_input):

    user_input = user_input.strip().lower()

    # Date and Time
    if "time" in user_input:
        return "Current Time: " + datetime.now().strftime("%I:%M:%S %p")

    if "date" in user_input:
        return "Today's Date: " + datetime.now().strftime("%d-%m-%Y")

    # Direct or Partial Match
    for key, value in qa_pairs.items():
        if key in user_input or user_input in key:
            return value

    # Keyword Matching
    if any(word in user_input for word in ["name", "naam"]):
        return qa_pairs["what is your name"]

    if any(word in user_input for word in ["contact", "number", "phone"]):
        return qa_pairs["contact number"]

    if any(word in user_input for word in ["location", "address", "where"]):
        return qa_pairs["where are you located"]

    if any(word in user_input for word in ["product", "products"]):
        return qa_pairs["what products do you sell"]

    # Default Response
    return random.choice(default_responses)

# ==========================
# Send Message Function
# ==========================

def send_message():

    user_text = entry.get()

    if user_text == "":
        return

    chat_area.insert(tk.END, "You: " + user_text + "\n", "user")

    response = get_response(user_text)

    chat_area.insert(tk.END, "Bot: " + response + "\n\n", "bot")

    entry.delete(0, tk.END)

    chat_area.see(tk.END)

# ==========================
# Clear Chat Function
# ==========================

def clear_chat():
    chat_area.delete(1.0, tk.END)

# ==========================
# GUI Window
# ==========================

root = tk.Tk()
root.title("Sajjad Hussain Chatbot")
root.geometry("700x600")
root.configure(bg="#1e1e1e")

# ==========================
# Welcome Message
# ==========================

welcome = """
Welcome to Sajjad Hussain Business Chatbot

Businessman: Sajjad Hussain
Location: Muzaffargarh, Punjab, Pakistan
Contact: 03057680220

Ask me anything about the business.
"""

# ==========================
# Chat Area
# ==========================

chat_area = ScrolledText(
    root,
    wrap=tk.WORD,
    bg="#252526",
    fg="white",
    font=("Arial", 11)
)

chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

chat_area.tag_config("user", foreground="lightgreen")
chat_area.tag_config("bot", foreground="cyan")

chat_area.insert(tk.END, welcome + "\n\n")

# ==========================
# Input Frame
# ==========================

frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(fill=tk.X, padx=10, pady=5)

entry = tk.Entry(frame, font=("Arial", 12))
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))

entry.bind("<Return>", lambda event: send_message())

# ==========================
# Buttons
# ==========================

send_btn = tk.Button(
    frame,
    text="Send",
    command=send_message,
    bg="green",
    fg="white"
)
send_btn.pack(side=tk.LEFT)

clear_btn = tk.Button(
    root,
    text="Clear Chat",
    command=clear_chat,
    bg="red",
    fg="white"
)
clear_btn.pack(pady=5)

# ==========================
# Run Application
# ==========================

root.mainloop()

# 🐯 Tiger Assistant - Rule-Based AI Chatbot

## 📌 Project Overview

Tiger Assistant is a simple **Rule-Based AI Chatbot** built using **Python** and **Streamlit**.

The idea of the project is to create a chatbot that responds to predefined user inputs using clear programming logic.  
This project does **not** use any external API, machine learning model, or LLM like ChatGPT.  
Instead, it depends on **control flow**, **dictionary-based responses**, and **input sanitization**.

---

## 🎯 Project Requirement

The required task was to build **Project 1: Rule-Based AI Chatbot**.

The chatbot should:

- Respond to predefined user inputs.
- Handle greetings and exit commands.
- Use rule-based logic for responses.
- Run as a continuous interaction system.
- Apply basic AI concepts such as input, processing, and output.
- Provide a fallback response when the chatbot does not understand the user input.

---

## 🧠 What I Learned

Through this project, I learned:

- How rule-based AI systems work.
- The difference between deterministic systems and probabilistic AI systems.
- How to clean user input using `.lower().strip()`.
- How to use dictionaries as a knowledge base.
- How to match user words with predefined responses.
- How to use fallback responses for unknown inputs.
- How to manage chat history using `st.session_state`.
- How to build a simple web chatbot interface using Streamlit.
- How to handle exit commands such as `exit`, `quit`, and `bye`.

---

## 🛠️ Technologies Used

- **Python**
- **Streamlit**
- **Random module**
- **Datetime module**
- **Dictionary-based rule logic**
- **Session State**

---

## ⚙️ Main Features

- Simple ChatGPT-like interface.
- Predefined responses.
- Random response selection.
- Chat history display.
- Message timestamps.
- Clear chat button.
- Exit commands.
- No external API.
- No external LLM.
- Fully rule-based logic.

---

## 📂 Project Files

```text
chat_app.py
README.md
```

---

## ▶️ How to Run the Project

### 1. Install Streamlit

```bash
pip install streamlit
```

### 2. Open the project folder

```bash
cd path/to/your/project
```

### 3. Run the app

```bash
streamlit run chat_app.py
```

After running the command, the chatbot will open in the browser.

---

## 💬 Example Inputs

You can try these messages:

```text
hi
hello
how are you
what is your name
python
streamlit
ai
api
llm
help
project
bye
exit
quit
```

---

## 🧩 How the Chatbot Works

1. The user enters a message.
2. The input is cleaned using:

```python
clean_message = user_message.lower().strip()
```

3. The message is split into words.
4. Each word is checked inside the `responses` dictionary.
5. If a matching word is found, the chatbot returns a predefined response.
6. If no match is found, the chatbot returns a fallback message.
7. If the user types `exit`, `quit`, or `bye`, the chat ends.

---

## 🧪 Example Code Logic

```python
def reply(user_message):
    clean_message = user_message.lower().strip()
    words = clean_message.split()

    for word in words:
        if word in responses:
            return random.choice(responses[word])

    return "Sorry, I don't understand that yet. Try typing 'help'."
```

---

## ✅ Conclusion

This project helped me understand the foundation of AI chatbot systems.  
Before using advanced AI models, it is important to understand how basic rule-based systems work.

Tiger Assistant is a simple but useful chatbot that demonstrates:

- input handling,
- rule-based decision making,
- dictionary lookup,
- fallback responses,
- and Streamlit web app development.


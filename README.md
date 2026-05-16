# Stateful Chatbot with Chat Trimming

A conversational chatbot built with LangChain and Groq (LLaMA 3.1) that maintains message history and automatically trims old messages to stay within token limits. Features a Streamlit web UI.

---

## Features

- Maintains full conversation history across turns
- Automatically trims oldest messages when token limit is exceeded
- Always preserves the system prompt after trimming
- Clean Streamlit chat interface
- Concise responses (max 3 lines)

---

## Project Structure

```
├── app.py          # Main Streamlit chatbot application
├── chatbot.ipynb   # Jupyter notebook version for experimentation
├── .env            # API keys (not committed to git)
└── README.md
```

---

## Setup

### 1. Clone the repository
```bash
git clone <https://github.com/Tushar-git081/Stateful-Chatbot-with-chat-trimming-using-Langchain-Groq>
cd <Stateful-Chatbot-with-chat-trimming-using-Langchain-Groq>
```

### 2. Install dependencies
```bash
pip install langchain langchain-groq streamlit python-dotenv
```

### 3. Configure API key
Create a `.env` file in the root directory:
```
GROQ_API_KEY=your_groq_api_key_here
```
Get your free API key at [console.groq.com](https://console.groq.com)

### 4. Run the app
```bash
streamlit run app.py
```

---

## How It Works

### Message History
Every user message and AI reply is stored in `st.session_state.history`, which persists across Streamlit reruns.

### Chat Trimming
Before each API call, `trim_messages` drops the oldest messages to keep the total under **1000 tokens**, while always keeping the system prompt intact.

```python
trimmed = trim_messages(
    st.session_state.history,
    max_tokens=1000,
    strategy="last",
    token_counter=llm,
    include_system=True,
)
```

### Flow
```
User Input → Append to history → Trim → Send trimmed to API → Append reply → Display
```

---

## Requirements

- Python 3.8+
- Groq API key
- Internet connection

---

## Dependencies

```
langchain
langchain-groq
streamlit
python-dotenv
```

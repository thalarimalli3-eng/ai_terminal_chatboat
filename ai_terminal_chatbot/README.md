# AI Terminal Chatbot

A multi-turn REPL chatbot in the terminal using the OpenAI API.
Streaming responses, conversation memory, and slash commands included.

---

## Setup (3 steps)

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Add your API key
```bash
cp .env.example .env
# Open .env and paste your OpenAI API key
```
Get your key at: https://platform.openai.com/api-keys

### 3. Run the chatbot
```bash
python chatbot.py
```

---

## Commands

| Command     | What it does                        |
|-------------|-------------------------------------|
| `/help`     | Show all commands                   |
| `/clear`    | Wipe conversation history           |
| `/history`  | Preview the conversation so far     |
| `/system`   | Change the AI's system prompt       |
| `/exit`     | Quit                                |

---

## What you learn from this project

- **OpenAI SDK** — how to make API calls with the Python client
- **Streaming** — printing tokens as they arrive with `stream=True`
- **Chat history** — storing `{"role": ..., "content": ...}` dicts in a list
- **`.env` secrets** — keeping API keys out of your code with `python-dotenv`
- **REPL loop** — building an interactive read-eval-print loop in Python
- **Token management** — trimming history to avoid hitting context limits

---

## Project structure

```
ai_terminal_chatbot/
├── chatbot.py          # Main chatbot application
├── requirements.txt    # Python dependencies
├── .env.example        # Template for your API key
├── .env                # Your actual API key (git-ignored)
├── .gitignore
└── README.md
```

---

## Extending this project

Once comfortable, try these upgrades:

1. **Save chat logs** — write conversation history to a JSON file
2. **Switch models** — add a `/model` command to swap between gpt-3.5-turbo and gpt-4o
3. **Personas** — let the user pick a personality at startup (teacher, chef, coder...)
4. **Token counter** — show token usage after each response using `tiktoken`
5. **Color themes** — let user pick terminal color scheme

# openai_integrated_chatbot 🤖✨

A lightweight, web-based chatbot built with **HTML + CSS + JavaScript** on the frontend and **Flask** on the backend.  
It accepts user messages in the browser, sends them to the backend, and the backend forwards the prompt to the **OpenAI API** to return a response.

---

## How it works (high level)

1. User types a message in the web UI
2. Frontend sends a `POST` request to Flask at:
   - **`/get_response`**
3. Flask reads the message, calls the OpenAI API, and returns the assistant response as JSON
4. The UI renders the response in the chat window

---

## Requirements

- Python 3.x
- `pip`
- An OpenAI API key

---

## Setup

### 1) Clone the repo
```bash
git clone https://github.com/KwasiKodie/chatbots.git
cd openai_integrated_chatbot

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

### 3) Set your API key (required)

Export the environment variable:

```bash
export OPENAI_API_KEY="YOUR_KEY_HERE"
```

> Keep your key private. Do not hardcode it in your frontend or commit it to GitHub.

---

## Run the app

```bash
python app.py
```

Flask runs on the default port:

* **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

Open it in your browser and start chatting.

---

## API Endpoint

### `POST /get_response`

**Purpose:** sends the user message to the backend and returns the assistant response.

* Request: JSON payload containing the user message
* Response: JSON payload containing the assistant reply

---

## Project notes

* Uses Flask’s default development server on port **5000**
* No extra setup required beyond setting `OPENAI_API_KEY` and installing dependencies

---

## Ideas to extend (optional)

* Add chat history persistence (session storage or database)
* Add typing indicator + streaming responses
* Add rate-limiting + input validation for better robustness
* Add themes (dark/light) and improved UI states (loading/error)

---

## License

Add a license if you plan to share or reuse this project publicly.

```
::contentReference[oaicite:0]{index=0}
```

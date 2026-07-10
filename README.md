# Avatar Persona Lab 🤖

Avatar Persona Lab is a small Python project that explores how generative AI can act as the "brain" behind a digital human or AI avatar.

Instead of only returning a normal chatbot reply, the assistant also returns avatar-ready behavior cues:

- Emotion
- Facial expression
- Gesture
- Tone

The idea is simple: if a digital human needs to speak, smile, gesture, or respond naturally, there should be an AI layer behind it that understands both the user message and the avatar's personality.

---

## Why I Built This

I built this project because I am genuinely interested in AI avatars, digital humans, and generative AI systems that feel more interactive than a normal chatbot.

While researching digital human and AI avatar companies, I became interested in how an AI assistant could support a virtual character experience. I wanted to create a small but practical project that shows this idea clearly.

This is not a 3D avatar renderer.  
It is the backend intelligence layer that could support one.

The project focuses on:

- Persona-based AI responses
- Avatar behavior cues
- A small domain knowledge base
- Safe handling of real-time information
- A clean API and demo UI

---

## What It Does

Ava is a simple AI avatar assistant.

When the user sends a message, Ava returns a natural response plus structured cues that a future avatar system could use for animation or expression.

Example response:

```json
{
  "reply": "Mimic Productions is a digital human and AI avatar production studio...",
  "emotion": "helpful",
  "expression": "friendly smile",
  "gesture": "open palm gesture",
  "tone": "professional and informative"
}
```

This makes the project more than a basic chatbot. It is designed around the kind of interaction needed for digital humans and virtual characters.

---

## Demo Screenshots

### Streamlit Chat UI

![Streamlit Demo](screenshots/streamlit-demo.png)

### Additional Demo Screens

![Streamlit Demo 2](screenshots/streamlit-demo2.png)

![Streamlit Demo 3](screenshots/streamlit-demo3.png)

---

## Features

- Gemini API integration
- Persona-based AI avatar responses
- Emotion, expression, gesture, and tone cues
- Local knowledge base for controlled company/domain information
- Basic conversation memory
- Hallucination guard for live/current data
- Terminal chat interface
- FastAPI backend
- Streamlit demo UI

---

## Responsible AI Approach

One thing I intentionally added is a simple hallucination guard.

If the user asks for live information such as current time, weather, latest news, or real-time company updates, Ava does not pretend to know it.

Instead, she clearly explains that this demo is not connected to live internet or real-time APIs.

I added this because I think an AI assistant should be useful, but also honest about its limits.

---

## Tech Stack

- Python
- Gemini API
- FastAPI
- Streamlit
- Pydantic
- python-dotenv
- Uvicorn

---

## Project Structure

```text
avatar-persona-lab/
├── api.py
├── avatar_engine.py
├── knowledge_base.py
├── main.py
├── streamlit_app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── screenshots/
└── README.md
```

---

## How To Run Locally

Clone the repository:

```bash
git clone https://github.com/faiqaiqbal-cpp/avatar-persona-lab.git
cd avatar-persona-lab
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```bash
copy .env.example .env
```

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

---

## Run Terminal Version

```bash
python main.py
```

---

## Run FastAPI Backend

```bash
uvicorn api:app --reload
```

Then open:

```text
http://127.0.0.1:8000/docs
```

---

## Run Streamlit UI

```bash
streamlit run streamlit_app.py
```

Then open:

```text
http://localhost:8501
```

---

## What I Learned

While building this project, I practiced:

- Connecting a Python app with a generative AI API
- Designing structured AI responses with Pydantic
- Building a simple backend using FastAPI
- Creating a user-friendly demo with Streamlit
- Handling API keys safely with environment variables
- Thinking about hallucination prevention and responsible AI behavior

---

## Future Improvements

If I continue improving this project, I would like to add:

- Real RAG-based document retrieval
- Database-backed conversation history
- User-created avatar personas
- Authentication for API usage
- Deployment for public demo access
- Integration with a 3D avatar or animation system
- Voice input/output for a more natural avatar experience

---

## Note

This is a focused learning project built to explore AI avatar interaction systems. It is intentionally small, but structured in a way that can be extended into a more complete digital human assistant backend.

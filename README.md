# Avatar Persona Lab

Avatar Persona Lab is a small Python-based AI avatar demo that acts like the "brain" behind a digital human interface.

It generates natural AI responses along with avatar behavior cues such as emotion, facial expression, gesture, and tone.

## Why I Built This

This project was built as a focused AI internship portfolio project to explore how generative AI can support digital humans, AI avatars, and interactive virtual character experiences.

The goal is not to render a 3D avatar, but to create the backend logic that could power one.

## Features

- Gemini API integration
- Persona-based AI avatar responses
- Emotion, expression, gesture, and tone cues
- Local company/domain knowledge base
- Basic conversation memory
- Hallucination guard for live/current data
- Terminal chat interface
- FastAPI backend
- Streamlit demo UI

## Tech Stack

- Python
- Gemini API
- FastAPI
- Streamlit
- Pydantic
- python-dotenv
- Uvicorn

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
└── README.md
```

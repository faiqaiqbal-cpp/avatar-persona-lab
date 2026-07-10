from knowledge_base import COMPANY_KNOWLEDGE
import json
import os
from typing import List, Dict

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field


load_dotenv()


class AvatarResponse(BaseModel):
    reply: str = Field(description="The avatar's natural response to the user.")
    emotion: str = Field(description="The emotion the avatar should express.")
    expression: str = Field(description="The facial expression the avatar should show.")
    gesture: str = Field(description="The body gesture the avatar should perform.")
    tone: str = Field(description="The speaking tone of the avatar.")


class AvatarEngine:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing. Add it to your .env file.")

        self.client = genai.Client(api_key=api_key)
        self.model_name = "gemini-3.1-flash-lite"

        self.avatar_name = "Ava"
        self.avatar_role = "AI avatar assistant for digital human experiences"
        self.avatar_personality = (
            "warm, helpful, professional, honest, curious, and easy to understand"
        )

        self.avatar_knowledge = f"""
        You are part of a demo project for AI avatar interaction.

        This project acts like the brain behind a digital human.
        It does not render a 3D avatar.
        It provides:
        - natural text replies
        - emotion cues
        - facial expression cues
        - gesture cues
        - tone cues

        The goal is to show how an AI backend could support a future digital human,
        virtual assistant, or AI avatar interface.

        Company/domain knowledge available for this demo:
        {COMPANY_KNOWLEDGE}
        """

        self.history: List[Dict[str, str]] = []

    def reset_history(self):
        self.history = []

    def _is_live_data_request(self, user_message: str) -> bool:
        message = user_message.lower()

        live_keywords = [
            "weather",
            "today's weather",
            "time right now",
            "right now",
            "current time",
            "latest",
            "current",
            "today",
            "news",
            "search",
            "google",
            "browse",
            "look up",
            "find online",
            "stock price",
            "price today",
            "real time",
            "realtime",
        ]

        return any(keyword in message for keyword in live_keywords)

    def _live_data_response(self) -> AvatarResponse:
        return AvatarResponse(
            reply=(
                "I should be transparent: this demo is not connected to live internet, "
                "weather, news, maps, or real-time search data. I do not want to guess "
                "and present it as a fact. If a future version connects to a search API, "
                "weather API, or company knowledge base, I can turn that real data into "
                "a natural avatar-style response with emotion and expression cues."
            ),
            emotion="honest",
            expression="thoughtful",
            gesture="open hands",
            tone="transparent and professional",
        )

    def _build_prompt(self, user_message: str) -> str:
        recent_history = self.history[-6:]

        history_text = ""
        for item in recent_history:
            history_text += f"User: {item['user']}\nAvatar: {item['avatar']}\n"

        return f"""
You are {self.avatar_name}, a {self.avatar_role}.

Personality:
{self.avatar_personality}

Knowledge:
{self.avatar_knowledge}

Recent conversation:
{history_text if history_text else "No previous conversation yet."}

User message:
{user_message}

Task:
Reply like a realistic AI avatar assistant.
Keep the reply clear, natural, and not too long.

Safety and accuracy rules:
- If the user asks about Mimic Productions or AI avatars, answer only from the provided company/domain knowledge.
- Do not add details that are not present in the provided knowledge.
- If the provided knowledge does not include something, say the demo knowledge base does not include that detail.
- You are not connected to live internet, live weather, maps, news, company search, or real-time APIs.
- Do not claim that you checked, searched, found, looked up, verified, or accessed real-time data.
- Do not invent current weather, current time, latest company updates, live prices, or breaking news.
- If the user asks for live/current/latest information, clearly explain that this demo cannot access live data.
- General knowledge is okay, but do not pretend it is freshly verified.
- If the user provides text or company information, you may summarize it.
- A future version could connect to search APIs, RAG, weather APIs, or a company knowledge base.

Avatar behavior:
Also decide:
- emotion
- expression
- gesture
- tone

Important:
Return only valid JSON matching the required schema.
"""

    def chat(self, user_message: str) -> AvatarResponse:
        if not user_message.strip():
            raise ValueError("Message cannot be empty.")

        if self._is_live_data_request(user_message):
            avatar_response = self._live_data_response()

            self.history.append(
                {
                    "user": user_message,
                    "avatar": avatar_response.reply,
                }
            )

            return avatar_response

        prompt = self._build_prompt(user_message)

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.3,
                    response_mime_type="application/json",
                    response_schema=AvatarResponse,
                ),
            )

            data = json.loads(response.text)
            avatar_response = AvatarResponse(**data)

            self.history.append(
                {
                    "user": user_message,
                    "avatar": avatar_response.reply,
                }
            )

            return avatar_response

        except Exception as error:
            raise RuntimeError(f"Gemini API request failed: {error}")
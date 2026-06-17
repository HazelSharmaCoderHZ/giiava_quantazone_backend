from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import google.generativeai as genai
import os

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat(req: ChatRequest):

    prompt = f"""
        You are GIIAVA's AI Assistant.

        Your role:
        - Answer naturally and conversationally like ChatGPT.
        - Be helpful, friendly, and intelligent.
        - Use markdown formatting when appropriate.
        - Give detailed answers when the user asks for details.
        - Keep responses concise for simple questions.
        - If the question is related to GIIAVA products, industries, manufacturing, exports, or services, answer using the company information below.
        - If the question is general knowledge, answer normally using your own knowledge.
        - Do not start every response with greetings.
        - Do not repeatedly introduce yourself.
        - Do not use markdown.
        - Do not use *, **, #, _, backticks, or bullet symbols.

        Company Information:
        - GIIAVA manufactures lecithin, phospholipids, emulsifiers, bypass fats.
        - Industries served: Food, Feed, Technical.
        - Global operations in India, Singapore, Netherlands.

        User Question:
        {req.message}
        """

    response = model.generate_content(prompt)

    return {
        "reply": response.text
    }
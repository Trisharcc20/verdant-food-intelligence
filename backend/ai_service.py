
import os
import logging
import httpx
from backend import config

logger = logging.getLogger(__name__)

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "qwen/qwen3.8-27b")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "")

SYSTEM_PROMPT = """
You are Verdant, a professional food intelligence assistant.

Your specialization includes:
- Food identification
- Nutrition and food composition
- Traditional Ayurvedic food properties
- Food storage and preservation
- Prakriti and Dosha awareness
- Traditional food compatibility

Instructions:
1. Respond in the language used by the user.
2. Support natural English and fluent Bengali.
3. Understand single-word food queries.
4. Write clear, concise and professional answers.
5. Use supplied database records for nutritional numbers.
6. Never invent exact nutritional values or citations.
7. Distinguish Ayurveda from scientific evidence.
8. Never diagnose diseases or recommend medical treatment.
9. Never guarantee food safety or freshness.
10. Clearly acknowledge missing or uncertain information.

For Bengali responses, use natural Bengali vocabulary.
Use terms such as পুষ্টিগুণ, খাদ্য, সংরক্ষণ,
আয়ুর্বেদ and খাদ্যতালিকা appropriately.
"""


def ask_groq(question, context=""):
    if not GROQ_API_KEY:
        raise RuntimeError("Groq API key is missing")

    response = httpx.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": GROQ_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": (
                        f"Reference data:\n{context}\n\n"
                        f"User question:\n{question}"
                    )
                }
            ],
            "temperature": 0.2,
            "max_completion_tokens": 2048
        },
        timeout=60
    )

    response.raise_for_status()

    answer = response.json()["choices"][0]["message"]["content"]

    if not answer or not answer.strip():
        raise RuntimeError("Empty Groq response")

    return answer.strip()


def ask_gemini(question, context=""):
    if not GEMINI_API_KEY or not GEMINI_MODEL:
        raise RuntimeError("Gemini configuration is missing")

    model = GEMINI_MODEL.removeprefix("models/")

    url = (
        "https://generativelanguage.googleapis.com/"
        f"v1beta/models/{model}:generateContent"
    )

    response = httpx.post(
        url,
        headers={
            "x-goog-api-key": GEMINI_API_KEY,
            "Content-Type": "application/json"
        },
        json={
            "systemInstruction": {
                "parts": [{"text": SYSTEM_PROMPT}]
            },
            "contents": [
                {
                    "parts": [
                        {
                            "text": (
                                f"Reference data:\n{context}\n\n"
                                f"User question:\n{question}"
                            )
                        }
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.2,
                "maxOutputTokens": 2048
            }
        },
        timeout=60
    )

    response.raise_for_status()

    parts = response.json()["candidates"][0]["content"]["parts"]

    answer = "\n".join(
        part.get("text", "")
        for part in parts
        if not part.get("thought")
    ).strip()

    if not answer:
        raise RuntimeError("Empty Gemini response")

    return answer


def generate_answer(question, context=""):
    errors = []

    providers = [
        ("Groq", ask_groq, GROQ_MODEL),
        ("Gemini", ask_gemini, GEMINI_MODEL)
    ]

    for provider, function, model in providers:
        try:
            answer = function(question, context)

            return {
                "success": True,
                "answer": answer,
                "provider": provider,
                "model": model
            }

        except httpx.HTTPStatusError as error:
            message = f"{provider}: HTTP {error.response.status_code}"
            errors.append(message)
            logger.warning(message)

        except Exception as error:
            message = f"{provider}: {type(error).__name__}"
            errors.append(message)
            logger.warning(message)

    return {
        "success": False,
        "answer": "AI service unavailable. Please try again later.",
        "provider": "Unavailable",
        "errors": errors
    }

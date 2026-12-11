from google import genai
from google.genai import types

import os
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
def aiProcess(command):
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=command,
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are a virtual assistant named Jarvis. "
                "Give short, clear, conversational responses suitable for text-to-speech. "
                "Do not use markdown formatting, bullet points, or asterisks."
            )
        ),
    )
    return response.text
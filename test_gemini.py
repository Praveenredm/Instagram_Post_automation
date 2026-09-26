from google import genai
import os

from dotenv import load_dotenv


load_dotenv()


api_key = os.getenv("GEMINI_API_KEY")


if not api_key:
    raise RuntimeError(
        "GEMINI_API_KEY not found in .env"
    )


client = genai.Client(
    api_key=api_key
)


response = client.interactions.create(

    model="gemini-3.7-flash",

    input="Explain cybersecurity in one sentence."
)


print(response.output_text)
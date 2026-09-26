import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError(
        "GEMINI_API_KEY is missing from the .env file."
    )

client = genai.Client(api_key=api_key)


def generate_content(article):

    prompt = f"""
You are a professional news editor creating content
for an Instagram news page.

ARTICLE TITLE:
{article["title"]}

ARTICLE DESCRIPTION:
{article.get("description", "")}

SOURCE:
{article["source"]}

ARTICLE URL:
{article["url"]}

CATEGORY:
{article["category"]}

NEWS SCORE:
{article["score"]}

Create accurate and informative news content.

IMPORTANT RULES:

1. Do not invent facts.
2. Do not create fake quotes.
3. Do not exaggerate.
4. Only use information available in the article title,
   description, source and URL.
5. If an important detail is unknown, do not guess it.
6. Keep the headline short and powerful.
7. Explain the event clearly.
8. Make the content easy to understand.
9. Keep the explanation suitable for an Instagram news post.
10. Create exactly 3 key details.
11. Create exactly 5 relevant hashtags.
12. Do not use clickbait.

Return EXACTLY in this format:

HEADLINE:
<short headline>

WHAT_HAPPENED:
<3 to 4 factual sentences explaining what happened>

KEY_DETAILS:
• <important detail>
• <important detail>
• <important detail>

WHY_IT_MATTERS:
<1 to 2 factual sentences explaining why this news is important>

CAPTION:
<professional Instagram caption>

HASHTAGS:
<exactly 5 hashtags>
"""

    response = client.interactions.create(
        model="gemini-3.7-flash",
        input=prompt
    )

    return response.output_text


def parse_ai_response(text):

    result = {
        "headline": "",
        "what_happened": "",
        "key_details": "",
        "why_it_matters": "",
        "caption": "",
        "hashtags": ""
    }

    current_section = None

    for line in text.splitlines():

        line = line.strip()

        if line == "HEADLINE:":
            current_section = "headline"

        elif line == "WHAT_HAPPENED:":
            current_section = "what_happened"

        elif line == "KEY_DETAILS:":
            current_section = "key_details"

        elif line == "WHY_IT_MATTERS:":
            current_section = "why_it_matters"

        elif line == "CAPTION:":
            current_section = "caption"

        elif line == "HASHTAGS:":
            current_section = "hashtags"

        elif current_section and line:
            result[current_section] += line + " "

    for key in result:
        result[key] = result[key].strip()

    return result
from ai_processor import generate_content
from ai_processor import parse_ai_response


article = {

    "title":
        "Critical cybersecurity vulnerability discovered",

    "source":
        "The Hacker News",

    "url":
        "https://example.com/news",

    "category":
        "cybersecurity",

    "score":
        50
}


print()
print("==============================")
print("       GEMINI TEST")
print("==============================")


raw_response = generate_content(
    article
)


print()
print("RAW GEMINI RESPONSE")
print("------------------------------")

print(raw_response)


content = parse_ai_response(
    raw_response
)


print()
print("HEADLINE")
print("------------------------------")

print(content["headline"])


print()
print("SUMMARY")
print("------------------------------")

print(content["summary"])


print()
print("CAPTION")
print("------------------------------")

print(content["caption"])


print()
print("HASHTAGS")
print("------------------------------")

print(content["hashtags"])
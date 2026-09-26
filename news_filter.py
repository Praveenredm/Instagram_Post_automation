# ============================================================
# NEWS FILTER
# ============================================================

CATEGORY_KEYWORDS = {

    "cybersecurity": [
        "cybersecurity",
        "cyber security",
        "cyber attack",
        "cyberattack",
        "malware",
        "ransomware",
        "phishing",
        "hacker",
        "hackers",
        "vulnerability",
        "zero-day",
        "zeroday",
        "exploit",
        "data breach",
        "security flaw",
        "botnet"
    ],

    "ai": [
        "artificial intelligence",
        "machine learning",
        "generative ai",
        "openai",
        "chatgpt",
        "gemini",
        "claude",
        "deepmind",
        "ai model",
        "ai system"
    ],

    "technology": [
        "technology",
        "software",
        "smartphone",
        "computer",
        "processor",
        "chip",
        "microsoft",
        "google",
        "apple",
        "amazon",
        "meta"
    ],

    "business": [
        "business",
        "company",
        "market",
        "startup",
        "investment",
        "investor",
        "revenue",
        "profit",
        "merger",
        "acquisition",
        "ipo"
    ],

    "finance": [
        "stock",
        "stocks",
        "shares",
        "bank",
        "banking",
        "finance",
        "financial",
        "interest rate",
        "inflation",
        "rupee",
        "dollar"
    ],

    "sports": [
        "football",
        "soccer",
        "cricket",
        "tennis",
        "basketball",
        "baseball",
        "olympics",
        "fifa",
        "ipl",
        "world cup",
        "championship"
    ],

    "science": [
        "science",
        "scientist",
        "research",
        "researchers",
        "space",
        "nasa",
        "astronomy",
        "physics",
        "biology",
        "discovery"
    ],

    "health": [
        "health",
        "medical",
        "medicine",
        "hospital",
        "doctor",
        "disease",
        "cancer",
        "virus",
        "vaccine",
        "healthcare"
    ],

    "entertainment": [
        "movie",
        "film",
        "actor",
        "actress",
        "celebrity",
        "music",
        "singer",
        "album",
        "netflix",
        "hollywood",
        "bollywood"
    ],

    "gaming": [
        "gaming",
        "game",
        "playstation",
        "xbox",
        "nintendo",
        "steam",
        "esports"
    ],

    "automotive": [
        "car",
        "cars",
        "automotive",
        "vehicle",
        "tesla",
        "electric vehicle",
        "ev",
        "motorcycle"
    ]
}


HIGH_PRIORITY_WORDS = [

    "breaking",
    "urgent",
    "critical",
    "major",
    "massive",
    "deadly",
    "exploit",
    "zero-day",
    "actively exploited",
    "ransomware",
    "data breach",
    "cyber attack",
    "earthquake",
    "war",
    "election",
    "championship",
    "record"

]


def classify_news(title, original_category=None):

    title_lower = title.lower()

    scores = {}

    for category, keywords in CATEGORY_KEYWORDS.items():

        score = 0

        for keyword in keywords:

            if keyword.lower() in title_lower:

                score += 1

        scores[category] = score

    best_category = max(
        scores,
        key=scores.get
    )

    best_score = scores[best_category]

    # If GNews already gave us a category
    # and keyword matching found nothing,
    # use the GNews category.

    if best_score == 0:

        if original_category:

            mapping = {

                "general": "general",
                "world": "world",
                "nation": "india",
                "business": "business",
                "technology": "technology",
                "entertainment": "entertainment",
                "sports": "sports",
                "science": "science",
                "health": "health"

            }

            return mapping.get(
                original_category,
                "general"
            )

        return "general"

    return best_category


def calculate_score(
    title,
    category
):

    title_lower = title.lower()

    score = 20

    # Category importance

    category_points = {

        "cybersecurity": 30,
        "ai": 28,
        "technology": 22,
        "science": 20,
        "business": 20,
        "finance": 20,
        "health": 20,
        "sports": 18,
        "automotive": 16,
        "gaming": 15,
        "entertainment": 12,
        "world": 25,
        "india": 25,
        "general": 15

    }

    score += category_points.get(
        category,
        10
    )

    # High priority words

    for keyword in HIGH_PRIORITY_WORDS:

        if keyword.lower() in title_lower:

            score += 10

    # Breaking

    if "breaking" in title_lower:

        score += 20

    return min(
        score,
        100
    )


def analyze_article(article):

    category = classify_news(
        article["title"],
        article.get("category")
    )

    score = calculate_score(
        article["title"],
        category
    )

    article["category"] = category
    article["score"] = score

    return article
import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

GNEWS_API_KEY = os.getenv("GNEWS_API_KEY")

GNEWS_URL = "https://gnews.io/api/v4/top-headlines"

CATEGORIES = [
    "general",
    "world",
    "nation",
    "business",
    "technology",
    "entertainment",
    "sports",
    "science",
    "health"
]


def get_gnews():

    if not GNEWS_API_KEY:
        raise RuntimeError(
            "GNEWS_API_KEY is missing from .env"
        )

    all_articles = []

    print()
    print("==============================")
    print("       GNEWS COLLECTION")
    print("==============================")

    for index, category in enumerate(CATEGORIES):

        print()
        print(f"Fetching: {category}")

        params = {
            "category": category,
            "lang": "en",
            "country": "in",
            "max": 10,
            "apikey": GNEWS_API_KEY
        }

        success = False

        # Try each request up to 3 times
        for attempt in range(3):

            try:

                response = requests.get(
                    GNEWS_URL,
                    params=params,
                    timeout=30
                )

                if response.status_code == 429:

                    wait_time = 3 * (attempt + 1)

                    print(
                        f"Rate limit reached. "
                        f"Waiting {wait_time} seconds..."
                    )

                    time.sleep(wait_time)

                    continue

                response.raise_for_status()

                data = response.json()

                articles = data.get(
                    "articles",
                    []
                )

                print(
                    f"Received {len(articles)} articles"
                )

                for item in articles:

                    source = item.get(
                        "source",
                        {}
                    )

                    article = {
    "title": item.get(
        "title",
        ""
    ).strip(),

    "description": item.get(
        "description",
        ""
    ).strip(),

    "url": item.get(
        "url",
        ""
    ).strip(),

    "published": item.get(
        "publishedAt",
        ""
    ),

    "source": source.get(
        "name",
        "Unknown"
    ),

    "image_url": item.get(
        "image",
        ""
    ).strip(),

    "category": category
}

                    if (
                        article["title"]
                        and article["url"]
                    ):
                        all_articles.append(article)

                success = True
                break

            except requests.exceptions.HTTPError as error:

                print(
                    f"GNews HTTP error "
                    f"[{category}]: {error}"
                )

                if attempt < 2:
                    time.sleep(3)

            except Exception as error:

                print(
                    f"GNews error "
                    f"[{category}]: {error}"
                )

                if attempt < 2:
                    time.sleep(3)

        # IMPORTANT:
        # Free GNews plan = 1 request/second
        # Wait between category requests.

        if index < len(CATEGORIES) - 1:

            print(
                "Waiting 1.5 seconds "
                "before next request..."
            )

            time.sleep(1.5)

    print()
    print(
        f"Total GNews articles: "
        f"{len(all_articles)}"
    )

    return all_articles
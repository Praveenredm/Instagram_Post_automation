from news_collector import get_news
from gnews_collector import get_gnews

from news_filter import analyze_article

from database import (
    create_database,
    article_exists,
    save_article,
    get_candidate_articles,
    update_ai_content,
    mark_failed
)

from ai_processor import (
    generate_content,
    parse_ai_response
)

from image_generator import (
    create_post_image
)

from config import (
    MIN_NEWS_SCORE,
    MAX_ARTICLES_TO_PROCESS
)


def collect_news():

    print()
    print("==============================")
    print("       COLLECTING NEWS")
    print("==============================")

    # --------------------------------
    # RSS
    # --------------------------------

    print()
    print("Collecting RSS news...")

    rss_articles = get_news()

    print(
        f"RSS articles fetched: "
        f"{len(rss_articles)}"
    )

    # --------------------------------
    # GNEWS
    # --------------------------------

    print()
    print("Collecting GNews...")

    gnews_articles = get_gnews()

    print(
        f"GNews articles fetched: "
        f"{len(gnews_articles)}"
    )

    # --------------------------------
    # Combine
    # --------------------------------

    articles = (
        rss_articles
        + gnews_articles
    )

    print()
    print(
        f"TOTAL ARTICLES: "
        f"{len(articles)}"
    )

    # --------------------------------
    # Save
    # --------------------------------

    new_count = 0

    for article in articles:

        if article_exists(
            article["url"]
        ):

            print(
                "DUPLICATE:",
                article["title"]
            )

            continue

        article = analyze_article(
            article
        )

        article_id = save_article(
            article
        )

        if article_id:

            new_count += 1

            print(
                f"NEW "
                f"[{article['score']}] "
                f"{article['title']}"
            )

    print()
    print(
        f"New articles saved: "
        f"{new_count}"
    )
def process_articles():

    print()
    print("==============================")
    print("       GEMINI PROCESSING")
    print("==============================")


    articles = get_candidate_articles(

        min_score=MIN_NEWS_SCORE,

        limit=MAX_ARTICLES_TO_PROCESS
    )


    if not articles:

        print(
            "No suitable articles found."
        )

        return


    for article in articles:

        print()
        print("------------------------------")

        print(
            "Processing:",
            article["title"]
        )

        print(
            "Score:",
            article["score"]
        )

        print(
            "Category:",
            article["category"]
        )


        try:

            # -------------------------
            # GEMINI
            # -------------------------

            raw_response = (
                generate_content(article)
            )


            content = (
                parse_ai_response(
                    raw_response
                )
            )


            headline = content[
                "headline"
            ]


            summary = content[
                "summary"
            ]

            why_it_matters = content[
                "why_it_matters"
                ]

            
            key_details = content[
                "key_details"
                ]


            caption = content[
                "caption"
            ]


            hashtags = content[
                "hashtags"
            ]


            # -------------------------
            # FINAL INSTAGRAM CAPTION
            # -------------------------

            final_caption = (

                f"{caption}\n\n"

                f"{hashtags}\n\n"

                f"Source: "
                f"{article['source']}\n"

                f"{article['url']}"
            )


            # -------------------------
            # IMAGE
            # -------------------------

            image_path = (

                f"output/"
                f"post_{article['id']}.jpg"
            )


            create_post_image(
    headline=headline,
    summary=summary,
    why_it_matters=why_it_matters,
    key_details=key_details,
    category=article["category"],
    source=article["source"],
    image_url=article.get("image_url", ""),
    output_path=image_path
)


            # -------------------------
            # DATABASE
            # -------------------------

            update_ai_content(

                article["id"],

                headline,

                summary,

                final_caption,

                image_path
            )


            print()
            print("HEADLINE:")
            print(headline)


            print()
            print("SUMMARY:")
            print(summary)


            print()
            print("CAPTION:")
            print(final_caption)


            print()
            print("IMAGE:")
            print(image_path)


            print()
            print("STATUS: READY")


        except Exception as error:

            print()
            print(
                "ERROR:",
                error
            )


            mark_failed(
                article["id"]
            )


def main():

    print()
    print("==============================")
    print("         AI NEWSFLOW")
    print("==============================")


    create_database()


    collect_news()


    process_articles()


    print()
    print("==============================")
    print("          COMPLETE")
    print("==============================")


if __name__ == "__main__":

    main()
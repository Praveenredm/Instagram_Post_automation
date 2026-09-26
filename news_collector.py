import feedparser


RSS_FEEDS = {

    "The Hacker News":
        "https://thehackernews.com/feeds/posts/default"

}


def get_news():

    all_articles = []

    for source, rss_url in RSS_FEEDS.items():

        try:

            feed = feedparser.parse(
                rss_url
            )

            for item in feed.entries[:10]:

                article = {

                    "title":
                        item.get(
                            "title",
                            ""
                        ).strip(),

                    "description":
                        item.get(
                            "summary",
                            ""
                        ).strip(),

                    "url":
                        item.get(
                            "link",
                            ""
                        ).strip(),

                    "published":
                        item.get(
                            "published",
                            ""
                        ),

                    "source":
                        source,

                    "category":
                        "technology"

                }

                if (
                    article["title"]
                    and article["url"]
                ):

                    all_articles.append(
                        article
                    )

        except Exception as error:

            print(
                f"RSS error "
                f"[{source}]: {error}"
            )

    return all_articles
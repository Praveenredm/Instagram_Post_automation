import sqlite3
import os


DATABASE = "data/news.db"


def get_connection():

    os.makedirs("data", exist_ok=True)

    return sqlite3.connect(DATABASE)


def create_database():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS news (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT NOT NULL,

            url TEXT UNIQUE NOT NULL,

            source TEXT,

            published TEXT,

            category TEXT,

            score INTEGER DEFAULT 0,

            image_url TEXT,

            status TEXT DEFAULT 'NEW',

            ai_headline TEXT,

            ai_summary TEXT,

            ai_why_it_matters TEXT,

            ai_key_details TEXT,

            ai_caption TEXT,

            image_path TEXT,

            instagram_media_id TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    connection.commit()

    # --------------------------------------------------------
    # ADD NEW COLUMNS TO OLD DATABASE
    # --------------------------------------------------------

    cursor.execute(
        "PRAGMA table_info(news)"
    )

    columns = [
        row[1]
        for row in cursor.fetchall()
    ]

    new_columns = {

        "image_url":
            "TEXT",

        "ai_why_it_matters":
            "TEXT",

        "ai_key_details":
            "TEXT"

    }

    for column, data_type in new_columns.items():

        if column not in columns:

            cursor.execute(
                f"ALTER TABLE news "
                f"ADD COLUMN {column} {data_type}"
            )

    connection.commit()
    connection.close()


def article_exists(url):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id FROM news WHERE url = ?",
        (url,)
    )

    result = cursor.fetchone()

    connection.close()

    return result is not None


def save_article(article):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            INSERT INTO news
            (
                title,
                url,
                source,
                published,
                category,
                score,
                image_url,
                status
            )

            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (

            article["title"],

            article["url"],

            article["source"],

            article["published"],

            article.get(
                "category",
                "other"
            ),

            article.get(
                "score",
                0
            ),

            article.get(
                "image_url",
                ""
            ),

            "NEW"

        ))

        connection.commit()

        article_id = cursor.lastrowid

    except sqlite3.IntegrityError:

        article_id = None

    connection.close()

    return article_id


def get_candidate_articles(
    min_score=30,
    limit=10
):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT

            id,
            title,
            url,
            source,
            published,
            category,
            score,
            image_url

        FROM news

        WHERE status = 'NEW'

        AND score >= ?

        ORDER BY score DESC

        LIMIT ?
    """, (
        min_score,
        limit
    ))

    rows = cursor.fetchall()

    connection.close()

    articles = []

    for row in rows:

        articles.append({

            "id": row[0],

            "title": row[1],

            "url": row[2],

            "source": row[3],

            "published": row[4],

            "category": row[5],

            "score": row[6],

            "image_url": row[7] or ""

        })

    return articles


def update_ai_content(
    article_id,
    headline,
    summary,
    why_it_matters,
    key_details,
    caption,
    image_path
):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE news

        SET

            ai_headline = ?,

            ai_summary = ?,

            ai_why_it_matters = ?,

            ai_key_details = ?,

            ai_caption = ?,

            image_path = ?,

            status = 'READY'

        WHERE id = ?

    """, (

        headline,

        summary,

        why_it_matters,

        key_details,

        caption,

        image_path,

        article_id

    ))

    connection.commit()
    connection.close()


def mark_posted(
    article_id,
    media_id=None
):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE news

        SET

            status = 'POSTED',

            instagram_media_id = ?

        WHERE id = ?

    """, (

        media_id,

        article_id

    ))

    connection.commit()
    connection.close()


def mark_failed(article_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE news

        SET status = 'FAILED'

        WHERE id = ?

    """, (article_id,))

    connection.commit()
    connection.close()
from flask import Flask, render_template
import pymysql


app = Flask(__name__)


# MySQL连接
def get_db():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="wck20031008",
        database="novel_db",
        charset="utf8mb4"
    )


@app.route("/")
def index():

    db = get_db()
    cursor = db.cursor(pymysql.cursors.DictCursor)

    cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    cursor.close()
    db.close()


    return render_template(
        "index.html",
        books=books
    )



@app.route("/book/<int:id>")
def book(id):

    db = get_db()

    cursor = db.cursor(
        pymysql.cursors.DictCursor
    )


    # 查询小说
    cursor.execute(
        "SELECT * FROM books WHERE id=%s",
        (id,)
    )

    book = cursor.fetchone()


    # 查询章节
    cursor.execute(
        "SELECT * FROM chapters WHERE book_id=%s",
        (id,)
    )

    chapters = cursor.fetchall()


    cursor.close()
    db.close()


    if book:

        return render_template(
            "book.html",
            book=book,
            chapters=chapters
        )


    return "没有找到"

@app.route("/chapter/<int:id>")
def chapter(id):

    db = get_db()

    cursor = db.cursor(
        pymysql.cursors.DictCursor
    )


    cursor.execute(
        "SELECT * FROM chapters WHERE id=%s",
        (id,)
    )

    chapter = cursor.fetchone()


    cursor.close()
    db.close()


    if chapter:

        return render_template(
            "chapter.html",
            chapter=chapter
        )


    return "章节不存在"

app.run(
    host="0.0.0.0",
    port=5000
)
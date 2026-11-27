import sqlite3
from flask import Flask, request, redirect, make_response
from markupsafe import escape

app = Flask(__name__)

DB = "board.db"

with sqlite3.connect(DB) as conn:
    conn.execute("CREATE TABLE IF NOT EXISTS posts (id INTEGER PRIMARY KEY, name TEXT, message TEXT)")

@app.route("/", methods=["GET", "POST"])
def board():
    if request.method == "POST":
        name = request.form["name"]
        message = request.form["message"]
        with sqlite3.connect(DB) as conn:
            conn.execute("INSERT INTO posts (name, message) VALUES (?, ?)", (name, message))
        return redirect("/")

    with sqlite3.connect(DB) as conn:
        posts = conn.execute("SELECT name, message FROM posts ORDER BY id DESC").fetchall()

    html = """
        <h1>掲示板</h1>
        <form method="POST">
            <p>名前: <input name="name"></p>
            <p>メッセージ: <input name="message"></p>
            <button>書き込む</button>
        </form>
        <hr>
    """
    for name, message in posts:
        html += f"<p><b>{escape(name)}</b>: {escape(message)}</p>"

    response = make_response(html)
    response.set_cookie("flag", "flag{stored_xss}", httponly=True)
    return response

if __name__ == "__main__":
    app.run(debug=True, port=5001)
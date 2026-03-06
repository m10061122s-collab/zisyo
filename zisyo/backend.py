from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# DB作成
conn = sqlite3.connect("codes.db")
conn.execute("""
CREATE TABLE IF NOT EXISTS codes(
id INTEGER PRIMARY KEY AUTOINCREMENT,
language TEXT,
title TEXT,
code TEXT,
description TEXT
)
""")
conn.close()


def get_db():
    conn = sqlite3.connect("codes.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/list")
def list_page():
    return render_template("list.html")


@app.route("/add-page")
def add_page():
    return render_template("add.html")


@app.route("/codes")
def get_codes():

    conn = get_db()
    codes = conn.execute("SELECT * FROM codes").fetchall()
    conn.close()

    return jsonify([dict(row) for row in codes])


@app.route("/add", methods=["POST"])
def add_code():

    data = request.json
    conn = get_db()

    conn.execute(
        "INSERT INTO codes(language,title,code,description) VALUES (?,?,?,?)",
        (data["language"], data["title"], data["code"], data["description"])
    )

    conn.commit()
    conn.close()

    return {"status":"ok"}


if __name__ == "__main__":
    # debug=True のまま、ホストを0.0.0.0にする
    app.run(debug=True, host="0.0.0.0")
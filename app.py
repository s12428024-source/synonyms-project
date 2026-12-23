
from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    word = ""

    if request.method == "POST":
        word = request.form["word"].strip().lower()

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT synonyms FROM words WHERE word = ?",
            (word,)
        )

        data = cursor.fetchone()
        conn.close()

        if data:
            result = data[0]
        else:
            result = "Word not found in database."

    return render_template("index.html", result=result, word=word)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

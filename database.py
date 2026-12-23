
import sqlite3

def create_database():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS words (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT UNIQUE NOT NULL,
            synonyms TEXT NOT NULL
        )
    """)

    words = [
        ("happy", "glad, joyful, cheerful"),
        ("sad", "unhappy, miserable, gloomy"),
        ("big", "large, huge, enormous"),
        ("small", "little, tiny, miniature"),
        ("smart", "clever, intelligent, bright"),
        ("beautiful", "pretty, lovely, attractive"),
        ("fast", "quick, rapid, speedy"),
        ("strong", "powerful, sturdy, tough"),
        ("easy", "simple, effortless, straightforward"),
        ("angry", "mad, annoyed, furious"),
        ("important", "significant, essential, vital"),
        ("good", "excellent, fine, great"),
        ("bad", "poor, awful, terrible"),
        ("difficult", "hard, challenging, tough"),
        ("quiet", "silent, peaceful, calm"),
        ("loud", "noisy, booming, deafening"),
        ("brave", "courageous, fearless, bold"),
        ("kind", "friendly, caring, thoughtful"),
        ("clever", "smart, intelligent, bright"),
        ("begin", "start, commence, initiate"),
        ("end", "finish, conclude, complete"),
        ("help", "assist, support, aid"),
        ("make", "create, produce, build"),
        ("choose", "select, pick, decide"),
        ("answer", "reply, respond, solution"),
        ("idea", "thought, concept, notion"),
        ("job", "work, occupation, profession"),
        ("beautifully", "attractively, elegantly, gracefully"),
        ("calm", "peaceful, relaxed, tranquil"),
        ("cold", "chilly, cool, freezing"),
        ("hot", "warm, heated, scorching"),
        ("rich", "wealthy, affluent, prosperous"),
        ("poor", "needy, impoverished, broke"),
        ("funny", "amusing, humorous, entertaining"),
        ("famous", "well-known, popular, celebrated"),
        ("honest", "truthful, sincere, trustworthy"),
        ("lazy", "idle, inactive, sluggish"),
        ("angry", "furious, mad, irritated"),
        ("old", "ancient, aged, elderly"),
        ("new", "modern, recent, fresh"),
        ("near", "close, nearby, adjacent"),
        ("far", "distant, remote, away"),
        ("safe", "secure, protected, harmless"),
        ("dangerous", "risky, unsafe, hazardous"),
        ("strong", "powerful, mighty, robust"),
        ("weak", "frail, feeble, fragile"),
        ("correct", "right, accurate, exact"),
        ("wrong", "incorrect, mistaken, false"),
        ("increase", "grow, expand, rise"),
        ("decrease", "reduce, lessen, decline"),
        ("beautiful", "pretty, lovely, attractive")
    ]

    cursor.executemany(
        "INSERT OR IGNORE INTO words (word, synonyms) VALUES (?, ?)",
        words
    )

    conn.commit()
    conn.close()

create_database()


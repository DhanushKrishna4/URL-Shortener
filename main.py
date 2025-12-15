from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
import secrets
import sqlite3

app = FastAPI()


def init_db():
    conn = sqlite3.connect("urls.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS urls
                 (key TEXT PRIMARY KEY, target_url TEXT, clicks INTEGER)''')
    conn.commit()
    conn.close()


init_db()


class URLCreate(BaseModel):
    target_url: str


def get_db_connection():
    conn = sqlite3.connect("urls.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.get("/")
def read_root():
    return {"message": "Welcome to the URL Shortener API!"}


@app.post("/shorten")
def shorten_url(url_data: URLCreate):
    conn = get_db_connection()
    c = conn.cursor()

    key = secrets.token_urlsafe(3)

    try:
        c.execute("INSERT INTO urls (key, target_url, clicks) VALUES (?, ?, ?)",
                  (key, url_data.target_url, 0))
        conn.commit()
    except Exception as e:
        conn.close()
        raise HTTPException(status_code=500, detail="Database Error")

    conn.close()
    return {"short_url": f"http://127.0.0.1:8000/{key}", "key": key}


@app.get("/{key}")
def redirect_to_url(key: str):
    conn = get_db_connection()
    c = conn.cursor()

    url_entry = c.execute(
        "SELECT target_url, clicks FROM urls WHERE key = ?", (key,)).fetchone()

    if url_entry:
        new_clicks = url_entry["clicks"] + 1
        c.execute("UPDATE urls SET clicks = ? WHERE key = ?", (new_clicks, key))
        conn.commit()
        conn.close()

        from fastapi.responses import RedirectResponse
        return RedirectResponse(url=url_entry["target_url"])
    else:
        conn.close()
        raise HTTPException(status_code=404, detail="URL not found")


@app.get("/stats/{key}")
def get_url_stats(key: str):
    conn = get_db_connection()
    c = conn.cursor()

    url_entry = c.execute(
        "SELECT target_url, clicks FROM urls WHERE key = ?", (key,)).fetchone()
    conn.close()

    if url_entry:
        return {
            "key": key,
            "target_url": url_entry["target_url"],
            "total_clicks": url_entry["clicks"]
        }
    else:
        raise HTTPException(status_code=404, detail="URL not found")

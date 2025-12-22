# 🚀 High-Performance URL Shortener API

A lightning-fast URL shortening service built with **Python** and **FastAPI**. This application not only generates short links but also tracks click analytics in real-time.

## 📋 Features
* **⚡ Instant Shortening:** Converts long URLs into 3-character random keys.
* **📊 Analytics Tracking:** Automatically records the number of clicks for every link.
* **🗄️ Persistence:** Uses SQLite to store data permanently.
* **📑 Auto-Documentation:** Full interactive API documentation via Swagger UI.

## 🛠️ Tech Stack
* **Framework:** FastAPI
* **Database:** SQLite
* **Language:** Python 3.9+

## ⚙️ How to Run
1. **Install Dependencies:** `pip install fastapi uvicorn`
2. **Start Server:** `uvicorn main:app --reload`
3. **Open Docs:** Go to `http://127.0.0.1:8000/docs`

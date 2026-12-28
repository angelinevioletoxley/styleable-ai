<div align="center">

# 👗 StyleAble AI

### Your Style. Your Wardrobe. Your AI Stylist.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Postgres](https://img.shields.io/badge/Neon-Postgres-4169E1?logo=postgresql&logoColor=white)

Backend API for virtual try-on, outfit ideas and a digital wardrobe.

</div>

---

## ✨ Features

| Feature | Description |
|---|---|
| 🪞 Virtual Try-On | Person and garment photos processed by Clothsy AI |
| 💡 Outfit Ideas | Browse outfits by category |
| 🧺 My Wardrobe | Add, view and delete clothing items |
| 🛡️ Safety | File validation, consent check, rate limit |

## 🏗️ Architecture

```mermaid
flowchart LR
    A[React Frontend] -->|REST| B[FastAPI Backend]
    B --> C[(Neon Postgres)]
    B --> D[Local image storage]
    B -->|try-on| E[Clothsy AI]
```

## 🔄 Try-On Flow

```mermaid
sequenceDiagram
    participant U as Frontend
    participant B as Backend
    participant C as Clothsy AI
    U->>B: POST /api/tryon
    B->>B: Validate images and consent
    B->>C: Upload both images
    B->>C: Create try-on job
    loop Until finished
        B->>C: Check status
    end
    C-->>B: Result URL
    B-->>U: resultUrl
```

## 🚀 Quick Start (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -r requirements-dev.txt
Copy-Item .env.example .env
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 4000
```

Add `CLOTHSY_API_KEY` and `DATABASE_URL` to `.env`. Without `DATABASE_URL`, local SQLite is used.

Interactive API docs: `http://localhost:4000/docs`

## 📡 API

| Method | Endpoint | Input |
|---|---|---|
| GET | `/api/health` | none |
| POST | `/api/tryon` | `person`, `garment` (JPG/PNG, max 4 MB), `consent` |
| GET | `/api/outfits` | optional `category` |
| GET | `/api/outfits/{id}` | none |
| GET | `/api/wardrobe` | `X-User-Id` header |
| POST | `/api/wardrobe` | `X-User-Id`, `name`, `category`, `image` |
| DELETE | `/api/wardrobe/{id}` | `X-User-Id` header |
| GET | `/api/privacy` | none |

**Wardrobe categories:** tops, bottoms, dresses, outerwear, shoes, accessories

## 📁 Project Structure

```text
app/          API code
data/         Outfit data
static/       Outfit images
frontend/     API client for React
tests/        Automated tests
Dockerfile    Deployment
```

## 🧪 Testing

```powershell
.\.venv\Scripts\python.exe -m pytest
```

## 📌 Current Status

- ✅ APIs implemented and Neon connected
- ✅ Automated tests passing (Clothsy is mocked)
- ⏳ Live try-on: Clothsy returned 503, no successful result yet
- ⏳ Deployment and frontend integration

**Limitations:** no login yet, uploaded images are public by URL and stored on local disk, outfit images are placeholders.


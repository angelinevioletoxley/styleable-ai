
# StyleAble AI

**Your wardrobe. Your imagination. Your style.**

StyleAble AI is a fashion styling and digital wardrobe MVP designed to help users organize clothing items, explore outfit inspiration, and discover new ways to express their personal style.

Our goal is to make personal styling more accessible through a digital platform that brings wardrobe organization, fashion inspiration, and future AI-powered styling experiences together.

## Features

### 1. Dashboard

- Fashion-focused dashboard.
- Personalized style inspiration.
- Navigation between application workspaces.

### 2. My Wardrobe

- Upload clothing images.
- View saved wardrobe items.
- Delete clothing items.
- Local image storage.

### 3. Outfit Ideas

- Explore curated outfit inspiration.
- Browse sample fashion recommendations.
- Discover different styling categories.

### 4. Virtual Try-On

- Dedicated virtual try-on workspace.
- Photo selection interface.
- Integration architecture under development.

**Current status:** Live Clothsy AI integration has not yet been verified. The frontend currently does not submit uploaded photos to the try-on service.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React 19 |
| Build Tool | Vite |
| Icons | Lucide React |
| Primary Backend | Node.js, Express |
| File Upload | Multer |
| Additional Backend | Python, FastAPI |
| Testing | Pytest |

## Project Architecture

```text
styleable-ai/
├── frontend/
│   ├── src/
│   └── package.json
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── tryon.py
│   │   └── wardrobe.py
│   ├── data/
│   │   └── outfits.json
│   ├── tests/
│   ├── server.js
│   └── requirements.txt
│
└── README.md
```

## Run Locally

### Requirements

- Node.js and npm
- Python 3.12 (for the optional FastAPI backend)

### 1. Start the Node.js Backend

Open PowerShell from the project root:

```powershell
cd backend
npm.cmd install
npm.cmd start
```

The backend runs at:

`http://localhost:5000`

### 2. Start the Frontend

Open a second PowerShell window:

```powershell
cd C:\Users\Angeline\styleable-ai\frontend
npm.cmd install
npm.cmd run dev -- --host 127.0.0.1 --port 5175 --strictPort
```

The frontend runs at:

`http://localhost:5175`

If the Vite server is already running on port 5175, open the existing frontend instead of starting another instance.

### 3. Optional FastAPI Backend

From the project root:

```powershell
py -3.12 -m venv backend/.venv
.\backend\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
.\backend\.venv\Scripts\python.exe -m pip install pytest
```

Start FastAPI from the project root:

```powershell
.\backend\.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 4000
```

FastAPI documentation:

`http://localhost:4000/docs`

The FastAPI service is an additional backend implementation. The current React frontend uses the Node.js API on port 5000.

## API Endpoints

The Node.js backend provides:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Backend health |
| GET | `/api/outfits` | List outfits |
| GET | `/api/outfits/:id` | Get outfit details |
| GET | `/api/wardrobe` | List wardrobe items |
| GET | `/api/wardrobe/:id` | Get wardrobe item |
| POST | `/api/wardrobe` | Upload clothing |
| DELETE | `/api/wardrobe/:id` | Delete clothing |

## Testing and Verification

The project has undergone the following local checks:

- Python backend: 6 tests passed.
- Node.js syntax validation: passed.
- Frontend lint: 0 errors, 1 warning.
- Vite production build: passed.
- Node.js backend health check: passed.
- Manual dashboard and wardrobe checks: performed.
- Local frontend and backend startup: verified.

The Python try-on tests use mocked service responses. They do not establish successful live Clothsy integration.

## Current Limitations

- Wardrobe data and uploaded images are stored locally.
- Authentication and multi-user cloud persistence are not implemented.
- Outfit Ideas currently uses sample data.
- Live Virtual Try-On integration remains unverified.
- Production deployment and cloud storage are not yet configured.

## Privacy and Security

- Do not commit `.env` files or API credentials.
- Uploaded wardrobe images are stored locally by the Node.js backend.
- Do not upload sensitive personal photographs while the external try-on integration remains unverified.

## Project Status

**StyleAble AI — Hackathon MVP**

Built to explore the intersection of fashion, personalization, and accessible digital wardrobe experiences.

© 2026 StyleAble AI. All rights reserved.
Hackathon Submission: StyleAble AI MVP — December 2026.

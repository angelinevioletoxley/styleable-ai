# StyleAble AI - Backend

REST API backend for the StyleAble AI fashion styling application.

## Technology Stack

- Node.js
- Express
- Multer
- Local JSON storage

## Features

- API health check
- Sample outfit retrieval
- Wardrobe item listing and details
- Clothing image uploads
- Wardrobe item deletion
- Static image serving

## Installation

```powershell
npm.cmd install
npm.cmd start
```

Backend URL: http://localhost:5000

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/api/health` | Health check |
| GET | `/api/outfits` | List outfits |
| GET | `/api/outfits/:outfit_id` | Get outfit details |
| GET | `/api/wardrobe` | List wardrobe items |
| GET | `/api/wardrobe/:item_id` | Get wardrobe item |
| POST | `/api/wardrobe` | Upload wardrobe item |
| DELETE | `/api/wardrobe/:item_id` | Delete wardrobe item |

## Image Upload

- Supported formats: JPEG, PNG, WebP
- Maximum size: 2 MB
- Upload field: `image`

## Local Storage

- `data/outfits.json`
- `data/wardrobe.json`
- `uploads/`

Data and uploaded images are stored locally.

## Current Limitations

- No cloud database.
- No cloud image storage.
- No user authentication.
- Virtual Try-On is not implemented in this backend.

## Development Checks

```powershell
npm.cmd run check
```

The backend syntax check and local API endpoints have been tested.
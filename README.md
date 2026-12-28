\# StyleAble AI



StyleAble AI is a fashion styling and digital wardrobe project designed to help users organize clothing items and explore outfit ideas.



\## Features



\- \*\*Dashboard:\*\* Main application overview.

\- \*\*My Wardrobe:\*\* Upload, view, and delete clothing items.

\- \*\*Outfit Ideas:\*\* Explore sample outfit recommendations.

\- \*\*Virtual Try-On:\*\* Planned feature. Integration with a try-on service is not yet verified.



\## Technology Stack



\*\*Frontend\*\*

\- React 19

\- Vite

\- JavaScript

\- Lucide React



\*\*Backend\*\*

\- Node.js

\- Express

\- Multer



\## Project Structure



\- `frontend/` – React application.

\- `backend/` – REST API and local storage.



\## Run Locally



Start the backend in one PowerShell window:



```powershell

cd C:\\Users\\Angeline\\styleable-ai\\backend

npm.cmd install

npm.cmd start

```



Start the frontend in another PowerShell window:



```powershell

cd C:\\Users\\Angeline\\styleable-ai\\frontend

npm.cmd run dev -- --host 127.0.0.1 --port 5175 --strictPort

```



Frontend: http://localhost:5175



Backend: http://localhost:5000



\## Current Limitations



\- Wardrobe records and images are stored locally.

\- Cloud storage, authentication, and multi-user persistence are not implemented.

\- Outfit Ideas currently uses sample data.

\- Virtual Try-On is not connected to a verified service.



\## Project Status



StyleAble AI is an actively developed hackathon MVP.


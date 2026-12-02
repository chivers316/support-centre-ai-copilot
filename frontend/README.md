# Support Centre AI Copilot

## Run locally

1. In `backend/`, copy `.env.example` to `.env`, install the Python
   dependencies, and start the API:

   ```powershell
   Copy-Item .env.example .env
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```

2. In `frontend/`, copy `.env.example` to `.env` and set
   `VITE_API_BASE_URL` if the backend is not at `http://localhost:8000`.
   Install dependencies and start the frontend:

   ```powershell
   Copy-Item .env.example .env
   npm install
   npm run dev
   ```

`backend/.env.example` documents the configurable API CORS origins, upload
directory, ChromaDB path, and persistent metrics database path.

## Production build

Set `VITE_API_BASE_URL` to the deployed backend URL before building, then run:

```powershell
npm run build
```

The generated site is written to `dist/`.

## Verify the document lifecycle and metrics

Run the backend unit tests from `backend/`:

```powershell
python -m unittest app.test_metrics_store app.test_vector_lifecycle
```

For an end-to-end smoke test in the running app:

1. Upload a PDF and confirm the document and chunk counts increase.
2. Upload updated content using the same filename; confirm the chunk count
   reflects the replacement rather than accumulating the old chunks.
3. Delete the PDF; confirm the document and chunk counts decrease.
4. Ask a chat question and confirm “Questions asked” increments.
5. Restart the backend and refresh the page; confirm the question count remains.

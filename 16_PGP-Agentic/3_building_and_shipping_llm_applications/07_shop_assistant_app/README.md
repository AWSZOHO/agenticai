# Session 07 – the Shop Assistant app

A complete small GenAI app, from code to containers:

```
browser ──> frontend.py (Streamlit, port 8501) ──POST /ask──> backend.py (FastAPI, port 8000) ──> shop_rag.py ──> OpenAI
```

| File | What it does |
|---|---|
| `shop_rag.py` | RAG over `shop_policies.txt`: embeds its 24 sentences once with the free `all-MiniLM-L6-v2` model (via `fastembed`, no PyTorch), finds the 3 closest to a question, asks `gpt-4o-mini` |
| `backend.py` | FastAPI: `GET /health`, `POST /ask` → `{"answer", "sources"}` |
| `frontend.py` | Streamlit chat page that calls the backend and shows the sources |
| `backend.Dockerfile`, `frontend.Dockerfile` | One image per service |
| `docker-compose.yml` | Starts both; the frontend waits until the backend is healthy |
| `requirements-backend.txt`, `requirements-frontend.txt` | Pinned packages for each image |

`shop_policies.txt` is a copy of `../data/shop_policies.txt`, because Docker can only copy files from inside
this folder.

## Run it on your machine

Uses the repo's root `.env` (`OPENAI_API_KEY`).

```bash
# terminal 1
uvicorn backend:app --reload --port 8000      # try it at http://localhost:8000/docs
# terminal 2
streamlit run frontend.py                     # http://localhost:8501
```

## Run it in Docker

```bash
docker compose up --build                     # http://localhost:8501 (API on 8000)
docker compose down
```

The key comes from `../../../.env` through `env_file`, so it is never copied into an image.

## Put it online

The same two containers run anywhere Docker runs:

- **A cloud VM** (AWS EC2, Azure VM, GCP Compute Engine): install Docker, copy this folder and a `.env`,
  run `docker compose up -d`, open port 8501 in the firewall.
- **A container service** (Google Cloud Run, AWS App Runner, Azure Container Apps): push each image to a
  registry, deploy the backend with `OPENAI_API_KEY` as a secret, deploy the frontend with `BACKEND_URL` set to
  the backend's URL.
- **Hugging Face Spaces / Streamlit Community Cloud** for a quick demo: one app with the RAG code and the page in
  one process.

## Exercise (no solution given)

Build the same app for the WorldReads Library (`../data/library_rules.txt`):

1. Change `shop_rag.py` to answer from the library rules.
2. Add `GET /branches` to the backend, returning London, New York and Tokyo with their opening hours.
3. Show the branches in the Streamlit sidebar.
4. Run both in Docker with `docker compose up --build`.

# Just recipes for the chatbot project.
# Run the FastAPI backend with uvicorn.
set dotenv-load := true
set dotenv-path := "env/.env.dev"



default: run

run:
    @uv run uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000

run-main:
    @uv run backend/main.py

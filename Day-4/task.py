"""Day 4 launcher: start the RentVerse FastAPI + MongoDB backend."""
import uvicorn

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)

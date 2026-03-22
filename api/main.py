from fastapi import FastAPI
from database import Base, engine
from routes import router

# Create tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Notification Service")

app.include_router(router)


@app.get("/health")
def health():
    return {"status": "ok"}

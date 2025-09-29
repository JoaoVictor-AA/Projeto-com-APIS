from fastapi import FastAPI
import app.models as models
from app.database import engine
from app.routers import post, users, auth
from fastapi.middleware.cors import CORSMiddleware
from config import settings
models.Base.metadata.create_all(bind=engine)

app = FastAPI()
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "HOW TO LOWER CASE MY KEYBOARD?"}

app.include_router(post.router)
app.include_router(users.router)
app.include_router(auth.router)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

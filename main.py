from fastapi import FastAPI
from auth.routes import router as user_routes

app = FastAPI()

app.include_router(user_routes)

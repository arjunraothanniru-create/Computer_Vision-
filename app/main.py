from fastapi import FastAPI
from app.api.anpr import router

app = FastAPI()

app.include_router(router)
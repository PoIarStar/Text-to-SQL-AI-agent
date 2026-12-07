from fastapi import FastAPI
from agent import model
from app_requests import *


app = FastAPI()


@app.post('/prompts/')
async def get_response(prompt: Prompt):
    return model.invoke(prompt.prompt)

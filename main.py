from fastapi import FastAPI
import requests

app = FastAPI()

# This is a simple API that returns a random joke
# It uses the official joke API to get the joke
@app.get("/joke")
def get_joke():
    resp = requests.get("https://official-joke-api.appspot.com/random_joke")
    joke = resp.json()
    return {
        "setup": joke["setup"],
        "punchline": joke["punchline"]
    }

@app.get("/jokes/{count}")
def get_jokes(count: int):
    if type(count) is int:
        resp = requests.get(f"https://official-joke-api.appspot.com/jokes/{count}")
    else:
        resp = requests.get(f"https://official-joke-api.appspot.com/jokes/ten")
    
    jokes = resp.json()
    return {"jokes": jokes}
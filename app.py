from fastapi import FastAPI

from graph import graph

app = FastAPI()

@app.post("/travel")

def travel(payload: dict):

    result = graph.invoke(
        {
            "city": payload["city"],
            "budget": payload["budget"]
        }
    )

    return result
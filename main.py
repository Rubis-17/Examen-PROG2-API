from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/heath")
def health():
    return { "message" : "OK"}

@app.post("/phones")
def phones( identifier : str, brand : str, model : str, caracteristics : object ):
    return { JSONresponse : ( indentifier, brand, model, characteristics ) }

@app.get("/phones")
def get_phone():
    return ()
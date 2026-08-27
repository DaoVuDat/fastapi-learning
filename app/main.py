from fastapi import FastAPI
from fastapi.responses import PlainTextResponse, HTMLResponse

app = FastAPI()

@app.get("/hello", response_class=PlainTextResponse)
def hello() -> str:
    return "hello world"

# response header => html
@app.get("/", response_class=HTMLResponse)
def home() -> str:
    return "<h1>Hello World HTML</h1>"


@app.get("/hello/{name}", response_class=HTMLResponse)
def helloWithName(name: str) -> str:
    return f"<h1>Hello World {name}</h1>"

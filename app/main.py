from fastapi import FastAPI
from fastapi.responses import HTMLResponse, PlainTextResponse

app = FastAPI()

# --- 1. A route that returns plain text -------------------------------------
# A "route" = a URL path + an HTTP method + the Python function that answers it.
@app.get("/health", response_class=PlainTextResponse)
def health() -> str:
    return "ok"


# --- 2. A route that returns HTML -------------------------------------------
# response_class=HTMLResponse tells the browser "this is a web page",
# not "this is data". That single line is the whole difference between
# an API response and a server-rendered page.
@app.get("/", response_class=HTMLResponse)
def home() -> str:
    return """
    <!doctype html>
    <html lang="en">
      <head><meta charset="utf-8"><title>Shelf</title></head>
      <body>
        <h1>Shelf</h1>
        <p>A bookshelf that lives on a server.</p>
        <p><a href="/about">About</a> | <a href="/health">Health</a></p>
      </body>
    </html>
    """


# --- 3. A route with a value in the URL -------------------------------------
# {name} is a path parameter. FastAPI passes it to the function argument
# with the same name. The `str` type hint is not decoration: FastAPI uses it
# to convert and validate the incoming value.
@app.get("/hello/{name}", response_class=HTMLResponse)
def hello(name: str) -> str:
    return f"<h1>Hello, {name}!</h1>"
    # NOTE: this f-string is a bug we exploit on purpose in Session 2.
    # Try visiting /hello/<h1>BIG and see what the browser does.

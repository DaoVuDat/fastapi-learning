from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/hello/{name}", response_class=HTMLResponse)
def hello(name: str) -> str:
    return f"<h1>Hello, {name}!</h1>"
    # NOTE: this f-string is a bug we exploit on purpose in Session 2.
    # Try visiting /hello/<h1>BIG and see what the browser does.
    # and even escalting on this request /hello/<script>alert(1)</script>

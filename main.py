from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import math

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"result": ""}
    )


@app.post("/calculate", response_class=HTMLResponse)
async def calculate(
    request: Request,
    user_input: float = Form(...)
):
    # Math calculations
    square = user_input ** 2
    square_root = math.sqrt(user_input)

    # Create result
    result = f"""
    Number: {user_input}<br>
    Square: {square}<br>
    Square Root: {square_root}
    """

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"result": result}
    )
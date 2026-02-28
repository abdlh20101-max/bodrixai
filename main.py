from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from config import BODRIX_CONFIG

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/chat")
async def chat(message: str = Form(...)):
    # هنا مستقبلاً تربط نموذج الذكاء الاصطناعي
    reply = f"بودريكس AI استقبل رسالتك: {message}"
    return {"reply": reply}

@app.get("/config")
async def config():
    return {"config": BODRIX_CONFIG}

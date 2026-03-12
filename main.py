from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
import base64

from supabase_client import buscar_estoque
from detector import detectar_imagem

app = FastAPI()


@app.get("/")
def home():
    with open("templates/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(f.read())


@app.get("/estoque")
def estoque():
    return buscar_estoque()


@app.post("/scan")
async def scan(req: Request):

    data = await req.json()

    imagem = data["image"]

    if "," in imagem:
        imagem = imagem.split(",")[1]

    img_bytes = base64.b64decode(imagem)

    if not img_bytes:
        return {"erro": "imagem vazia"}

    detectar_imagem(img_bytes)

    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
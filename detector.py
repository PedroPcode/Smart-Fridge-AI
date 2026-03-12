import cv2
import numpy as np
import requests
import base64
import json
from supabase_client import salvar_quantidade
from config import OPENROUTER_KEY


# Modelo gratuito com visão no OpenRouter
MODEL = "openrouter/healer-alpha"

PROMPT = """Analise esta foto de uma geladeira e liste TODOS os alimentos e bebidas visíveis.

Responda APENAS com JSON válido, sem texto extra, sem markdown, neste formato exato:
{"itens": [{"item": "nome em português", "quantidade": 1}]}

Regras:
- Use nomes simples em português (ex: "leite", "manteiga", "queijo")
- Estime a quantidade de unidades/embalagens visíveis
- Ignore utensílios, prateleiras e gavetas
- Se não ver nenhum alimento, retorne {"itens": []}"""


def detectar_imagem(img_bytes):

    npimg = np.frombuffer(img_bytes, np.uint8)
    frame = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

    if frame is None:
        print("[DETECTOR] Erro ao decodificar imagem")
        return {}

    _, buffer = cv2.imencode(".jpg", frame)
    img_b64 = base64.b64encode(buffer.tobytes()).decode("utf-8")

    print("[OPENROUTER] Enviando imagem para análise...")

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": MODEL,
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": PROMPT},
                            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{img_b64}"}}
                        ]
                    }
                ]
            },
            timeout=30
        )

        data = response.json()
        print(f"[OPENROUTER] Status: {response.status_code}")

        texto = data["choices"][0]["message"]["content"].strip()
        texto = texto.replace("```json", "").replace("```", "").strip()
        print(f"[OPENROUTER] Resposta: {texto}")

        dados = json.loads(texto)
        itens = dados.get("itens", [])

        contagem = {}
        for entry in itens:
            item = entry.get("item", "").strip().lower()
            quantidade = int(entry.get("quantidade", 1))
            if item:
                contagem[item] = contagem.get(item, 0) + quantidade
                print(f"[OPENROUTER] {item} → {quantidade}")

        print(f"[DETECTOR] Resultado final: {contagem}")

        for item, quantidade in contagem.items():
            salvar_quantidade(item, quantidade)

        return contagem

    except Exception as e:
        print(f"[OPENROUTER] Erro: {e}")
        return {}
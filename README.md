# 🧊 Smart Fridge AI

Sistema inteligente de monitoramento de geladeira usando visão computacional e IA. Aponte a câmera para sua geladeira, escaneie e o sistema detecta automaticamente os itens e atualiza o estoque em tempo real.

---

## 🎥 Como funciona

1. Acesse o site pelo navegador
2. Aponte a câmera para a geladeira
3. Clique em **Escanear Geladeira**
4. A IA analisa a imagem e detecta os itens automaticamente
5. O estoque é atualizado no Supabase em tempo real com status OK, Baixo ou Vazio

---

## 🛠️ Tecnologias

| Camada | Tecnologia |
|--------|-----------|
| Backend | Python + FastAPI |
| Visão com IA | OpenRouter — Healer Alpha (`openrouter/healer-alpha`) |
| Banco de dados | Supabase (PostgreSQL) |
| Frontend | HTML + CSS + JavaScript |
| Servidor | Uvicorn |
| Tunnel HTTPS | ngrok |

---

## 📁 Estrutura do projeto

```
smart_fridge_ai/
├── templates/
│   └── index.html          # Interface web
├── static/                 # Arquivos estáticos
├── main.py                 # Servidor FastAPI
├── detector.py             # Detecção com OpenRouter Vision
├── supabase_client.py      # Integração com Supabase
├── config.py               # Chaves e configurações
└── requirements.txt        # Dependências
```

---

## ⚙️ Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/smart_fridge_ai.git
cd smart_fridge_ai
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Configure as chaves

Crie um arquivo `config.py`:

```python
SUPABASE_URL    = "https://xxxx.supabase.co"
SUPABASE_KEY    = "sua-chave-supabase"
OPENROUTER_KEY  = "sua-chave-openrouter"
```

- Supabase: **https://supabase.com**
- OpenRouter: **https://openrouter.ai/keys**

### 4. Configure a tabela no Supabase

No Table Editor, crie a tabela `estoque` com as colunas:

| Coluna | Tipo | Default |
|--------|------|---------|
| id | int8 | auto |
| created_at | timestamptz | now() |
| item | text | — |
| quantidade | int4 | — |
| status | text | ok |

### 5. Rode o servidor

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

### 6. Acesse pelo navegador

Se estiver no mesmo PC:
```
http://localhost:8000
```

Se estiver em outro dispositivo (celular/tablet), use ngrok:
```bash
ngrok http 8000
```
Acesse o link `https://...ngrok-free.app` gerado.

> ⚠️ A câmera só funciona em HTTPS ou localhost. Acesso por IP local (`192.168.x.x`) é bloqueado pelo navegador.

---

## 🤖 Detecção com IA

O sistema usa o modelo **Healer Alpha** via OpenRouter para analisar as imagens. Diferente de modelos tradicionais como YOLO (limitado a ~80 classes fixas), o Healer Alpha entende linguagem natural e reconhece **qualquer item** na geladeira — leite, iogurte, manteiga, queijo, creme de leite, sobras, e muito mais.

---

## 🚦 Status do estoque

| Status | Critério |
|--------|---------|
| ✅ OK | quantidade > 2 |
| ⚠️ Baixo | quantidade 1 ou 2 |
| ❌ Vazio | quantidade = 0 |

> Utensílios (copo, tigela, faca, etc.) não possuem controle de status.

---

## 📋 Requirements

```
fastapi
uvicorn
opencv-python
supabase
numpy
requests
```

---

## 📄 Licença

MIT License — sinta-se livre para usar e modificar.

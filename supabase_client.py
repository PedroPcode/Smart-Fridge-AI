from supabase import create_client
from config import SUPABASE_URL, SUPABASE_KEY

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Apenas esses itens têm controle de estoque baixo/vazio
ALIMENTOS = {
    "banana", "maçã", "laranja", "brócolis", "cenoura", "salsicha",
    "pizza", "bolo", "sanduíche", "garrafa", "leite", "iogurte",
    "manteiga", "queijo", "ovo", "carne", "frango", "presunto",
    "salame", "requeijão", "suco", "refrigerante", "cerveja", "água",
    "tomate", "alface", "cebola", "alho", "limão", "morango",
    "uva", "melancia", "abacaxi", "manga", "ketchup", "maionese",
    "mostarda", "molho", "chocolate", "gelatina", "pudim"
}


def calcular_status(item, quantidade):
    if item not in ALIMENTOS:
        return "ok"  # utensílios sempre ok
    if quantidade == 0:
        return "vazio"
    elif quantidade <= 2:
        return "baixo"
    else:
        return "ok"


def salvar_quantidade(item, quantidade):

    status = calcular_status(item, quantidade)

    response = supabase.table("estoque").select("*").eq("item", item).execute()
    dados = response.data

    if len(dados) > 0:
        supabase.table("estoque").update({
            "quantidade": quantidade,
            "status": status
        }).eq("item", item).execute()
    else:
        supabase.table("estoque").insert({
            "item": item,
            "quantidade": quantidade,
            "status": status
        }).execute()


def buscar_estoque():
    response = supabase.table("estoque").select("*").execute()
    return response.data
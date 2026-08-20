import json

def salvar_filmes(filmes):
    with open('filmes.json' ,  'w' , encoding='utf-8') as arquivo:
        json.dump(filmes, arquivo, ensure_ascii=False, indent=4)


def carregar_filmes():
    try:
        with open('filmes.json', 'r' , encoding='utf-8') as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
            return []
    
def salvar_vendas(vendas):
     with open("vendas.json" , 'w' , encoding="utf-8") as arquivo:
          json.dump(vendas, arquivo, indent=4)

def carregar_vendas():
     try:
          with open('vendas.json' , 'r', encoding="utf-8") as arquivo:
               return json.load(arquivo)
     except FileNotFoundError:
          return []
import json

def salvar_filmes(filmes):
    with open('filmes.json' ,  'w' , encoding='utf-8') as arquivo:
        json.dump(filmes, arquivo, ensure_ascii=False, indent=4)
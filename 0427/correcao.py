produtos = [
    {'nome': 'Banana' , 'preço': 5, 'quantidade': 3},
    {'nome': 'Maçã', 'preço': 8.5, 'quantidade': 2},
    {'nome': 'LARINJA' , 'preço': 3.5, 'quantidade': 4 } 
]

valor_total = 0

for prod in produtos:
    print(f'Nome{prod['nome']}', f'Preço: {prod['preço']}', f'Quantidade: {prod['quantidade']}')
    valor_total += (prod['preço'] * prod['quantidade'])
print("Valor total da compra:", valor_total)
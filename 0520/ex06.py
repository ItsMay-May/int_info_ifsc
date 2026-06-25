ingresso = [
    {'passe': 'Pista' , 'valor': 500 , 'estoque': 10.000},
    {'passe': 'VIP' , 'valor': 1500 , 'estoque': 2500},
    {'passe': 'Camarote' , 'valor': 2500 , 'estoque': 500},
]
dados = []
while True: 
    nome = input("Digite seu nome: ")
    ing = input("Ingressos: \nPista(1)\nVIP(2)\nCamarote(3)\n:")
    pag= input("Forma de pagamento: \nPix(1)\nCrédito(2)\nDébito(3)\n:")
    compra = {'nome': nome , 'ingresso': ing , 'pagamento' : pag}
    dados.append(compra)
    ingresso.pop(estoque)
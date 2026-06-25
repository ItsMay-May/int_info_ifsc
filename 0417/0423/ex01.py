total=0

while True:
    nome_livro = input("Digite o nome do livro: ")
    preco_livro = float(input("Digite preço do livro: R$ "))

    total += preco_livro

    if (preco_livro >100):
        
        print("Livro caro.")
    opcao= input("Deseja continuar? (sim/não)").lower()

    if opcao == 'não':
         break

print(f"Compra finalizada. total: R$ {total}")
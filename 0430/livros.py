print('Bem-vindo á biblioteca...\nIniciando programa...')
libe=[]
estoque = 0
 
while(True):
    titulo = input("Insira o titulo do livro: ")
    autor = input ('Insira o autor do livro: ')
    ano_publicacao = int(input("Insira a data de lançamento do livro: "))
    disponivel = input("Esse livro está disponível (S/N): ").upper()
    disponivel = disponivel == 'S' 

    libe.append({'titulo': titulo, 'autor': autor ,'ano_publicacao': ano_publicacao, 'disponivel': disponivel})

    continua = input("Deseja continuar (Sim)-S (Não)-Qualquer tecla: ")
    if continua.upper() != "S":
        break

print("Livros adicionados..")
for book in libe:
    
    print(f"\nLivro: {book['titulo']}", f"\nAutor: {book['autor']}",f"\nAno de publicação: {book['ano_publicacao']}" , f"\nDisponível: {book['disponivel']}")
print('\nEstoque:' , len(libe))
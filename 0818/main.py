from catalogo import (
    filmes,
    cadastrar_filme,
    cadastrar_personagem,
    cadastrar_figurinha,
    listar_filmes,
    cadastrar_pacote
)
from vendas import realizar_venda, exibir_venda, vendas
from persistencia import (salvar_filmes, carregar_filmes, salvar_vendas, carregar_vendas )

filmes.extend(carregar_filmes())
vendas.extend(carregar_vendas())

def menu():
    while (True):
        print("\n=== Álbum de figurinhas ===")
        print("1- Listar filmes")
        print("2- Cadastrar filme")
        print("3- Realizar venda")
        print("4- Listar vendas")
        print("0- Sair")
        opcao = input("Ecolha uma opção:")

        if opcao == '1':
            listar_filmes()
        elif opcao == '2':
            titulo = input("Título do filme: ")
            preco_album = float(input('Preço do álbum: '))
            preco_pacote = float(input("Preço do pacote: "))
            cadastrar_filme(titulo, preco_album, preco_pacote)

        elif opcao == "3":
            listar_filmes()

            numero = int(input("Escolha o filme: ")) - 1
            if numero < 0 or numero >= len(filmes):
                print("Filme inválido.")
                continue
            filme = filmes[numero]
            albuns = int(input("Quantidade de álbuns: "))
            pacotes = int(input("Quantidade de pacotes: "))

            venda = realizar_venda(filme , albuns , pacotes)

            salvar_vendas(vendas)

        elif opcao == "4":
            for venda in vendas:
                exibir_venda(venda)

        elif opcao == '0':
            break

        else:
            print("Opção invalida!")
            
menu()

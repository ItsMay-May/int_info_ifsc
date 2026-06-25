from estoque import adicionar_produto , atualizar_quantidade , total

lista = []



while (True):
    print("---Gerenciador de Produtos---")
    cod = input("__Menu__  \n(1)-Adicionar Produto \n(2)-Editar Estoque \n(3)-Ver Total \n(4)-Sair")
    if cod == '1':
        adicionar_produto(lista)
    elif cod == '2':
        atualizar_quantidade(lista)
    elif cod == '3':
        total(lista)
    elif cod == '4':
        print("Fechando...")
        break
    else:
        print("Inválido!")
        continue        

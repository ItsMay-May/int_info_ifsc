despesas = []
#categoria , data , descricão
while (True):
    cod = input("\n-Adicionar despesa (1)\n-Encerrar despesa(2)\n-Buscar cateoria(3)\n-Ver total(4)\n-Sair(5)\n" )
    if cod == "1":
         data =(input('\nData:'))
         desc = (input("Descrição: "))
         categoria = input("Categoria: ")
         valor = input("Valor: ")
         despesa = {"data": data, "descricao": desc, "categoria": categoria }
         despesas.append(despesa)

    elif cod == "2":    
        cod_tar = int(input("\nDigite o número da despesa que deseja encerrar (a partir de despesa 0): "))
        print(len(despesas[cod_tar]))
        choice= input("Realmente deseja encerrar essa despesa?(S/N)")
        if choice.upper == "S":
             despesas[cod_tar]['categoria'] = 'Encerrado'
             print(f'despesa número {cod_tar} encerrada')
        else:
             continue
        
    elif cod == "3":
        cat = input("Qual categoria deseja pesquisar?")
        for i in despesas:
            if i['categoria'] == cat:
                print(f"Data : {i['data']} valor: {i['valor']} categoria: {i['categoria']} descrição: {i['descricao']}")

    elif cod == "4":
       total = 0
       for i in despesas:
           total += i['valor']
           print(total)

    elif cod == '5:':
       print('Saindo...')
       break

    else:
         print("Número inválido.")
         continue
    print(despesas) 
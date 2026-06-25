lista = []



while True:
    print ("\n -- menu --")
    print ("1 - adicionar compromissos")
    print("2 - listar compromissos")
    print ("3 - sair")
    opcao = input("escolha uma opção: ")
    if(opcao == "1"):
         data = input("Data (dd/mm/aaaa): ")
         hora = input('Hora (hh:mm):')
         descricao = input("DEscrição: ")
         local = input("Local: ")
         compromisso = { 
           "data" :data,
           "hora":hora, 
           'descricao':descricao,
           'local': local  
         }

         lista.append(compromisso)
    elif opcao == "2":
         if len(lista) == 0:
            print("Sem compromissos regristrados.")
         else:
            for item in lista:
                print(item['data'], item['hora'], item ["descricao"] , item['local'])
    elif opcao == "3":
         print("encerrando o programa...")
         break
    else:
        print('opção inválida.')




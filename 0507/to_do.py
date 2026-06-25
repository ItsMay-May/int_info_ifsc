tarefa = []
while (True):
    opcao = input("\n1-Adicionar Tarefa \n2-Concluir tarefa"
    "\n3- Sair")
    if opcao == "1":
        descricao = input("descrição da tarefa: ")
        data = ("data de inicio: ")
        status = False
    elif opcao == '2':
        num_tarefa = input("Em ordem de inscrição, insira o numero da tarefa concluida.")
        tarefa.append(num_tarefa) 
        status = True
        print("Tarefa concluida" , status)
    elif opcao == "3":
        break
    else:
        print("Número inválido.")
    
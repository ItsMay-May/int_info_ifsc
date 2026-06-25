paciente = 0

nome =   input("Digite o nome do paciente: ")
 
while True:
    case =    input("Diga a gravidade do caso (M - Moderado, L - Leve, G - Grave ou EXIT para encerrar): ").upper()
     
    if (case == 'EXIT'):
        break
    
    if (case == "G"):
        print("Caso urgente, encaminhar para emergência.")

    elif case in ("M" , "L"):
        print("Caso não urgente, aguardar na fila.")

    else:
        print("Opção inválida.")

print(f"\nPaciente {nome}, gravidade {case}.")
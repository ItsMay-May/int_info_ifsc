notas = [1, 2]
def  media():
    print("para encerrar digite -1:")
    while(True):
         
        nota = int(input("Nota: "))
        grade = {'nota': nota}
        if nota < 0:
            break
        notas.append(grade)
        for grade 
    medias = int(soma) / len(notas)
    print(medias)
        

while (True):
    print("Adicionar notas: \n(1)Adicionar e ver média \n(2)-Sair")
    cod = input("Código: ")

    if cod == '1':
        media()
 
    elif cod == '2':
        print("Saindo...")
        break

    else:
        print("Inválido!")
        continue 

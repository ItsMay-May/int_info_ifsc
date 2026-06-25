lista_games = []

def registro_jogos():
    nome = input("Nome do jogo: ")
    plataforma = input("Quais plataformas ele é disponível: ")
    genero = input('Qual o gênero do jogo: ')
     
    while (True):
        status = input("Esse jogo foi instaládo(S/N): ").upper() 

        if status not in ["S" , "N"]:
            print("Resposta inválida! Digite apenas S ou N!")
            break
        else:
            break
    jogo = {"nome": nome , 'platafomrma': plataforma , 'genero': genero , 'status' :status}    
    lista_games.append(jogo)

def listar_jogos():
    for game in lista_games:
        print(f"Nome do jogo: {game["nome"]} \n'Plataformas: {game["platafomrma"]} \nGênero: {game['genero']} \nStatus: {game['status']}")
def filtro_jogos():
    for game in lista_games:
        print(f"Nome do jogo: {game["nome"]} \nInstalado: {game["status"]}")


def calculo_jogos():
    instalados = 0
    for game in lista_games:
        if game["status"] == "S":
            instalados += 1
    print(f"Jogos instalados: {instalados}")
    print(f"Total de jogos: {len(lista_games)}")    

while (True):
    print("___Central de Jogos___\nBem vindo(a) à central de games mais popular do IFSC! O que deseja?")

    cod = input("(1)-Adicionar jogo \n(2)-Ver lista de jogos \n(3)-Ver jogos disponíveis \n(4)-Ver instalados \n(5)-Sair \n")
    if cod == "1":
        registro_jogos()
    elif cod == "2":
        listar_jogos()
    elif cod == "3":
        filtro_jogos()
    elif cod == "4":
        calculo_jogos()
    elif cod == "5":
        break
    else:
        print("Número inválido! Tente novamente!")
        continue        


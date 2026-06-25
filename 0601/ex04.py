lista_games = []

def registro_jogos():
    nome = input("Nome do jogo: ")
    plataforma = input("Quais plataformas ele é disponível: ")
    genero = input('Qual o gênero do jogo: ')
    
    while (True):
        status = ("Esse jogo foi instaládo(S/N): ").upper()

        if status not in ["S" , "N"]:
            print("Resposta inválida! Digite apenas S ou N!")
            break
        else:
            break
    jogo = {"nome": nome , 'platafomrma': plataforma , 'genero': genero , 'status' :status}    
    lista_games.append(jogo)
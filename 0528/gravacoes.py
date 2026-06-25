videos = []
def guardar_videos():
    
        titulo = input("Título do video: ")
        tema = input("Tema do vídeo: ")
        duracao=int(input("Duração (em minutos): "))
        status=input("Está disponível para visualisação do público(S/N): ").upper()
        #while (True):
            #status=input("Está disponível para visualisação do público(S/N): ").upper()
            #if status not in ["S", "N"]:
                #print("Inválido!")
                #break
           # print("Inválido! Digite apenas S ou N")
        video = {'titulo': titulo , 'tema': tema , 'duracao': duracao , 'status': status}
        videos.append(video)

def lista_videos():
    for video in videos:
        print(video)

def filtro_videos():
    for video in videos:
        if video['status'] == "N":
            print(f"Título: {video['titulo']} \nTema: {video['tema']} \nDuração: {video['duracao']} \nStatus {video['status']} ")

    
def tempo_total():

    for video in (videos):
        tempo = 0
        tempo +=  video['duracao']
        print(f"Tempo total de gravações: {tempo}")
    


while (True):
    print("----Controle de produção de vídeos----")
    cod = input("(1)-Registrar vídeos \n(2)-Ver lista de videos \n(3)-Ver vídeos pendentes \n(4)-Ver total de tempo de vídeos \n(5)-Sair \n")
    if cod == '1':
        guardar_videos()
    elif cod == '2':
        lista_videos()
    elif cod == '3':
        filtro_videos()
    elif cod == '4':
        tempo_total()
    elif cod == '5':
        print("Saindo...")
        break 
    else:
        print("Código inválido!")
        continue                
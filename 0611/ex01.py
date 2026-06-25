 

def multi():
    a = int(input())
    b = int(input())
    result = a * b
    print(result)

def soma():
    a = int(input())
    b = int(input())
    result = a + b
    print(result) 

def sub():
    a = int(input())
    b = int(input())
    result = a - b
    print(result)

def divisao():
    a = int(input())
    b = int(input())
    result = a/b
    print(result)

def potencia():
    a = int(input())
    b = int(input())
    result = a ** b
    print(result)



while (True):
    print('---Calculadora---') 
    print('Opções: \n(1)Multiplicação \n(2)Soma \n(3)Subtração \n(4)Divisão \n(5)Potência \n(6)Sair')
    cod = int(input("Opção: "))   
    if cod == 1: 
        multi()
    elif cod == 2:
        soma()
    elif cod == 3:
        sub()
    elif cod == 4:
        divisao()
    elif cod == 5:
        potencia()
    elif cod == 6:
        print("Saindo...")
        break   
    else:
        print("Inválido! Tente novamente")
        continue                 

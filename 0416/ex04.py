vogal= 0
word= input('escreva uma palavra: ')

for letra in word:
    if letra.lower() in 'aáâãeéêiíoóõôuúû':
        vogal+=1
print(f'A palavra tem {vogal} vogais.')        
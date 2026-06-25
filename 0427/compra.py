lista_compras=[
    {'produto': 'leite desnatado', 'preço': 3.50 , 'quantidade': 10 },
    {'produto': 'café em pó', 'preço': 30.00 ,'quantidade': 2},
    {'produto': 'carne moida' , 'preço': 35.99 , 'quantidade': 4 }]
for produtos in lista_compras:
        total= 0 
        total+= produtos 

        print(produtos['produto'], produtos['preço'], produtos['quantidade'], total )



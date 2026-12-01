def lista_de_compras(*items):
    if not items:
        print("lista vazia")
    for i,item in enumerate(items,start = 1):
        print(f"{i}-{item}")
lista_de_compras("arroz","feijao","carne","batatda","açucar","sal","agua com gas","cenoura","maça","pera","uva","limao","papel higenico")
lista_de_compras()
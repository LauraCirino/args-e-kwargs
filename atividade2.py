def informacoes_usuario(**dados):
    if not dados:
        print("Nenhuma informação disponivel")
    for i,dado in dados.items():
        print(f"{i}: {dado}.")
informacoes_usuario(nome="Laura",idade=14,cidade="BH",telefone=993798787)
informacoes_usuario()
    
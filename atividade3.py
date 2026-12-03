def cadastrar_produto(nome, preco, /, *caracteristicas, **atributos):
    print(f"produto: {nome}")
    print(f"produto : {preco}")

    if caracteristicas:
        print("caracteristicas:")
        for caracteristica in caracteristicas:
            print(f"- {caracteristica}")

    if atributos:
        print("atributos:")
        for chave, valor in atributos.items():
            print(f"{chave.capitalize()} : {valor}")

cadastrar_produto("bose",169,"rosa","pequena","liquida",marca="boca rosa",garantia="7 dias", quantidade="20ml")
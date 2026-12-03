respostas = {}

def ensinar_resposta(pergunta,funcao_resposta):
    global respostas
    respostas[pergunta] = funcao_resposta

def pergunta(pergunta):
    if pergunta in respostas:
        return respostas[pergunta]()
    else:
        return "Ainsa não aprendi a responder isso"

def resposta_alegre():
    humor= "feliz"
    return f"Estou me sentindo muito {humor} hoje"

def resposta_sabedoria():
    pensamento = "O conehcimento e poder"
    return pensamento

def resposta_motivacional():
    motivacao = "Você e mais forte do que pensa!"
    return motivacao

ensinar_resposta("como você esta?",resposta_alegre)
ensinar_resposta("Me diga algo sabio",resposta_sabedoria)
ensinar_resposta("Me diga algo motivacional",resposta_motivacional)

print(pergunta("como você esta?"))
print(pergunta("Me diga algo sabio"))
print(pergunta("Me diga algo motivacional"))
print(pergunta("Qual o seu nome?"))
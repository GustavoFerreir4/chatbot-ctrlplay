from random import randint

nomeBot = "JARVIS"
nomeCliente = ""

palavrasProibidas = []
with open("palavras-proibidas.txt") as pp:
	print("LEU!")
	for linha in pp:
		palavrasProibidas.append(linha)

def saudacoes():
	frases = 	["Oi! Tudo bem? Eu sou " + nomeBot + " no que posso ajuda?",
				"Olá! Como vai? Estou à disposição!", "Salve! Tudo de boa?",
				"Boa tarde! Ah você não almoçou ainda? Bom dia então!"]
	return frases[ randint(0, len(frases)-1) ]

def recebeTexto():
	texto = input(nomeCliente + ": ")
	for palavra in texto:
		if palavra in palavrasProibidas:
			print(nomeBot + ": Eu não uso esse tipo de linguagem, " + nomeCliente + ".")
			return recebeTexto()
	return texto

def buscaResposta(texto = None):
	if texto == None or texto == "":
		frases = 	["Opa! Você esqueceu de digitar! Tenta denovo.",
					"Não entendi. Você apertou 'enter' sem querer?",
					"Você precisa digitar alguma coisa!",
					"Poxa, tu esqueceu de digitar a mensagem! Tenta denovo!"]
		return frases[randint(0, len(frases)-1)]
	else:
		texto = texto.strip().lower()
		with open("conhecimento.txt", "a+") as c:
			c.seek(0)
			while True:
				# faz leitura de linha no arquivo e extrai apenas o texto limpo
				linha = c.readline().replace("#C: ", "").strip().lower()
				proximaLinha = c.readline()
				if proximaLinha:
					if texto == linha:
						proximaLinha = proximaLinha.replace("#B: ", "")
						return proximaLinha
						break
				else:
					raise ValueError("MensagemNaoEncontrada")

def limpaTexto(txt):
	global palavrasProibidas
	for palavra in txt:
		if palavra in palavrasProibidas:
			return "Não uso esse tipo de linguagem."
	return txt




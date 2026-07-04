import random

nomeBot = "JARVIS"
nomeCliente = "Gustavo"

palvrasProibidas = []
with open("palavras-proibidas.txt") as pp:
	for linha in pp:
		palvrasProibidas.append(linha.replace("\n", ""))

def saudacoes():
	frases = 	[
	"Olá! Como vai?", 
	"Salve! Tudo de boa?",
	"Eai usuário! Tudo bem com você?",
	"Opa! Tranquilo?"
	]

	return frases[ random.randint(0, 3) ]

def recebeTexto(txt=""):
	if txt == "":
		texto = input(nomeCliente + ": ")
	else:
		texto = txt
	for palavra in texto:
		if palavra in palvrasProibidas:
			frases = [
			"Vamos evitar esse tipo de vocabulário. Tudo bem?",
			"Fui programado para repudiar esse tipo de linguajar!",
			"Por favor, não utilize esse vocabulário.",
			"Vai pra lá 👉 Seu boca suja!! 😒"
			]

			return frases[random.randint(0, 3)]
	return texto

def buscarResposta(texto=None):
	if texto==None or texto=="":
		frases = [
		"Ops! Mande um texto aí!",
		"Acho que você esqueceu de digitar! hahaha",
		"Você precisa digitar alguma coisa para conversarmos!"
		]

		return frases[random.randint(0, 2)]

	else:
		texto = texto[0].upper() + texto[1:].strip().lower()
		
		with open("conhecimento.txt") as c:
			c.seek(0)

			while True:
				#faz leitura de linha no arquivo e extrai o texto limpo
				linha = c.readline().replace("#C: ", "").strip()
				proximaLinha = c.readline()

				if proximaLinha:
					if texto ==  linha:
						proximaLinha = proximaLinha.replace("#B: ", "").strip()
						return proximaLinha
				else:
					raise ValueError("Mensagem não encontrada")








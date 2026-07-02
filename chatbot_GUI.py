from tkinter import *
from chatbot import *


janelaPrincipal = Tk()

#estilo da janela
janelaPrincipal.title("Chatbot: " + nomeBot)
janelaPrincipal.geometry("450x500")



#label -> legenda
l_caixaTexto = Label(janelaPrincipal, text="Digite uma mensagem:")
l_caixaTexto.grid(row=0, column=0, padx=2)

#entry -> Caixa de texto
e_input = Entry(janelaPrincipal)
e_input.grid(row=0, column=1, padx=20, pady=10)



# Lógica da GUI

historico = ""

stringV = StringVar()

def registraResposta():
	global historico
	global stringV

	texto = e_input.get()

	if texto != None and texto != "":
		with open("conhecimento.txt", "a") as c:
			c.write("#B: " + texto + "\n")

		historico += nomeBot + ": Resposta registrada com sucesso!. \n\n"
		stringV.set(historico)
		b_confirma.config(text="Confirmar", command=enviarMensagem)
		e_input.delete(0, 'end')

	else:
		historico += nomeBot + ": Por favor, registre uma resposta válida. \n\n"
		stringV.set(historico)



def enviarMensagem():
	global historico
	global stringV

	texto = e_input.get()

	textoLimpo = limpaTexto(texto)
	if texto != textoLimpo:
		resposta = textoLimpo

		historico += nomeCliente + ": " + texto + "\n\n"
		historico += nomeBot + ": " + resposta + "\n\n"

		stringV.set(historico)

		return ""

	try:
		resposta = buscaResposta(texto)

		historico += nomeCliente + ": " + texto + "\n\n"
		historico += nomeBot + ": " + resposta + "\n\n"

	except ValueError:
		historico += nomeBot + ": Ops! Não sei o que responder. O que você esperava? (digite na caixa de texto) \n \n" 
		with open("conhecimento.txt", "a") as c:
			c.write("\n#C: " + texto + "\n")

		b_confirma.config(text="Registrar", command=registraResposta)

	e_input.delete(0, 'end')


	stringV.set(historico)


#button -> botão
b_confirma = Button(janelaPrincipal, text="Confirmar", command=enviarMensagem)
b_confirma.grid(row=0, column=3)

l_mensagens = Label(janelaPrincipal, textvariable=stringV, justify="left", wraplength=300)
l_mensagens.grid(row=4, column=1, pady=25, padx=20)





# Abre a janela
janelaPrincipal.mainloop()
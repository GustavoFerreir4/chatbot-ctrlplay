from tkinter import *
from chatbot import *

janelaPrincipal = Tk()

janelaPrincipal.title("chatbot: " + nomeBot)

#root.geometry("LARGURAxALTURA")
janelaPrincipal.geometry("300x400")

l_legenda = Label(janelaPrincipal, text="Digite uma mensagem:")
l_legenda.grid(row = 0, column = 0)

e_caixaTexto = Entry(janelaPrincipal)
e_caixaTexto.grid(row = 0, column = 1)

historico = ""
textoVariavel = StringVar()


def registraResposta():
	global historico
	global textoVariavel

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
		textoVariavel.set(historico)


def enviarMensagem():
	global historico
	global textoVariavel

	texto = e_caixaTexto.get()
	textoLimpo = recebeTexto( texto )

	if texto != textoLimpo:
		historico += nomeCliente + ": " + texto + "\n \n"
		historico += nomeBot + ": " + textoLimpo + "\n \n"
	else:
		try:
				resposta = buscarResposta(texto)

				historico += nomeCliente + ": " + texto + "\n\n"
				historico += nomeBot + ": " + resposta + "\n\n"

		except ValueError:
			historico += nomeBot + ": Ops! Não sei o que responder. O que você esperava? (digite na caixa de texto) \n \n" 
			with open("conhecimento.txt", "a") as c:
				c.write("\n#C: " + texto + "\n")

			b_botao.config(text="Registrar", command=registraResposta)

		e_caixaTexto.delete(0, 'end')


		textoVariavel.set(historico)


def registraMensagem():
	pass


b_botao = Button(janelaPrincipal, text="→", width = 3, height = 1, command = enviarMensagem)
b_botao.grid(row = 0, column = 2, padx = 10)


l_historicoConversa = Label(janelaPrincipal, textvariable=textoVariavel, justify="left", wraplength=300)
l_historicoConversa.grid(row = 1, column = 0, padx = 50, pady = 100)






# loop principal
janelaPrincipal.mainloop()
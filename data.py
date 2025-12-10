import functions as f



menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

sair = """

Obrigado por utilizar nossos serviços.
Até mais!
"""

_msg = {
	"saida": sair,
	"entrada": menu
}



_operacao = {
	"d": f.depositar,
	"s": f.sacar,
	"e": f.extrato
}

banco_contas = []
usuarios = []

import functions as f


menu = """

Por favor, selecione a operação desejada:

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

# Usuário e conta para testes:
user1 = f.criar_usuario("Lilian Silva", "88877733300", "01/01/1990", usuarios)
conta1 = f.criar_conta(user1, banco_contas)
#!/usr/bin/env python3
from data import _operacao, _msg, banco_contas, usuarios
import functions as f
# from classes import Conta, Usuario

conta1 = None

nome = input("Olá! Qual o seu nome? : ")
print(f"\nSeja bem-vindo(a), {nome}!")

while True:
	print("Por favor, Informe seu CPF (somente números): ", end="")
	cpf = input().strip()
	cpf = cpf.replace('.','').replace('-','')
	if not cpf or len(cpf) != 11 or not cpf.isdigit():
		print("CPF inválido. Tentar novamente? [s/n]: ", end="")
		resposta = input().lower()
		if resposta != 's':
			print("Obrigado por visitar nosso banco.\nAté mais!")
			exit()
	else:
		break

print(f"Obrigado, {nome}. Estamos buscando suas informações...")
usuario = f.buscar_usuario(cpf, usuarios)
if not usuario:
	print("Desculpe, CPF não encontrado.")
	resposta = input("Deseja criar uma conta conosco? [s/n]: ").lower()
	if resposta == 's':
		print("Ótimo! Vamos criar sua conta.")
		nome_completo = input("Por favor, informe seu nome completo: ")
		data_nascimento = input("Por favor, informe sua data de nascimento (DD/MM/AAAA): ")
		novo_usuario = f.criar_usuario(nome_completo, cpf, data_nascimento, usuarios)
		nova_conta = f.criar_conta(novo_usuario, banco_contas)
		conta1 = novo_usuario.get_contas().get("0001")
		print("Conta criada com sucesso!")
	else:
		print("Obrigado por visitar nosso banco.\nAté mais!")
		exit()
else:
	print(f"Seja bem-vindo(a) de volta, {usuario.get_nome()}!")
	conta1 = usuario.get_contas().get("0001")

while True:

	opcao = input(_msg["entrada"]).lower()
	if opcao in _operacao:
		# _operacao[opcao](conta1)
		_operacao.get(opcao)(conta1)
	elif opcao == "q":
		print(_msg["saida"])
		break
	else:
		print("Operação inválida, por favor selecione novamente a operação desejada.")

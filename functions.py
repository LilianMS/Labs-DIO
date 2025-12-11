from classes import Usuario, Conta

def sacar(conta: object) -> None:
	num = input("Informe o valor do depósito: ").split()[0].replace(',','.')
	valor = float(num) if num.replace('.','',1).isdigit() else -1
	excedeu_saldo = valor > conta.saldo
	excedeu_limite = valor > conta.limite
	excedeu_saques = conta.numero_saques >= conta.LIMITE_SAQUES
	if excedeu_saldo:
		print("Operação falhou! Você não tem saldo suficiente.")
	elif excedeu_limite:
		print("Operação falhou! O valor do saque excede o limite.")
	elif excedeu_saques:
		print("Operação falhou! Número máximo de saques excedido.")
	elif valor > 0:
		conta.saldo -= valor
		conta.extrato += f"Saque: R$ {valor:.2f}\n"
		conta.numero_saques += 1
	else:
		print("Operação falhou! O valor informado é inválido.")


def depositar(conta: object) -> None:
	num = input("Informe o valor do depósito: ").split()[0].replace(',','.')
	valor = float(num) if num.replace('.','',1).isdigit() else -1
	if valor > 0:
		conta.saldo += valor
		conta.extrato += f"Depósito: R$ {valor:.2f}\n"
	else:
		print("Operação falhou! O valor informado é inválido.")

def extrato(conta: object) -> None:
	print("\n================ EXTRATO ================")
	print("Não foram realizadas movimentações." if not conta.extrato else conta.extrato)
	print(f"\nSaldo: R$ {conta.saldo:.2f}")
	print("=" * 42)

def buscar_usuario(cpf: str, usuarios: list) -> object | None:
	for usuario in usuarios:
		if usuario.get_cpf() == cpf:
			return usuario
	return None

def criar_usuario(nome: str, cpf: str, data_nascimento: str, usuarios: list) -> None:
	novo_usuario = Usuario(nome, cpf, data_nascimento)
	usuarios.append(novo_usuario)
	return novo_usuario

def criar_conta(usuario: object, banco_contas: list) -> object:
	nova_conta = Conta()
	banco_contas.append(nova_conta)
	usuario.set_contas({nova_conta.id: nova_conta})
	return nova_conta

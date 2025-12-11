class Conta:
	def __init__(self, saldo=0, limite=500, id_conta="0001"):
		self.saldo = saldo
		self.limite = limite
		self.extrato = ""
		self.numero_saques = 0
		self.LIMITE_SAQUES = 3
		self.id = id_conta

class Usuario:
	def __init__(self, nome, cpf, data_nascimento):
		self.__nome = nome
		self.__cpf = cpf
		self.__data_nascimento = data_nascimento
		self.__contas = {}

	def get_nome(self):
		return self.__nome
	
	def get_cpf(self):
		return self.__cpf
	
	def set_contas(self, contas):
		self.__contas = contas

	def get_contas(self):
		return self.__contas

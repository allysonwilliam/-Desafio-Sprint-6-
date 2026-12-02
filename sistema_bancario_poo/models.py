from abc import ABC, abstractmethod


class Cliente:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not isinstance(valor, str) or len(valor.strip()) < 3:
            raise ValueError("O nome deve ter pelo menos 3 caracteres.")
        self._nome = valor.strip()

    @property
    def cpf(self):
        return self._cpf

    @cpf.setter
    def cpf(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O CPF deve ser informado como texto.")
        self._cpf = valor.strip()

    def __str__(self):
        return f"{self.nome} - CPF: {self.cpf}"

    def __repr__(self):
        return f"Cliente(nome={self.nome!r}, cpf={self.cpf!r})"

    def __eq__(self, outro):
        return isinstance(outro, Cliente) and self.cpf == outro.cpf


class Conta(ABC):
    def __init__(self, numero, titular, saldo=0):
        if not isinstance(titular, Cliente):
            raise TypeError("O titular deve ser um objeto Cliente.")
        self.numero = numero
        self.titular = titular
        self.saldo = saldo

    @property
    def numero(self):
        return self._numero

    @numero.setter
    def numero(self, valor):
        if not isinstance(valor, int) or valor <= 0:
            raise ValueError("O número da conta deve ser um inteiro positivo.")
        self._numero = valor

    @property
    def titular(self):
        return self._titular

    @titular.setter
    def titular(self, valor):
        if not isinstance(valor, Cliente):
            raise TypeError("O titular deve ser um objeto Cliente.")
        self._titular = valor

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("O saldo deve ser numérico.")
        if valor < 0:
            raise ValueError("O saldo não pode ser negativo.")
        self._saldo = float(valor)

    def depositar(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("O depósito deve ser um valor positivo.")
        self.saldo += valor

    def sacar(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("O saque deve ser um valor positivo.")
        total = valor + self.calcular_taxa_saque(valor)
        if total > self.saldo:
            raise ValueError("Saldo insuficiente.")
        self.saldo -= total

    @abstractmethod
    def calcular_taxa_saque(self, valor):
        pass

    def __str__(self):
        return f"Conta {self.numero} | {self.titular.nome} | Saldo: R$ {self.saldo:.2f}"

    def __repr__(self):
        return f"{self.__class__.__name__}(numero={self.numero}, titular={self.titular!r}, saldo={self.saldo})"

    def __eq__(self, outra):
        return isinstance(outra, Conta) and self.numero == outra.numero


class ContaCorrente(Conta):
    def __init__(self, numero, titular, saldo=0, limite=500):
        self.limite = limite
        self._valor_utilizado_limite = 0.0
        super().__init__(numero, titular, saldo)

    @property
    def limite(self):
        return self._limite

    @limite.setter
    def limite(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or valor < 0:
            raise ValueError("O limite deve ser um número não negativo.")
        self._limite = float(valor)

    def calcular_taxa_saque(self, valor):
        return 0.0

    def sacar(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("O saque deve ser um valor positivo.")
        disponivel = self.saldo + (self.limite - self._valor_utilizado_limite)
        if valor > disponivel:
            raise ValueError("Saldo e limite insuficientes.")
        if valor <= self.saldo:
            self.saldo -= valor
        else:
            excedente = valor - self.saldo
            self.saldo = 0
            self._valor_utilizado_limite += excedente

    def __str__(self):
        return f"Conta Corrente {self.numero} | {self.titular.nome} | Saldo: R$ {self.saldo:.2f} | Limite disponível: R$ {self.limite - self._valor_utilizado_limite:.2f}"


class ContaPoupanca(Conta):
    def __init__(self, numero, titular, saldo=0, taxa_saque=2):
        self.taxa_saque = taxa_saque
        super().__init__(numero, titular, saldo)

    @property
    def taxa_saque(self):
        return self._taxa_saque

    @taxa_saque.setter
    def taxa_saque(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or valor < 0:
            raise ValueError("A taxa deve ser um número não negativo.")
        self._taxa_saque = float(valor)

    def calcular_taxa_saque(self, valor):
        return self.taxa_saque

    def __str__(self):
        return f"Conta Poupança {self.numero} | {self.titular.nome} | Saldo: R$ {self.saldo:.2f} | Taxa de saque: R$ {self.taxa_saque:.2f}"


class Banco:
    def __init__(self, nome):
        if not isinstance(nome, str) or len(nome.strip()) < 2:
            raise ValueError("O nome do banco deve ter pelo menos 2 caracteres.")
        self.nome = nome.strip()
        self.contas = []

    def adicionar_conta(self, conta):
        if not isinstance(conta, Conta):
            raise TypeError("Só é possível adicionar objetos do tipo Conta.")
        if conta in self.contas:
            raise ValueError("Já existe uma conta com esse número.")
        self.contas.append(conta)

    def __len__(self):
        return len(self.contas)

    def __iter__(self):
        return iter(self.contas)

    def __str__(self):
        return f"{self.nome} - {len(self)} contas"

    def __repr__(self):
        return f"Banco(nome={self.nome!r}, contas={len(self.contas)})"

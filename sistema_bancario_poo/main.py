from models import Cliente, ContaCorrente, ContaPoupanca, Banco


def demonstrar_sistema():
    banco = Banco("Banco Python")
    clientes = [
        Cliente("Ana Souza", "11111111111"),
        Cliente("Bruno Lima", "22222222222"),
        Cliente("Carla Alves", "33333333333"),
        Cliente("Daniel Costa", "44444444444"),
        Cliente("Eduarda Silva", "55555555555"),
        Cliente("Felipe Santos", "66666666666"),
        Cliente("Gabriela Rocha", "77777777777"),
        Cliente("Heitor Martins", "88888888888"),
        Cliente("Isabela Melo", "99999999999"),
        Cliente("João Ribeiro", "00000000000")
    ]

    contas = [
        ContaCorrente(1, clientes[0], 1200, 500),
        ContaPoupanca(2, clientes[1], 800),
        ContaCorrente(3, clientes[2], 2500, 1000),
        ContaPoupanca(4, clientes[3], 1500),
        ContaCorrente(5, clientes[4], 300),
        ContaPoupanca(6, clientes[5], 2200),
        ContaCorrente(7, clientes[6], 900, 300),
        ContaPoupanca(8, clientes[7], 400),
        ContaCorrente(9, clientes[8], 1800, 700),
        ContaPoupanca(10, clientes[9], 1100)
    ]

    for conta in contas:
        banco.adicionar_conta(conta)

    contas[0].depositar(200)
    contas[1].sacar(100)
    contas[2].sacar(300)
    contas[3].depositar(150)

    print(banco)
    print("\nContas cadastradas:")
    for conta in banco:
        print(conta)

    print("\nDemonstração de polimorfismo:")
    for conta in banco:
        print(f"Conta {conta.numero}: taxa para saque de R$ 50,00 = R$ {conta.calcular_taxa_saque(50):.2f}")

    print("\nTestes de igualdade:")
    print("A primeira conta é igual a uma conta de mesmo número?",
          contas[0] == ContaCorrente(1, clientes[0], 0))

    print("\nTratamento de exceções:")
    try:
        contas[0].depositar(-50)
    except (ValueError, TypeError) as erro:
        print(f"Erro ao depositar: {erro}")

    try:
        contas[1].sacar(100000)
    except (ValueError, TypeError) as erro:
        print(f"Erro ao sacar: {erro}")

    try:
        Cliente("Jo", "123")
    except (ValueError, TypeError) as erro:
        print(f"Erro ao criar cliente: {erro}")


if __name__ == "__main__":
    demonstrar_sistema()

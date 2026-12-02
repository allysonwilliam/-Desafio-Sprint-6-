# Sistema Bancário em Python — Sprint 6

Projeto desenvolvido para praticar Programação Orientada a Objetos (POO).

## Funcionalidades

- Cadastro de clientes e contas.
- Contas correntes e contas poupança.
- Depósitos e saques com validação.
- Limite de saque na conta corrente.
- Taxa de saque na conta poupança.
- Iteração pelas contas cadastradas.
- Tratamento de entradas inválidas.

## Estrutura

```text
sistema_bancario_poo/
├── models.py
├── main.py
├── testes.py
└── README.md
```

## Diagrama de classes

```mermaid
classDiagram
    class Cliente {
        -str nome
        -str cpf
        +__init__(nome, cpf)
        +__str__()
        +__repr__()
        +__eq__(outro)
    }

    class Conta {
        <<abstract>>
        #int numero
        #Cliente titular
        #float saldo
        +depositar(valor)
        +sacar(valor)
        +calcular_taxa_saque(valor)* 
        +__str__()
        +__repr__()
        +__eq__(outra)
    }

    class ContaCorrente {
        -float limite
        +calcular_taxa_saque(valor)
        +sacar(valor)
    }

    class ContaPoupanca {
        -float taxa_saque
        +calcular_taxa_saque(valor)
    }

    class Banco {
        -str nome
        -list contas
        +adicionar_conta(conta)
        +__len__()
        +__iter__()
        +__str__()
    }

    Conta <|-- ContaCorrente
    Conta <|-- ContaPoupanca
    Conta --> Cliente : titular
    Banco o-- Conta : contém
```

## Decisões de modelagem

- **Herança:** `ContaCorrente` e `ContaPoupanca` são tipos de `Conta`, por isso reutilizam seus atributos e métodos.
- **Composição/agregação:** `Banco` mantém uma lista de contas; cada conta possui um objeto `Cliente` como titular.
- **Classe abstrata:** `Conta` não pode ser instanciada diretamente e exige que as classes filhas implementem `calcular_taxa_saque`.
- **Polimorfismo:** a chamada `calcular_taxa_saque()` tem resultados diferentes conforme o tipo de conta.
- **Encapsulamento:** propriedades e setters validam nome, CPF, número, saldo, limite e taxa.

## Como executar

É necessário ter Python 3.10 ou superior instalado.

1. Abra o terminal na pasta do projeto.
2. Execute a demonstração:

```bash
python main.py
```

3. Execute os testes:

```bash
python -m unittest testes.py
```

## Exemplos de uso

```python
from models import Cliente, ContaCorrente, ContaPoupanca

cliente = Cliente("Maria Silva", "12345678900")
corrente = ContaCorrente(1, cliente, 500, 200)
poupanca = ContaPoupanca(2, cliente, 500, 5)

corrente.depositar(100)
poupanca.sacar(50)

print(corrente)
print(poupanca)
```

## Validações

- O nome do cliente deve ter pelo menos três caracteres.
- O CPF deve ser informado como texto não vazio.
- O número da conta deve ser um inteiro positivo.
- O saldo, o limite e a taxa não podem ser negativos.
- Depósitos e saques devem ter valores positivos.
- O saque não pode ultrapassar o saldo disponível e, na conta corrente, o limite.
- O banco aceita apenas objetos derivados de `Conta` e não permite números de conta repetidos.

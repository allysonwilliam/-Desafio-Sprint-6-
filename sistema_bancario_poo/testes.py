import unittest
from models import Cliente, ContaCorrente, ContaPoupanca, Banco


class TesteSistemaBancario(unittest.TestCase):
    def setUp(self):
        self.cliente = Cliente("Maria Silva", "12345678900")
        self.corrente = ContaCorrente(1, self.cliente, 500, 200)
        self.poupanca = ContaPoupanca(2, self.cliente, 500, 5)

    def test_deposito(self):
        self.corrente.depositar(100)
        self.assertEqual(self.corrente.saldo, 600)

    def test_saque_conta_corrente(self):
        self.corrente.sacar(100)
        self.assertEqual(self.corrente.saldo, 400)

    def test_saque_poupanca_com_taxa(self):
        self.poupanca.sacar(100)
        self.assertEqual(self.poupanca.saldo, 395)

    def test_deposito_invalido(self):
        with self.assertRaises(ValueError):
            self.corrente.depositar(-10)

    def test_saldo_inicial_negativo(self):
        with self.assertRaises(ValueError):
            ContaCorrente(3, self.cliente, -1)

    def test_banco_iteravel(self):
        banco = Banco("Banco Teste")
        banco.adicionar_conta(self.corrente)
        self.assertEqual(len(list(banco)), 1)

    def test_contas_com_mesmo_numero(self):
        outra = ContaPoupanca(1, self.cliente, 100)
        self.assertEqual(self.corrente, outra)


if __name__ == "__main__":
    unittest.main()

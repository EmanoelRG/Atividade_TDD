import unittest
from datetime import date
from sistema import enviar_mensagens_aniversario

class TestSistemaAniversario(unittest.TestCase):

    def test_aniversariante_hoje(self):
        """
        Deve retornar clientes que fazem aniversário hoje
        """
        clientes = [
            {"nome": "João", "data_nascimento": date(1990, 4, 22)},
            {"nome": "Maria", "data_nascimento": date(1985, 7, 10)}
        ]

        hoje = date(2026, 4, 22)

        resultado = enviar_mensagens_aniversario(clientes, hoje)

        self.assertEqual(resultado, ["João"])


    def test_ninguem_aniversariante(self):
        """
        Deve retornar lista vazia quando ninguém faz aniversário
        """
        clientes = [
            {"nome": "Carlos", "data_nascimento": date(1990, 1, 1)}
        ]

        hoje = date(2026, 4, 22)

        resultado = enviar_mensagens_aniversario(clientes, hoje)

        self.assertEqual(resultado, [])


    def test_multiplos_aniversariantes(self):
        """
        Deve retornar todos os aniversariantes do dia
        """
        clientes = [
            {"nome": "Ana", "data_nascimento": date(1995, 4, 22)},
            {"nome": "Pedro", "data_nascimento": date(2000, 4, 22)}
        ]

        hoje = date(2026, 4, 22)

        resultado = enviar_mensagens_aniversario(clientes, hoje)

        self.assertEqual(resultado, ["Ana", "Pedro"])


    def test_aniversario_29_fevereiro(self):
        """
        Cliente nascido em 29/02 deve receber mensagem em 28/02 em ano não bissexto
        """
        clientes = [
            {"nome": "Ana", "data_nascimento": date(1992, 2, 29)}
        ]

        hoje = date(2025, 2, 28)  # ano não bissexto

        resultado = enviar_mensagens_aniversario(clientes, hoje)

        self.assertEqual(resultado, ["Ana"])


if __name__ == '__main__':
    unittest.main()
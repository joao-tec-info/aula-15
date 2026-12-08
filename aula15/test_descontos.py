import unittest
from decimal import Decimal

from descontos import calcular_total


class TestDescontos(unittest.TestCase):
    def test_negativo(self):
        with self.assertRaises(ValueError):
            calcular_total(-0.01)

    def test_zero(self):
        self.assertEqual(calcular_total(0), Decimal("0.00"))

    def test_antes_de_cem(self):
        self.assertEqual(calcular_total(99.99), Decimal("99.99"))

    def test_cem(self):
        self.assertEqual(calcular_total(100), Decimal("90.00"))

    def test_depois_de_cem(self):
        self.assertEqual(calcular_total(100.01), Decimal("90.01"))

    def test_antes_de_quinhentos(self):
        self.assertEqual(calcular_total(499.99), Decimal("449.99"))

    def test_quinhentos(self):
        self.assertEqual(calcular_total(500), Decimal("400.00"))

    def test_depois_de_quinhentos(self):
        self.assertEqual(calcular_total(500.01), Decimal("400.01"))

    def test_meio_centavo(self):
        self.assertEqual(calcular_total(Decimal("100.05")), Decimal("90.05"))

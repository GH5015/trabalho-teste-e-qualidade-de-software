import unittest

def calcular_imc(peso, altura):
    if peso <= 0 or altura <= 0:
        raise ValueError("Peso e altura devem ser maiores que zero")

    imc = peso / (altura ** 2)

    if imc < 18.5:
        return imc, "Magreza"
    elif imc < 25:
        return imc, "Normal"
    elif imc < 30:
        return imc, "Sobrepeso"
    elif imc < 35:
        return imc, "Obesidade grau I"
    elif imc < 40:
        return imc, "Obesidade grau II"
    else:
        return imc, "Obesidade grau III"


class TestIMC(unittest.TestCase):

    def test_valor_invalido(self):
        peso = 0
        altura = 1.70
        with self.assertRaises(ValueError):
            calcular_imc(peso, altura)

    def test_magreza(self):
        peso = 50
        altura = 1.70
        imc, classe = calcular_imc(peso, altura)
        self.assertEqual(classe, "Magreza")

    def test_normal(self):
        peso = 65
        altura = 1.70
        imc, classe = calcular_imc(peso, altura)
        self.assertEqual(classe, "Normal")

    def test_sobrepeso(self):
        peso = 80
        altura = 1.70
        imc, classe = calcular_imc(peso, altura)
        self.assertEqual(classe, "Sobrepeso")

    def test_obesidade_1(self):
        peso = 95
        altura = 1.70
        imc, classe = calcular_imc(peso, altura)
        self.assertEqual(classe, "Obesidade grau I")

    def test_obesidade_2(self):
        peso = 110
        altura = 1.70
        imc, classe = calcular_imc(peso, altura)
        self.assertEqual(classe, "Obesidade grau II")

    def test_obesidade_3(self):
        peso = 130
        altura = 1.70
        imc, classe = calcular_imc(peso, altura)
        self.assertEqual(classe, "Obesidade grau III")


if __name__ == "__main__":
    unittest.main()

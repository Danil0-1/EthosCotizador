import unittest
from catalogo import precios
from parametros import obra, consumo, porcentajes, utilidades, tipo_inicial, gastos_reales
from cotizador import calcular_cotizacion
from control_obra import calcular_control


class PruebasCotizador(unittest.TestCase):
    def cotizar(self, diametro='4'):
        return calcular_cotizacion(precios, obra, diametro, consumo, porcentajes, utilidades[tipo_inicial])

    def test_cotizacion(self):
        resultado = self.cotizar()
        self.assertEqual(resultado['cd'], 20281000)
        self.assertAlmostEqual(resultado['total'], 26219276.80, places=2)

    def test_diametro(self):
        self.assertEqual(self.cotizar('3')['galones'], 36)
        self.assertEqual(self.cotizar('6')['galones'], 84)
        self.assertLess(self.cotizar('3')['total'], self.cotizar()['total'])

    def test_control(self):
        resultado = calcular_control(self.cotizar(), gastos_reales, 120, 6, 120, 7)
        self.assertEqual(resultado['sobrecosto'], 1131000)
        self.assertAlmostEqual(resultado['utilidad_real'], 2316770)
        self.assertAlmostEqual(resultado['desviacion'], -14.2857142857)
        self.assertEqual(resultado['filas'][0]['semaforo'], 'Amarillo')
        self.assertEqual(resultado['filas'][2]['semaforo'], 'Rojo')


if __name__ == '__main__':
    unittest.main()

import unittest
from datetime import date

from modelo import (
    ProductoControl,
    ControlPlagas,
    ControlFertilizantes,
    Antibiotico,
    Factura,
    Cliente,
)


class TestTiendaAgricola(unittest.TestCase):
    def setUp(self):
        self.plaga = ControlPlagas(
            registro_ica="ICA-PLG-001",
            nombre="Insecticida Agrícola",
            frecuencia_aplicacion=15,
            valor=85000.0,
            periodo_carencia=21,
        )
        self.fertilizante = ControlFertilizantes(
            registro_ica="ICA-FRT-002",
            nombre="NPK Foliar",
            frecuencia_aplicacion=30,
            valor=120000.0,
            fecha_ultima_aplicacion=date(2026, 11, 10),
        )
        self.antibiotico = Antibiotico(
            nombre="Oxitetraciclina 20%",
            dosis=500.0,
            tipo_animal="Bovinos",
            precio=95000.0,
        )

    def test_herencia_productos_control(self):
        self.assertIsInstance(self.plaga, ProductoControl)
        self.assertIsInstance(self.fertilizante, ProductoControl)
        self.assertEqual(self.plaga.periodo_carencia, 21)
        self.assertEqual(self.fertilizante.fecha_ultima_aplicacion, date(2026, 11, 10))

    def test_validacion_dosis_antibiotico(self):
        with self.assertRaises(ValueError):
            Antibiotico("Amoxicilina", 350.0, "Porcinos", 60000.0)
        with self.assertRaises(ValueError):
            Antibiotico("Amoxicilina", 650.0, "Caprinos", 60000.0)

    def test_validacion_tipo_animal_antibiotico(self):
        with self.assertRaises(ValueError):
            Antibiotico("Penicilina", 450.0, "Equinos", 70000.0)

    def test_factura_composicion_y_valor_total(self):
        factura = Factura(
            fecha=date(2026, 12, 4),
            productos_control=[self.plaga, self.fertilizante],
            antibioticos=[self.antibiotico],
        )
        self.assertEqual(len(factura.productos_control), 2)
        self.assertEqual(len(factura.antibioticos), 1)
        self.assertEqual(factura.valor_total, 85000.0 + 120000.0 + 95000.0)

    def test_cliente_multiples_facturas(self):
        f1 = Factura(date(2026, 11, 1), productos_control=[self.plaga])
        f2 = Factura(date(2026, 12, 4), antibioticos=[self.antibiotico])
        cliente = Cliente(nombre="Carlos Pérez", cedula="1088001122", facturas=[f1, f2])
        self.assertEqual(len(cliente.facturas), 2)

    def test_atributos_obligatorios(self):
        with self.assertRaises(ValueError):
            Cliente(nombre="", cedula="12345")
        with self.assertRaises(ValueError):
            ControlPlagas("", "Plaguicida", 15, 50000.0, 10)


if __name__ == "__main__":
    unittest.main()
# ==============================================================
#  pruebas_unitarias.py  ·  Pruebas automáticas de la lista enlazada
#      python -m unittest pruebas_unitarias -v
# ==============================================================
import unittest

from lista_pasajeros import ListaPasajeros
from pasajero import Pasajero


def lista_base():
    lista = ListaPasajeros()
    lista.ingresar(Pasajero(1005, "Diana", "0923456789", 22, "3C"))
    lista.ingresar(Pasajero(1002, "Ana", "0912345678", 28, "1A"))
    lista.ingresar(Pasajero(1009, "Luis", "0987654321", 35, "7D"))
    lista.ingresar(Pasajero(1004, "Beto", "0934567890", 16, "7E"))
    return lista


class PruebasLista(unittest.TestCase):
    def test_vacia_y_longitud(self):
        vacia = ListaPasajeros()
        self.assertTrue(vacia.esta_vacia())
        self.assertEqual(vacia.longitud(), 0)
        lista = lista_base()
        self.assertFalse(lista.esta_vacia())
        self.assertEqual(lista.longitud(), 4)

    def test_listar_en_orden_de_llegada(self):
        nombres = [p.nombre for p in lista_base().listar()]
        self.assertEqual(nombres, ["Diana", "Ana", "Luis", "Beto"])
        self.assertEqual(ListaPasajeros().listar(), [])

    def test_buscar(self):
        lista = lista_base()
        self.assertEqual(lista.buscar(1009).nombre, "Luis")
        self.assertIsNone(lista.buscar(9999))

    def test_buscar_por_asiento(self):
        lista = lista_base()
        self.assertEqual(lista.buscar_por_asiento("7E").nombre, "Beto")
        self.assertIsNone(lista.buscar_por_asiento("12F"))

    def test_buscar_por_cedula(self):
        lista = lista_base()
        self.assertEqual(lista.buscar_por_cedula("0912345678").nombre, "Ana")
        self.assertIsNone(lista.buscar_por_cedula("0000000000"))

    def test_modificar(self):
        lista = lista_base()
        self.assertTrue(lista.modificar(1009, "Luis A.", 36, "9F"))
        p = lista.buscar(1009)
        self.assertEqual((p.nombre, p.edad, p.asiento), ("Luis A.", 36, "9F"))
        self.assertFalse(lista.modificar(9999, "X", 1, "1A"))

    def test_eliminar_cabeza_medio_final(self):
        lista = lista_base()
        self.assertEqual(lista.eliminar(1005).nombre, "Diana")      # cabeza
        self.assertEqual(lista.eliminar(1009).nombre, "Luis")       # medio
        self.assertEqual(lista.eliminar(1004).nombre, "Beto")       # final
        self.assertEqual(lista.longitud(), 1)
        self.assertEqual([p.nombre for p in lista.listar()], ["Ana"])

    def test_eliminar_inexistente_y_vacia(self):
        lista = lista_base()
        self.assertIsNone(lista.eliminar(9999))
        self.assertEqual(lista.longitud(), 4)
        self.assertIsNone(ListaPasajeros().eliminar(1))

    def test_filtrar_por_clase(self):
        lista = lista_base()
        self.assertEqual([p.nombre for p in lista.filtrar_por_clase("Ejecutiva")], ["Ana"])
        self.assertEqual([p.nombre for p in lista.filtrar_por_clase("Económica")],
                         ["Diana", "Luis", "Beto"])


if __name__ == "__main__":
    unittest.main()

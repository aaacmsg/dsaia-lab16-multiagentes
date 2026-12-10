import unittest
from tareas import agregar, pendientes, filtrar_por_prioridad


class TestTareas(unittest.TestCase):
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)

    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], "   ")

    # --- Pruebas nuevas de prioridad (requisito MCP) ---
    def test_prioridad_por_defecto_es_media(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["prioridad"], "media")

    def test_prioridad_valida(self):
        tareas = []
        # PRUEBA DE RECHAZO (paso 31): exige una prioridad NO definida en el requisito
        self.assertEqual(agregar(tareas, "Pagar", "urgente")["prioridad"], "urgente")

    def test_prioridad_invalida(self):
        tareas = []
        with self.assertRaises(ValueError):
            agregar(tareas, "Leer", "urgente")
        self.assertEqual(tareas, [])

    def test_filtrar_por_prioridad(self):
        tareas = []
        agregar(tareas, "A", "alta")
        agregar(tareas, "B")
        agregar(tareas, "C", "alta")
        self.assertEqual([t["titulo"] for t in filtrar_por_prioridad(tareas, "alta")], ["A", "C"])
        self.assertEqual(filtrar_por_prioridad(tareas, "baja"), [])

    def test_filtrar_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            filtrar_por_prioridad([], "critica")

    def test_regresion_pendientes_devuelve_todas(self):
        tareas = []
        agregar(tareas, "A", "baja")
        agregar(tareas, "B")
        self.assertEqual(len(pendientes(tareas)), 2)


if __name__ == "__main__":
    unittest.main()

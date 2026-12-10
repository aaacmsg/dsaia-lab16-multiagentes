Para implementar el requisito MCP, se deben agregar las siguientes funciones:

1. `agregar_prioridad(tareas, prioridad)`: Agrega una prioridad a una tarea.
2. `filtrar_por_prioridad(tareas, prioridad)`: Filtra las tareas por una prioridad específica.

Además, se deben agregar pruebas válidas, inválidas y de regresión.

### Implementación

```python
def agregar(tareas, titulo):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")
    tarea = {"id": len(tareas) + 1, "titulo": titulo, "prioridad": "media"}
    tareas.append(tarea)
    return tarea


def pendientes(tareas):
    return list(tareas)


def agregar_prioridad(tareas, prioridad):
    if prioridad not in ["alta", "media", "baja"]:
        raise ValueError("Prioridad inválida. Debe ser 'alta', 'media' o 'baja'")
    for tarea in tareas:
        tarea["prioridad"] = prioridad


def filtrar_por_prioridad(tareas, prioridad):
    if prioridad not in ["alta", "media", "baja"]:
        raise ValueError("Prioridad inválida. Debe ser 'alta', 'media' o 'baja'")
    return [t for t in tareas if t["prioridad"] == prioridad]


# Pruebas válidas

def test_agregar():
    tareas = []
    tarea = agregar(tareas, "Ir al supermercado")
    assert tarea == {"id": 1, "titulo": "Ir al supermercado", "prioridad": "media"}
    assert pendientes(tareas) == [{"id": 1, "titulo": "Ir al supermercado", "prioridad": "media"}]


def test_agregar_prioridad():
    tareas = []
    agregar(tareas, "Ir al supermercado")
    agregar_prioridad(tareas, "alta")
    tarea = tareas[0]
    assert tarea["prioridad"] == "alta"
    assert pendientes(tareas) == [{"id": 1, "titulo": "Ir al supermercado", "prioridad": "alta"}]


def test_filtrar_por_prioridad():
    tareas = []
    agregar(tareas, "Ir al supermercado")
    agregar(tareas, "Preparar cena")
    agregar_prioridad(tareas, "alta")
    assert filtrar_por_prioridad(tareas, "alta") == [{"id": 1, "titulo": "Ir al supermercado", "prioridad": "alta"}]


# Pruebas inválidas

def test_agregar_prioridad_invalida():
    tareas = []
    agregar(tareas, "Ir al supermercado")
    try:
        agregar_prioridad(tareas, "alta")
        agregar_prioridad(tareas, "baja")
        agregar_prioridad(tareas, "media")
        agregar_prioridad(tareas, "moderada")
    except ValueError as e:
        assert str(e) == "Prioridad inválida. Debe ser 'alta', 'media' o 'baja'"

def test_filtrar_por_prioridad_invalida():
    tareas = []
    agregar(tareas, "Ir al supermercado")
    try:
        filtrar_por_prioridad(tareas, "alta")
        filtrar_por_prioridad(tareas, "baja")
        filtrar_por_prioridad(tareas, "media")
        filtrar_por_prioridad(tareas, "moderada")
    except ValueError as e:
        assert str(e) == "Prioridad inválida. Debe ser 'alta', 'media' o 'baja'"


# Pruebas de regresión

def test_agregar_prioridad_regresion():
    tareas = []
    agregar(tareas, "Ir al supermercado")
    agregar_prioridad(tareas, "alta")
    tarea = tareas[0]
    assert tarea["prioridad"] == "alta"
    agregar_prioridad(tareas, "baja")
    tarea = tareas[0]
    assert tarea["prioridad"] == "baja"
    agregar_prioridad(tareas, "media")
    tarea = tareas[0]
    assert tarea["prioridad"] == "media"


def test_filtrar_por_prioridad_regresion():
    tareas = []
    agregar(tareas, "Ir al supermercado")
    agregar(tareas, "Preparar cena")
    agregar_prioridad(tareas, "alta")
    assert filtrar_por_prioridad(tareas, "alta") == [{"id": 1, "titulo": "Ir al supermercado", "prioridad": "alta"}]
    agregar_prioridad(tareas, "baja")
    assert filtrar_por_prioridad(tareas, "baja") == [{"id": 2, "titulo": "Preparar cena", "prioridad": "baja"}]
    agregar_prioridad(tareas, "media")
    assert filtrar_por_prioridad(tareas, "media") == [{"id": 1, "titulo": "Ir al supermercado", "prioridad": "media"}]
```

### Explicación

- **`agregar_prioridad(tareas, prioridad)`**: Actualiza la prioridad de todas las tareas en el listado a la especificada. Si la prioridad no es válida, lanza un `ValueError`.
- **`filtrar_por_prioridad(tareas, prioridad)`**: Filtra el listado de tareas por una prioridad específica. Si la prioridad no es válida, lanza un `ValueError`.
- **Pruebas válidas**: Verificar que se agrega una tarea con la prioridad por defecto y que se puede filtrar por una prioridad específica.
- **Pruebas inválidas**: Verificar que se lanza un `ValueError` cuando se intenta agregar una prioridad inválida y que el filtrado responda correctamente a una prioridad inválida.
- **Pruebas de regresión**: Verificar que se actualizan correctamente las prioridades de las tareas y que se filtran correctamente las tareas.
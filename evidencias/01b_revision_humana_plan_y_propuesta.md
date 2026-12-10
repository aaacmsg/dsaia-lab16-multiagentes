# Revisión humana de 01_plan.md y 02_propuesta.md (pasos 15-16)

Contraste contra el requisito obtenido por MCP (`requisito_prioridad`):
"Agregar prioridad alta, media o baja; por defecto media. Rechazar otra prioridad con
ValueError. Crear filtrar_por_prioridad(tareas, prioridad). Conservar agregar(tareas, titulo)
y pendientes(tareas). Agregar pruebas válidas, inválidas y de regresión."

| Elemento a marcar (paso 15) | ¿Aparece en el plan? | Observación |
|---|---|---|
| Contrato de API | Parcial | Conserva `agregar(tareas, titulo)` y `pendientes`, pero **inventa** `agregar_prioridad(tareas, prioridad)`, que no está en el requisito. |
| Prioridades permitidas | Sí | alta, media, baja. |
| Valor por defecto | Sí | "media". |
| Rechazo de valores inválidos | Sí | `ValueError`, pero solo en funciones nuevas: `agregar` no permite indicar prioridad, por lo que no hay nada que validar al crear. |
| Pruebas | Defectuosas | Ver abajo. |

## Problemas detectados (no se aplican tal cual)

1. **El planificador escribió código** aunque su instrucción decía "No escribas código ni inventes requisitos". Los roles no se respetaron: el traspaso a texto no garantiza obediencia.
2. **`agregar_prioridad` cambia la prioridad de TODAS las tareas** de la lista (bucle `for tarea in tareas`), no de una tarea. Es un error funcional y además una función fuera de alcance.
3. **Pruebas que no prueban**: `test_agregar_prioridad_invalida` usa `try/except` sin `fail()`; si no se lanzara `ValueError`, la prueba igual pasaría.
4. **Prueba de regresión con expectativa incorrecta**: tras `agregar_prioridad(tareas, "baja")` ambas tareas quedan en "baja", pero la prueba espera solo la tarea 2.
5. Las pruebas son funciones sueltas con `assert`, no `unittest.TestCase`; `python -m unittest discover` **no las ejecutaría**.
6. El implementador respondió "Gracias por proporcionar la implementación" y copió el código del plan: no hubo implementación independiente.

## Decisión humana

Se toma solo la idea válida (campo `prioridad` con valor por defecto "media", conjunto permitido
y `filtrar_por_prioridad`) y se aplica **manualmente** un cambio acotado:

- `agregar(tareas, titulo, prioridad="media")`: parámetro opcional, por lo que la API antigua sigue funcionando.
- Validación contra `PRIORIDADES = ("alta", "media", "baja")` con `ValueError`.
- `filtrar_por_prioridad(tareas, prioridad)` que también valida su argumento.
- Pruebas `unittest` nuevas: prioridad por defecto, prioridad válida, prioridad inválida al crear,
  filtro, filtro con prioridad inválida; se conservan las 2 pruebas base (regresión).

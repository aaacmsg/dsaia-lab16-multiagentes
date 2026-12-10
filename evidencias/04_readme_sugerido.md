Aquí está el contenido del `README.md` basado en el plan y el código final:

# Proyecto de Tareas

Este proyecto implementa una lista de tareas con funciones para agregar, filtrar y cambiar prioridad. El código está organizado con una lista de prioridades definida y funciones para validar, agregar, pendientes y filtrar tareas.

## Funciones

- `agregar(tareas, titulo, prioridad="media")`: Agrega una tarea a la lista. La prioridad por defecto es "media".
- `pendientes(tareas)`: Devuelve una lista de tareas pendientes.
- `filtrar_por_prioridad(tareas, prioridad)`: Filtra tareas por una prioridad específica.

## Pruebas

### Pruebas válidas

1. **Test de Agregar**:
   - Agrega una tarea y verifica que la lista de pendientes contenga la tarea.
   - Agrega una tarea y una prioridad, y verifica que la tarea tenga la prioridad correcta.

2. **Test de Agregar Prioridad**:
   - Agrega una tarea y una prioridad, y verifica que la tarea tenga la prioridad correcta.

3. **Test de Filtrar por Prioridad**:
   - Agrega varias tareas con diferentes prioridades y filtra por una prioridad específica, y verifica que solo las tareas con esa prioridad están en la lista filtrada.

### Pruebas Inválidas

1. **Test de Agregar Prioridad Inválida**:
   - Lanza un `ValueError` cuando se intenta agregar una prioridad inválida.

2. **Test de Filtrar por Prioridad Inválida**:
   - Lanza un `ValueError` cuando se intenta filtrar por una prioridad inválida.

### Pruebas de Regresión

1. **Test de Agregar Prioridad Regresión**:
   - Actualiza la prioridad de una tarea y verifica que se actualice correctamente.

2. **Test de Filtrar por Prioridad Regresión**:
   - Filtra tareas por una prioridad específica y verifica que solo las tareas con esa prioridad están en la lista filtrada.

## Desarrollo y Versionamiento

Este proyecto está en desarrollo y se actualiza con nuevas funciones y mejoras. Se utilizará la versión 1.0 para este proyecto.

---

Este `README.md` proporciona una visión clara del proyecto, sus funciones, pruebas y cómo manejar la prioridad de tareas.
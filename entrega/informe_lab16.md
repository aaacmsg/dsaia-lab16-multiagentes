# Introducción

En este laboratorio construí un flujo de **tres agentes con roles separados** (Planificador, Implementador y Revisor) y añadí un cuarto agente, el Documentador, como reto. Los agentes se coordinan mediante archivos de evidencia. El requisito de negocio llega por una herramienta **MCP de solo lectura**.

La IA solo **propuso** texto. Los cambios los apliqué yo manualmente en la rama `feat/prioridad`. Después los publiqué en un PR que GitHub Actions validó. Tras el merge a `main`, el job `delivery` generó el artefacto `paquete-lab`. No hubo despliegue.

- **Repositorio de práctica (privado):** `https://github.com/aaacmsg/dsaia-lab16-multiagentes`
- **Pull Request:** #1 "Prioridades con revisión multiagente y CI", fusionado.
- **Modelo local:** `qwen2.5-coder:3b` en Ollama 0.40.21, solo CPU. SDKs: `ollama` 0.6.3 y `mcp` 1.28.0.

**Adaptación técnica.** El enunciado usa `from mcp.server import MCPServer` y `from mcp import Client`. El SDK oficial instalado (`mcp` 1.28.0) no expone esos nombres:

- el servidor de alto nivel es `FastMCP`;
- el cliente en memoria se crea con `create_connected_server_and_client_session`;
- el atributo de error es `isError`.

Usé la API real del SDK. El comportamiento es el que pide el enunciado: una herramienta MCP real, con transporte en memoria y de solo lectura. La adaptación está documentada en el docstring de cada archivo.

# Paso a paso

## Pasos 1 a 7: herramientas, proyecto base, línea base y rama

![Versiones de Python, Git, Ollama y SDKs](../../capturas/lab16/00_versiones.png)

Copié `tareas.py` y `tests/test_tareas.py` exactamente como los da el enunciado. La línea base pasa las 2 pruebas:

![Línea base: 2 pruebas OK](../../capturas/lab16/01_linea_base.png)

Hice el commit base `b487a84`, lo publiqué en `main` en el repositorio privado y creé la rama `feat/prioridad`.

## Pasos 8 a 10: servidor MCP de requisitos y prueba de la herramienta

![mcp_requisitos.py](../../capturas/lab16/code_mcp_requisitos.png)

El paso 9 (MCP Inspector) es opcional. Como el enunciado indica, la prueba principal fue un cliente MCP (`probar_mcp.py`): lista las herramientas, llama a `requisito_prioridad`, comprueba `isError = False` y lee solo los bloques de texto.

![Llamada real a requisito_prioridad por MCP](../../capturas/lab16/02_llamada_mcp.png)

## Pasos 11 a 13: orquestador con roles separados

![multiagentes.py: lectura MCP, roles y fases](../../capturas/lab16/code_multiagentes.png)

Cada rol tiene su propia instrucción de sistema. El traspaso entre roles se hace mediante archivos (`01_plan.md`, `02_propuesta.md` y `03_revision.md`). El Revisor ejecuta un **comando fijo** de pruebas con timeout; nunca ejecuta un comando generado por el modelo. Ningún agente hace commits ni merge.

## Paso 14: modo proponer

![Ejecución del modo proponer (≈17 min en CPU)](../../capturas/lab16/03_modo_proponer.png)

## Pasos 15 y 16: inspección humana del plan y la propuesta

![01_plan.md generado por el Planificador](../../capturas/lab16/code_01_plan.png)

Marqué los elementos que pide el paso 15 y comparé la propuesta con la especificación MCP:

| Elemento | ¿Aparece en el plan? | Observación |
|---|---|---|
| Contrato de API | Parcial | Conserva `agregar` y `pendientes`, pero **inventa** `agregar_prioridad`. |
| Prioridades permitidas | Sí | alta, media y baja. |
| Valor por defecto | Sí | `"media"`. |
| Rechazo de valores inválidos | Sí | Usa `ValueError`, pero `agregar` no permite indicar prioridad, así que no valida nada al crear una tarea. |
| Pruebas | Defectuosas | Ver la lista de problemas. |

Problemas detectados:

1. El Planificador **escribió código**, aunque su instrucción decía "No escribas código ni inventes requisitos".
2. `agregar_prioridad` cambia la prioridad de **todas** las tareas de la lista, no de una.
3. Las pruebas de valores inválidos usan `try/except` sin `fail()`, así que pasarían aunque no se lanzara la excepción.
4. Una prueba de regresión tiene una expectativa incorrecta.
5. Las pruebas son funciones sueltas, no `unittest.TestCase`, y `unittest discover` no las ejecutaría.
6. El Implementador respondió "Gracias por proporcionar la implementación" y **copió** el código del plan. No hubo trabajo independiente.

Por todo esto **no apliqué la propuesta tal cual**. No ejecuté ningún comando sugerido por el modelo. El detalle está en `evidencias/01b_revision_humana_plan_y_propuesta.md`.

## Pasos 17 y 18: cambios acotados aplicados manualmente

Tomé solo la idea válida y la implementé a mano:

- `agregar(tareas, titulo, prioridad="media")`: el parámetro es opcional, así que la API anterior sigue funcionando.
- Validación de la prioridad con `ValueError`.
- Nueva función `filtrar_por_prioridad`.

![tareas.py final](../../capturas/lab16/code_tareas.png)

![tests/test_tareas.py: 2 pruebas base y 6 nuevas](../../capturas/lab16/code_tests.png)

Agregué **6 pruebas nuevas** (el mínimo era 3) y conservé las 2 de base:

- prioridad por defecto,
- prioridad válida,
- prioridad inválida (y que la lista queda sin cambios),
- filtro,
- filtro con prioridad inválida,
- regresión de `pendientes`.

![Pruebas después: 8/8 OK](../../capturas/lab16/05_pruebas_despues.png)

![git diff de tareas.py y tests](../../capturas/lab16/05b_git_diff.png)

## Paso 19: modo revisar, confrontado con la evidencia

![Modo revisar: exit code de las pruebas = 0](../../capturas/lab16/06_modo_revisar.png)

![03_revision.md](../../capturas/lab16/code_03_revision.md.png)

Confirmé manualmente lo que afirma el Revisor. Sus afirmaciones son ciertas: la prioridad por defecto es `media`, existe `filtrar_por_prioridad`, hay manejo de errores y las pruebas pasan con exit code 0 y 8/8 OK.

Sin embargo, **la revisión es superficial**:

- no menciona la seguridad;
- no cita cuántas pruebas se ejecutaron;
- no señala ningún faltante, pese a que su instrucción pedía buscarlos.

Por eso la tomé como opinión y no como aprobación. La aprobación se basa en las pruebas reales y en mi revisión del diff.

## Paso 32 (reto): cuarto agente Documentador

Añadí el modo `documentar`. Recibe `01_plan.md` y el código aprobado, y **solo sugiere** un README en `04_readme_sugerido.md`, sin escribir en el repositorio.

![Ejecución del Documentador](../../capturas/lab16/06b_modo_documentar.png)

![04_readme_sugerido.md](../../capturas/lab16/code_04_readme.png)

Hallazgo: la descripción de funciones es correcta, pero el Documentador **describió pruebas que no existen** (por ejemplo, "Test de Agregar Prioridad Regresión"), copiadas del plan erróneo. Esto confirma que su texto necesita revisión antes de usarse. Por eso no se publicó como `README.md`.

## Pasos 20 a 23: control de seguridad, .gitignore, workflow y verificación previa

![.github/workflows/ci.yml](../../capturas/lab16/code_ci.png)

![Control de seguridad, pruebas, git status y git diff --check](../../capturas/lab16/09_control_seguridad.png)

La búsqueda de claves, tokens, `eval`, `exec` y `os.system` solo encontró `subprocess` en el Revisor. Ese `subprocess` ejecuta un comando fijo con timeout. No hay datos personales.

`.gitignore` excluye `__pycache__/`, `*.pyc`, `.venv/` y `.env`. `git diff --check` no reporta problemas.

## Pasos 24 a 27: publicación, PR, diff y checks

![Push de feat/prioridad](../../capturas/lab16/09b_push.png)

La descripción del PR incluye el objetivo, el requisito MCP, enlaces internos a las evidencias, las pruebas ejecutadas, los riesgos y un checklist. No incluye credenciales.

![PR #1: descripción](../../capturas/lab16/06_pr_descripcion.jpg)

![Files changed: tareas.py](../../capturas/lab16/07a_files_changed_tareas.jpg)

![Files changed: tests/test_tareas.py](../../capturas/lab16/07b_files_changed_tests.jpg)

En el PR, el job `test` pasa y `delivery` se **omite**, porque solo corre después de un push a `main`:

![Check del PR: test OK, delivery omitido](../../capturas/lab16/08_check_pr_test_ok_delivery_omitido.jpg)

## Paso 31: prueba de rechazo

Modifiqué temporalmente `test_prioridad_valida` para exigir la prioridad `"urgente"`, que no está definida (commit `9e5b92c`). La prueba falla en local y en el PR. El job `test` queda en rojo y el PR muestra "Some checks were not successful".

![Fallo local](../../capturas/lab16/10_rechazo_local.png)

![Log del job test en GitHub Actions](../../capturas/lab16/10a_ci_fallo_log.jpg)

![PR bloqueado por check en rojo](../../capturas/lab16/10b_pr_check_rojo.jpg)

Restauré la versión correcta con `git revert` (commit `2c76c90`). Las pruebas volvieron a 8/8 en local y el check volvió a verde.

![Versión restaurada: 8/8 OK](../../capturas/lab16/10c_restaurado.png)

**Por qué CI bloqueó la aceptación lógica.** La prueba alterada exige un comportamiento que contradice el requisito MCP: "Rechazar otra prioridad con ValueError". La implementación correcta rechaza `"urgente"`, por lo que la prueba falla y el job `test` termina con código 1. El PR queda marcado como no exitoso. CI no "sabe" cuál de los dos está mal; solo detecta que código y pruebas no concuerdan. La persona decide revisando el requisito: aquí la prueba era la incorrecta.

## Pasos 28 y 29: revisión cruzada simulada y merge

No tenía otra pareja disponible, así que simulé la revisión cruzada con una lista de control de otra persona y la dejé como comentario en el PR. La revisión cubre:

- el requisito,
- si las pruebas pueden fallar (lo demuestra la prueba de rechazo),
- que el código de la IA no se aplicó sin revisar,
- que no hay secretos,
- los permisos del workflow,
- el estado de CI.

![Commits del PR (incluido el check rojo de la prueba de rechazo) y revisión cruzada](../../capturas/lab16/11_revision_cruzada_commits.jpg)

![PR con todos los checks en verde, listo para decidir](../../capturas/lab16/12_pr_checks_verde.jpg)

**Decisión:** hice el merge. El alcance era correcto, las pruebas estaban en verde y hubo revisión humana.

## Paso 30: entrega sin despliegue

Después del merge, el push a `main` ejecutó `test` y luego `delivery`, que publicó el artefacto `paquete-lab` (447 bytes, con `tareas.py`). Lo descargué con `gh run download`.

![Run en main: test, delivery y artefacto paquete-lab](../../capturas/lab16/13_main_delivery_artefacto.jpg)

![Artefacto descargado e historial de main](../../capturas/lab16/14_artefacto_historial.png)

**Empaquetar no es desplegar.** `delivery` solo compila y copia `tareas.py` en un archivo descargable que GitHub guarda temporalmente. Nada se instaló ni se ejecutó en un servidor, y ningún usuario recibe el cambio. Un despliegue a producción necesitaría un entorno destino, credenciales, aprobación y monitoreo. Este laboratorio evita todo eso a propósito.

# Reflexión (≤ 200 palabras)

- **Planificador:** leyó el requisito por MCP y propuso pasos y pruebas, aunque desobedeció la instrucción e inventó una función.
- **Implementador:** debía proponer el código, pero copió el plan con sus errores.
- **Revisor:** ejecutó un comando de pruebas fijo y opinó sin detectar faltantes.
- **Documentador:** sugirió un README que incluía pruebas inexistentes.
- **MCP:** entregó una especificación aprobada, de solo lectura, que sirvió de referencia común para comparar todo lo demás.
- **CI:** automatizó la verificación determinista. Ejecutó las pruebas en cada push del PR, bloqueó la prueba de rechazo y, solo tras el merge a `main`, empaquetó el artefacto con un token de solo lectura.
- **La persona:** descartó las propuestas defectuosas, escribió el cambio y las pruebas, revisó el diff y la seguridad, interpretó el fallo de CI, restauró la prueba y decidió el merge.

El límite está claro: los agentes no escriben en el repositorio, no ejecutan comandos arbitrarios y no aprueban nada. Su texto es un insumo, no una autoridad.

# Preguntas de reflexión

**1. ¿Por qué son tres agentes y no simplemente tres prompts escritos sin roles ni traspasos?**
Porque cada agente tiene una responsabilidad, una instrucción de sistema y unas entradas propias, y su salida queda guardada como un artefacto revisable antes de pasar al siguiente. Eso separa funciones (planificar, implementar, verificar), limita lo que cada uno ve y puede hacer, y permite detectar en qué etapa se introdujo un error. Aquí vi que el error nació en el plan y se propagó al Implementador. Además, el Revisor recibe evidencia real (las pruebas ejecutadas) y no solo texto. Tres prompts sueltos mezclarían los roles y no dejarían trazabilidad ni puntos de control.

**2. ¿Qué información obtiene el Planificador por MCP y por qué se mantiene de solo lectura?**
Obtiene el requisito de negocio aprobado:

- prioridades alta, media y baja, con media por defecto;
- `ValueError` para cualquier otro valor;
- `filtrar_por_prioridad`;
- conservar la API;
- pruebas válidas, inválidas y de regresión.

Es de solo lectura porque es la **fuente de verdad**. Ni el modelo ni un texto inyectado deben poder modificarla. Así se reduce la superficie de ataque y se cumple el mínimo privilegio. Además, su salida es un dato externo y no tiene autoridad para ordenar acciones.

**3. ¿Qué debe hacer el desarrollador si Implementador y Revisor discrepan?**
No elegir al agente "más convincente". Debe volver al requisito MCP y a la evidencia determinista: ejecutar las pruebas, leer el diff y, si falta un caso, escribir una prueba que resuelva la duda. Después corrige el código o la prueba, vuelve a ejecutar el modo revisar y documenta la decisión. Si el requisito es ambiguo, lo aclara con quien lo aprobó, no con el modelo.

**4. ¿Qué valida CI realmente y qué no puede garantizar una prueba verde?**
CI valida que, en un entorno limpio (Ubuntu, Python 3.12), el código del commit pasa **las pruebas que existen**. La prueba de rechazo lo demostró: el check en rojo bloqueó el PR. Una prueba verde no garantiza que las pruebas estén bien escritas ni que cubran todos los casos, que el requisito se haya interpretado bien, que no haya problemas de seguridad o rendimiento, ni que la documentación sea correcta. Tampoco garantiza que el cambio funcione en otros entornos.

**5. ¿Qué diferencia existe entre PR, merge, entrega de artefacto y despliegue a producción?**
- **PR:** una propuesta de cambio aislada en una rama, para revisar y para que CI la valide.
- **Merge:** la decisión humana de integrar esa rama en `main`.
- **Entrega de artefacto:** después del merge, `delivery` empaqueta el resultado (`paquete-lab`) como un archivo descargable y versionado.
- **Despliegue a producción:** instalar ese paquete en un entorno real, donde los usuarios lo usan. Requiere credenciales, aprobación y monitoreo, y **no** se hizo en este laboratorio.

**6. ¿Qué permisos no debe otorgar el laboratorio a un agente o a `GITHUB_TOKEN`?**
**A los agentes:**

- escribir en el repositorio,
- hacer commits, push o merge,
- ejecutar comandos de shell generados por el modelo,
- acceder a secretos, a `.env` o a datos personales,
- conectarse por MCP a banca, correo o producción,
- modificar la herramienta MCP.

**A `GITHUB_TOKEN`:** solo `contents: read`. No debe tener permisos de escritura sobre contenido, PRs, issues, paquetes, despliegues o secretos. El job `delivery` no debe ejecutarse en PRs y no se usan tokens personales en el workflow.

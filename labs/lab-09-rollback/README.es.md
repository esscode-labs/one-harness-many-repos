# Laboratorio 9: Planificar y verificar un rollback

Lección 9 del curso «Una configuración, muchos repos». Unos 9 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí habla con un servidor ni con una red. Todos los datos son sintéticos (el estudio ficticio Ironbark Works y sus 12 repos).

## Tarea

Datos: `data/fixtures/fleet/lab-09/` (las respuestas esperadas las usa solo la comprobación). Escribes `rollback_plan` y `verify_rollback` en `rollback.py`.

1. Lee las tres acciones: restore, skip, conflict.
2. Completa `rollback_plan(log, current)`: primero lo último que se aplicó.
3. Completa `verify_rollback(before, current)`.
4. Ejecuta `python -m checks lab-09`.

## Resultado esperado

La comprobación imprime `PASS lab-09`. Si falla, nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-09
```

La respuesta de referencia está en `solutions/lab-09-rollback/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.

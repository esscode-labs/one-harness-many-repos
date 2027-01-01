# Laboratorio 11: Un rastro de auditoría encadenado

Lección 11 del curso «Una configuración, muchos repos». Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí habla con un servidor ni con una red. Todos los datos son sintéticos (el estudio ficticio Ironbark Works y sus 12 repos).

## Tarea

Datos: `data/fixtures/fleet/lab-11/` (las respuestas esperadas las usa solo la comprobación). Escribes `append`, `verify` y `unapproved` en `audit_trail.py`.

1. Lee cómo se construyen seq, prev y hash.
2. Completa `append(log, entry)`: devuelve una lista nueva.
3. Completa `verify(log)` y `unapproved(log)`.
4. Ejecuta `python -m checks lab-11`.

## Resultado esperado

La comprobación imprime `PASS lab-11`. Si falla, nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-11
```

La respuesta de referencia está en `solutions/lab-11-audit-trail/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.

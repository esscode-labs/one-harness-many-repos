# Laboratorio 7: Versionar un cambio de la configuración base

Lección 7 del curso «Una configuración, muchos repos». Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí habla con un servidor ni con una red. Todos los datos son sintéticos (el estudio ficticio Ironbark Works y sus 12 repos).

## Tarea

Datos: `data/fixtures/fleet/lab-07/` (las respuestas esperadas las usa solo la comprobación). Escribes `diff_baseline`, `next_version` y `needs_approval` en `versions.py`.

1. Lee las cadenas de cambio y las dos preguntas: si rompe un repo que pasaba y si afloja la protección.
2. Completa `diff_baseline(old, new)`.
3. Completa `next_version` y `needs_approval`.
4. Ejecuta `python -m checks lab-07`.

## Resultado esperado

La comprobación imprime `PASS lab-07`. Si falla, nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-07
```

La respuesta de referencia está en `solutions/lab-07-versions/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.

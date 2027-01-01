# Laboratorio 10: Excepciones con aprobador y fecha de fin

Lección 10 del curso «Una configuración, muchos repos». Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí habla con un servidor ni con una red. Todos los datos son sintéticos (el estudio ficticio Ironbark Works y sus 12 repos).

## Tarea

Datos: `data/fixtures/fleet/lab-10/` (las respuestas esperadas las usa solo la comprobación). Escribes `lint_exception` y `remaining` en `waivers.py`.

1. Lee los ocho códigos que invalidan una excepción.
2. Completa `lint_exception(exc, today)`.
3. Completa `remaining(findings, exceptions, today)`: solo una excepción válida exime un hallazgo.
4. Ejecuta `python -m checks lab-10`.

## Resultado esperado

La comprobación imprime `PASS lab-10`. Si falla, nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-10
```

La respuesta de referencia está en `solutions/lab-10-waivers/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.

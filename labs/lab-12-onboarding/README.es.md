# Laboratorio 12: Incorporar un repo en una hora

Lección 12 del curso «Una configuración, muchos repos». Unos 9 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí habla con un servidor ni con una red. Todos los datos son sintéticos (el estudio ficticio Ironbark Works y sus 12 repos).

## Tarea

Datos: `data/fixtures/fleet/lab-12/` (las respuestas esperadas las usa solo la comprobación). Escribes `onboard_gaps` y `onboard_plan` en `onboard.py`.

1. Lee los siete códigos de brecha y el orden fijo de los pasos.
2. Completa `onboard_gaps(state)`.
3. Completa `onboard_plan(gaps, minutes)`: orden, total y si cabe en 60 minutos.
4. Ejecuta `python -m checks lab-12`.

## Resultado esperado

La comprobación imprime `PASS lab-12`. Si falla, nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-12
```

La respuesta de referencia está en `solutions/lab-12-onboarding/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.

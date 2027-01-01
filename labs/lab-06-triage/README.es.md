# Laboratorio 6: Ordenar los repos con deriva

Lección 6 del curso «Una configuración, muchos repos». Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí habla con un servidor ni con una red. Todos los datos son sintéticos (el estudio ficticio Ironbark Works y sus 12 repos).

## Tarea

Datos: `data/fixtures/fleet/lab-06/` (las respuestas esperadas las usa solo la comprobación). Escribes `severity`, `rank_repos` y `fleet_summary` en `triage.py`.

1. Lee los cuatro niveles de gravedad y el orden.
2. Completa `severity(code)`.
3. Completa `rank_repos` y `fleet_summary`.
4. Ejecuta `python -m checks lab-06`.

## Resultado esperado

La comprobación imprime `PASS lab-06`. Si falla, nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-06
```

La respuesta de referencia está en `solutions/lab-06-triage/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.

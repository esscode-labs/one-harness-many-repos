# Laboratorio 13: Proyecto final: auditar la flota y desplegar un cambio

Lección 13 del curso «Una configuración, muchos repos». Unos 16 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí habla con un servidor ni con una red. Todos los datos son sintéticos (el estudio ficticio Ironbark Works y sus 12 repos).

## Tarea

Datos: `data/fixtures/fleet/lab-13/` (las respuestas esperadas las usa solo la comprobación). Escribes `checkpoint1` y `checkpoint2` en `fleet.py`.

1. Lee el estado y el resultado de los dos puntos de control en el archivo de partida.
2. Punto de control 1: audita los 12 repos (hallazgos, secretos, excepciones, orden, resumen).
3. Punto de control 2: planifica el despliegue de la nueva configuración base, decide después de la primera oleada, planifica el rollback y escribe el registro de auditoría.
4. Ejecuta `python -m checks lab-13`. La meta es `100/100`.
5. Ejecuta `python -m checks lab-13`.

## Resultado esperado

La comprobación imprime `PASS lab-13`. Si falla, nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-13
```

La respuesta de referencia está en `solutions/lab-13-capstone/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.

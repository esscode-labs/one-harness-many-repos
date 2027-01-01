# Laboratorio 2: Elegir la capa de un ajuste

Lección 2 del curso «Una configuración, muchos repos». Unos 8 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí habla con un servidor ni con una red. Todos los datos son sintéticos (el estudio ficticio Ironbark Works y sus 12 repos).

## Tarea

Datos: `data/fixtures/fleet/lab-02/` (las respuestas esperadas las usa solo la comprobación). Escribes `classify` y `misplaced` en `layers.py`.

1. Lee las cuatro capas y el orden de las reglas.
2. Completa `classify(setting)`: un ajuste que guarda un secreto nunca se almacena.
3. Completa `misplaced(placed, settings)`: las claves ordenadas que están en la capa equivocada.
4. Ejecuta `python -m checks lab-02`.

## Resultado esperado

La comprobación imprime `PASS lab-02`. Si falla, nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-02
```

La respuesta de referencia está en `solutions/lab-02-layers/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.

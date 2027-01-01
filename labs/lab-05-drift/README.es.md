# Laboratorio 5: Encontrar la deriva en un repo

Lección 5 del curso «Una configuración, muchos repos». Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí habla con un servidor ni con una red. Todos los datos son sintéticos (el estudio ficticio Ironbark Works y sus 12 repos).

## Tarea

Datos: `data/fixtures/fleet/lab-05/` (las respuestas esperadas las usa solo la comprobación). Escribes `drift` en `drift.py`.

1. Lee los diez códigos de hallazgo del archivo de partida.
2. Completa `drift(expected, actual)`.
3. Compara las versiones como números: 2.10 es mayor que 2.9.
4. Ejecuta `python -m checks lab-05`.

## Resultado esperado

La comprobación imprime `PASS lab-05`. Si falla, nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-05
```

La respuesta de referencia está en `solutions/lab-05-drift/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.

# Laboratorio 1: Revisar el inventario de la flota

Lección 1 del curso «Una configuración, muchos repos». Unos 9 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí habla con un servidor ni con una red. Todos los datos son sintéticos (el estudio ficticio Ironbark Works y sus 12 repos).

## Tarea

Datos: `data/fixtures/fleet/lab-01/` (las respuestas esperadas las usa solo la comprobación). Escribes `inventory_lint` y `coverage` en `inventory.py`.

1. Lee los campos del registro y los cinco códigos del archivo de partida.
2. Completa `inventory_lint(records)`: cadenas `repo:CODE` ordenadas.
3. Completa `coverage(records)`: totales y un conteo por cada nivel válido.
4. Ejecuta `python -m checks lab-01`.

## Resultado esperado

La comprobación imprime `PASS lab-01`. Si falla, nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-01
```

La respuesta de referencia está en `solutions/lab-01-inventory/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.

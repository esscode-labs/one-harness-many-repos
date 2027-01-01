# Laboratorio 8: Planificar un despliegue gradual

Lección 8 del curso «Una configuración, muchos repos». Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí habla con un servidor ni con una red. Todos los datos son sintéticos (el estudio ficticio Ironbark Works y sus 12 repos).

## Tarea

Datos: `data/fixtures/fleet/lab-08/` (las respuestas esperadas las usa solo la comprobación). Escribes `plan_waves`, `gate_wave` y `untouched` en `waves.py`.

1. Lee las reglas de las oleadas: los repos congelados se omiten y los críticos nunca van en la primera.
2. Completa `plan_waves(repos, sizes)`.
3. Completa `gate_wave` (sin resultados significa detener) y `untouched`.
4. Ejecuta `python -m checks lab-08`.

## Resultado esperado

La comprobación imprime `PASS lab-08`. Si falla, nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-08
```

La respuesta de referencia está en `solutions/lab-08-waves/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.

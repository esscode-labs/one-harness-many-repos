# Laboratorio 3: Combinar la configuración base con ajustes del repo

Lección 3 del curso «Una configuración, muchos repos». Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí habla con un servidor ni con una red. Todos los datos son sintéticos (el estudio ficticio Ironbark Works y sus 12 repos).

## Tarea

Datos: `data/fixtures/fleet/lab-03/` (las respuestas esperadas las usa solo la comprobación). Escribes `effective` y `violations` en `merge.py`.

1. Lee cómo funcionan los tres bloqueos (`hooks.<id>`, `deny`, `checks.<name>`).
2. Completa `effective(baseline, *overrides)`: aplica los ajustes en orden y omite lo que un bloqueo rechaza.
3. Completa `violations(...)`: las cadenas ordenadas de lo que se omitió.
4. Ejecuta `python -m checks lab-03`.

## Resultado esperado

La comprobación imprime `PASS lab-03`. Si falla, nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-03
```

La respuesta de referencia está en `solutions/lab-03-merge/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.

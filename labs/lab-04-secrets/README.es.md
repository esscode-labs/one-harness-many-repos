# Laboratorio 4: Mantener los secretos fuera de la configuración compartida

Lección 4 del curso «Una configuración, muchos repos». Unos 9 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí habla con un servidor ni con una red. Todos los datos son sintéticos (el estudio ficticio Ironbark Works y sus 12 repos).

## Tarea

Datos: `data/fixtures/fleet/lab-04/` (las respuestas esperadas las usa solo la comprobación). Escribes `find_secrets` y `redact` en `secrets_scan.py`.

1. Lee los dos códigos, LITERAL y SHAPE, y cómo se ve una referencia.
2. Completa `find_secrets(config)`: recorre diccionarios y listas y devuelve cadenas `path:CODE`.
3. Completa `redact(config)`: una copia donde se reemplazan los valores encontrados; nunca imprimas un valor secreto.
4. Ejecuta `python -m checks lab-04`.

## Resultado esperado

La comprobación imprime `PASS lab-04`. Si falla, nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-04
```

La respuesta de referencia está en `solutions/lab-04-secrets/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.

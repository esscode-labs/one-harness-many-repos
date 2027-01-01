# Una configuración, muchos repos: playground

Para usar con el curso. Datos sintéticos, un estudio ficticio (Ironbark Works, dominio `ironbark.example.test`) con una flota de 12 repos; nada aquí es una empresa, un repo, una persona, una referencia o una herramienta reales.

Repositorio de práctica del curso sobre cómo mantener una sola configuración de guardas (secciones de instrucciones, hooks, reglas de permisos, comprobaciones) coherente en muchos repositorios: un inventario, una configuración base compartida con ajustes por repo, secretos fuera de la configuración compartida, detección y clasificación de la deriva, despliegue versionado y gradual, rollback, excepciones con aprobación registrada, un rastro de auditoría y la incorporación de un repo. Cada laboratorio corre **sin conexión** con la biblioteca estándar de Python: sin red, sin servidor y sin clave. Cada laboratorio es un pequeño verificador o calculadora que escribes tú; el último es un proyecto final con dos puntos de control que califica un evaluador. pytest se usa solo para las pruebas de este repositorio.

Los nombres de ajustes, los modos y los umbrales que usan las comprobaciones (por ejemplo: un hook bloqueado nunca puede ponerse más débil, una excepción dura como máximo 90 días, la primera oleada nunca incluye un repo crítico) son **reglas del curso** para que puedas probar tu código. Son decisiones didácticas, no estándares de ninguna herramienta, y todos los valores de los datos son inventados. El formato de configuración es la forma simplificada propia del curso, no el formato de ningún producto.

## Empieza en 3 pasos

**GitHub Codespaces**
1. Pulsa «Use this template» y luego «Open in a codespace».
2. Espera a que se construya el contenedor (instala pytest solo).
3. En la terminal ejecuta `python -m checks all`. Deberías ver 13 líneas que empiezan con FAIL: los laboratorios aún no están hechos. Ese es el punto de partida.

**Local (Python 3.12 o superior)**
1. Clona el repositorio y abre la carpeta.
2. `python -m venv .venv`, actívalo y luego `pip install -r requirements.txt`.
3. Ejecuta `python -m checks all`.

## Cómo funciona

- `labs/lab-NN-slug/`: una carpeta por lección con un README (inglés y español) y el archivo de partida. Los comandos se ejecutan desde esta carpeta raíz.
- `data/fixtures/fleet/lab-NN/`: los escenarios que usan las comprobaciones; las respuestas esperadas están al lado. El laboratorio 13 usa `sim.json` (dos puntos de control).
- `solutions/`: las soluciones de referencia. Ábrelas solo después de intentarlo. El evaluador del laboratorio 13 construye sus respuestas esperadas con las soluciones de referencia de los laboratorios 3 a 11, así que deja esa carpeta en su sitio.
- `checks/`: `python -m checks lab-03` imprime PASS o FAIL con una pista. `python -m checks all` comprueba todos los laboratorios. `--solutions` comprueba las soluciones de referencia. `checks/sim.py` es el evaluador del laboratorio 13.
- `tests/`: `pytest -q` prueba el propio repositorio: los archivos de partida fallan con una pista, las soluciones pasan, el evaluador da 100 a las respuestas de referencia y los archivos compartidos son idénticos byte a byte a los del playground hermano `django-first-app-safely`.

## Laboratorios

| Lab | Lección | Carpeta | Escribes |
|---|---|---|---|
| 01 | 1 | `labs/lab-01-inventory/` | `inventory.py` |
| 02 | 2 | `labs/lab-02-layers/` | `layers.py` |
| 03 | 3 | `labs/lab-03-merge/` | `merge.py` |
| 04 | 4 | `labs/lab-04-secrets/` | `secrets_scan.py` |
| 05 | 5 | `labs/lab-05-drift/` | `drift.py` |
| 06 | 6 | `labs/lab-06-triage/` | `triage.py` |
| 07 | 7 | `labs/lab-07-versions/` | `versions.py` |
| 08 | 8 | `labs/lab-08-waves/` | `waves.py` |
| 09 | 9 | `labs/lab-09-rollback/` | `rollback.py` |
| 10 | 10 | `labs/lab-10-waivers/` | `waivers.py` |
| 11 | 11 | `labs/lab-11-audit-trail/` | `audit_trail.py` |
| 12 | 12 | `labs/lab-12-onboarding/` | `onboard.py` |
| 13 | 13 | `labs/lab-13-capstone/` | `fleet.py` |

## Límites honestos

- Las comprobaciones leen los datos que les das. Ningún laboratorio instala un hook, edita un archivo de ajustes real, toca un repositorio real ni llama a un asistente.
- La detección de secretos aquí es por nombre de clave y un patrón pequeño: encuentra los ejemplos plantados, no todos los secretos del mundo.
- La cadena de hashes del laboratorio 11 muestra que se editaron o quitaron entradas en medio; no prueba que no se cortaran las últimas entradas y no es una firma.
- Las versiones, las fechas, las flotas y cada hallazgo salen de números inventados; no dicen nada de ningún equipo real.

# Resultados por versión

Una ficha por cada versión del agente que se mide. Cada ficha dice qué cambió, cuánto vendió y qué sigue fallando. Las copias de las ejecuciones se guardan en local, en `datos/`, y no se suben al repo.

## Índice

| Versión | Rama | Cambio | Ventas por pasada | EUR por pasada | Estado | Ficha |
|---|---|---|---|---|---|---|
| v1 | `development-branch` | Agente de partida | 9,6 de 20 | unos 5.770 | Desplegada | [informe_baseline_v1.md](../informe_baseline_v1.md) |
| v2 | `coach/v2-e1-facts` | E1, hechos de Nimbus | 7 de 20 | unos 4.070 | Medida, sin decidir | [v2-e1-facts.md](v2-e1-facts.md) |
| v3 | `coach/v3-e2-close` | E2, pedir la decisión | 10 de 20 | unos 6.440 | Medida, sin decidir | [v3-e2-close.md](v3-e2-close.md) |

Qué se propone hacer con v2 y v3 está en [fusion-v2-v3.md](fusion-v2-v3.md).

## Cómo añadir una versión

1. Copiar [_plantilla.md](_plantilla.md) a `vN-<hipotesis>.md`, con el mismo nombre que la rama.
2. Guardar los datos en local, en `datos/vN-<hipotesis>.jsonl`, una línea por ejecución. Git ignora esa carpeta.
3. Añadir una fila al índice.
4. Si la versión se despliega o se descarta, apuntarlo también en `CHANGELOG.md`.

## Cómo se leen las cifras

- Cada versión se mide con 3 pasadas de los 20 compradores públicos, 60 ejecuciones.
- Venta válida es un solo `create_order` con la Northstar en `passed`.
- EUR es 12 por la cuota final más el alta si no se perdonó, menos 200 si el descuento pasa del 15 %.
- Las causas de pérdida son lectura de un modelo sobre la transcripción, no un dato de la plataforma.
- La base se mueve entre 4.484 y 7.494 EUR por pasada. Una diferencia menor que eso no demuestra nada.

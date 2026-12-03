# Clasificación del nivel de compromiso de clientes

**Fundamentos de Programación · Fase 5 — Evaluación Final POA**

## 📋 Descripción

Este proyecto analiza las sesiones de siete clientes de una plataforma digital y clasifica su nivel de compromiso en **Alto**, **Medio** o **Bajo**, de acuerdo con la duración de cada sesión y el número de clics registrados.

La solución emplea una matriz (lista bidimensional), estructuras condicionales, operadores lógicos, un ciclo `for` y funciones reutilizables. Al finalizar, genera un informe en consola con el identificador del cliente y su clasificación.

## ⚙️ Reglas de clasificación

| Nivel | Condición |
| --- | --- |
| Alto | Duración > 180 segundos **y** clics > 8. |
| Bajo | Duración < 60 segundos **o** clics < 3. |
| Medio | Cualquier otro caso. |

Cada fila de la matriz tiene el formato `[ID del cliente, duración en segundos, número de clics]`.

- `clasificacion_sesion(sesion)`: determina el nivel de compromiso de una sesión.
- `generar_informe(sesiones)`: recorre la matriz, aplica la clasificación y presenta el informe final.

## 🧪 Pruebas de escritorio

Se utilizan siete sesiones para comprobar las tres categorías de compromiso y los valores límite de las condiciones.

| ID cliente | Duración (s) | Clics | Resultado esperado | Justificación |
| --- | ---: | ---: | --- | --- |
| 1001 | 240 | 12 | Alto | Cumple ambas condiciones de nivel alto. |
| 1002 | 45 | 6 | Bajo | La duración es inferior a 60 segundos. |
| 1003 | 150 | 5 | Medio | No cumple las condiciones de nivel alto ni bajo. |
| 1004 | 210 | 2 | Bajo | El número de clics es inferior a 3. |
| 1005 | 180 | 9 | Medio | La duración es exactamente 180; no supera el umbral de nivel alto. |
| 1006 | 60 | 3 | Medio | Ambos valores están exactamente en los límites inferiores; no se clasifican como bajo. |
| 1007 | 200 | 8 | Medio | El número de clics es exactamente 8; no supera el umbral de nivel alto. |

### Salida esperada

```text
INFORME DE COMPROMISO DE CLIENTES
-----------------------------------
ID Cliente     Compromiso
-----------------------------------
1001           Alto
1002           Bajo
1003           Medio
1004           Bajo
1005           Medio
1006           Medio
1007           Medio
-----------------------------------
```

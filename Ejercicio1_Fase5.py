# Requisito 1:
"""
Almacenar un minimo de cinco sesiones
en una matriz.

Estructura:
[ID, Duracion de sesiones en segundos, numero de clics]
"""

sesiones = [
    [1001, 240, 12],
    [1002, 45, 6],
    [1003, 150, 5],
    [1004, 210, 2],
    [1005, 180, 9],
    [1006, 60, 3],
    [1007, 200, 8]
]

# Requisito 2:
"""
Implementacion de la funcion
que clasifica el nivel de compromiso
"""

def clasificacion_sesion(sesion):

    """
    Funcion para clasificar sesion
    de acuerdo a la logica de negocio.
    """
    id_sesion = sesion[0]
    duracion_sesion = sesion[1]
    clics_sesion = sesion[2]

    compromiso = None

    if duracion_sesion > 180 and clics_sesion > 8:
        compromiso = "Alto"
    elif duracion_sesion < 60 or clics_sesion < 3:
        compromiso = "Bajo"
    else:
        compromiso = "Medio"

    return compromiso

# Requisito 3:
"""
Recorrido de la matriz con ciclo for
para evaluar cada sesion de la matriz.
"""
for sesion in sesiones:
    print(clasificacion_sesion(sesion))


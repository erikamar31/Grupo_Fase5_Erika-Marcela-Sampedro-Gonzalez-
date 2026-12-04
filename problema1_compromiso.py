sesiones = [
    ["CLI-01", 240, 12],
    ["CLI-02", 40, 10],
    ["CLI-03", 120, 5],
    ["CLI-04", 200, 2],
    ["CLI-05", 190, 9],
]


def evaluar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo" 
    else:
        return "Medio"


def generar_informe(matriz_sesiones):
   print("--- INFORME DE NIVEL DE COMPROMISO ---")
   for sesion in matriz_sesiones:
       id_cliente = sesion[0]
       duracion = sesion[1]
       clics = sesion[2]
       clasificacion = evaluar_compromiso(duracion, clics)
       print("ID Cliente:", id_cliente, "| clasificacion:", clasificacion)


generar_informe(sesiones)
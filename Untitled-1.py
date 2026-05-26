matriz =[["Jefferson", 7, 8, 9, 6, 10],
    ["Leidy", 9, 9, 8, 8, 9],
    ["Sofia", 6, 8, 5, 8, 8],
    ["Matias", 9, 9, 9, 8, 9]]


# Función para calcular total y clasificación
def calcular_horas(recurso):
    
    nombre = recurso[0]
    horas = recurso[1:]
    
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar o Inferior"

    return nombre, total, clasificacion


# Recorrer la matriz y mostrar resultados
for recurso in matriz:
    
    nombre, total, clasificacion = calcular_horas(recurso)

    print("Nombre:", nombre)
    print("Total de horas:", total, )
    print("Clasificación:", clasificacion)
    print("-----------------------------")
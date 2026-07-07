##Número de alumnos: 7
##Aprobados: 5
##Reprobados: 2
##Calificación más alta: 100
##Promedio: 72.85
##90 ,40,85,30,100,70,95

alumnos = 0
alumno_aprobado = 0
alumno_reprobado = 0
cal_max = 0
promedio = 0
suma = 0
for calificacion in [90,40,85,30,100,70,95]:
    alumnos = alumnos + 1
    if calificacion >= 60:
        alumno_aprobado = alumno_aprobado + 1
    else:
        alumno_reprobado = alumno_reprobado +1
    if calificacion > cal_max:
        cal_max   = calificacion
    suma = suma + calificacion

promedio = suma / alumnos

  
print("Número de alumnos:", alumnos)
print("Número de alumnos aprobados:", alumno_aprobado)
print("Número de alumnos reprobados:", alumno_reprobado)
print("La calificación máxima es:", cal_max)
print("el promedio de todas las calificaciones es:", promedio)
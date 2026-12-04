# -- coding: utf-8 --
"""
Fase 5 - Evaluación Final POA
Fundamentos de Programación - Código: 213022
Problema 5: Registro de horas trabajadas y clasificación de jornada
"""

matriz_trabajadores = [
    ["María Gómez", 8, 9, 8, 8, 8],
    ["Juan Pérez", 9, 9, 8, 8, 7],
    ["Carlos Ruiz", 8, 10, 8, 9, 8],
    ["Ana López", 7, 8, 8, 8, 8]
]


def calcular_total_horas(horas_dias):
    total = 0
    for hora in horas_dias:
        total = total + hora
    return total


def clasificar_jornada(total_horas):
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


print("=" * 60)
print("     REGISTRO DE HORAS TRABAJADAS")
print("=" * 60)
print()

for fila in matriz_trabajadores:
    nombre = fila[0]
    horas_semana = fila[1:]
    
    total = calcular_total_horas(horas_semana)
    clasificacion = clasificar_jornada(total)
    
    print("Trabajador(a):", nombre)
    print("  Total horas:", total, "horas")
    print("  Jornada:", clasificacion)
    print("-" * 60)

print()
print("Proceso finalizado correctamente.")

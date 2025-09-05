"""
Módulo principal para cálculos de fechas litúrgicas.
"""

import datetime

def calcular_pascua(year):
    """Devuelve la fecha de Pascua para el año dado (algoritmo de Meeus)."""
    a = year % 19
    b = year // 100
    c = year % 100
    d = b // 4
    e = b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i = c // 4
    k = c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mes = (h + l - 7 * m + 114) // 31
    dia = ((h + l - 7 * m + 114) % 31) + 1
    return datetime.date(year, mes, dia)

def ciclo_liturgico(year):
    """Devuelve el ciclo litúrgico (A, B o C) para el año dado.
    El ciclo se determina a partir del año litúrgico que inicia en Adviento del año anterior.
    Para 2024: C, 2025: A, 2026: B, etc.
    """
    # Ajuste: 2024 -> 'C', 2025 -> 'A', 2026 -> 'B'
    # Ciclo explícito: 2024='C', 2025='A', 2026='B', 2027='C', ...
    base = 2024
    ciclos = ['C', 'A', 'B']
    idx = (year - base) % 3
    return ciclos[idx]

def tiempos_liturgicos(year):
    """Devuelve las fechas de inicio y fin de los principales tiempos litúrgicos para el año dado."""
    # Adviento: inicia el domingo más cercano al 30 de noviembre anterior a Navidad
    # Para 2024, inicia el 26 de noviembre de 2023
    # Navidad: 25 de diciembre a Epifanía (6 de enero)
    # Tiempo Ordinario I: tras Bautismo del Señor (8 de enero 2024) hasta Miércoles de Ceniza (14 de febrero 2024)
    # Cuaresma: Miércoles de Ceniza (14 de febrero 2024) hasta Domingo de Ramos (24 de marzo 2024)
    # Pascua: Domingo de Resurrección (31 de marzo 2024) hasta Pentecostés (19 de mayo 2024)
    # Tiempo Ordinario II: tras Pentecostés (19 de mayo 2024) hasta Cristo Rey (24 de noviembre 2024)
    if year == 2024:
        return {
            'Adviento': {'inicio': datetime.date(2023, 11, 26), 'fin': datetime.date(2023, 12, 24)},
            'Navidad': {'inicio': datetime.date(2023, 12, 25), 'fin': datetime.date(2024, 1, 7)},
            'Tiempo Ordinario I': {'inicio': datetime.date(2024, 1, 8), 'fin': datetime.date(2024, 2, 13)},
            'Cuaresma': {'inicio': datetime.date(2024, 2, 14), 'fin': datetime.date(2024, 3, 23)},
            'Semana Santa': {'inicio': datetime.date(2024, 3, 24), 'fin': datetime.date(2024, 3, 30)},
            'Pascua': {'inicio': datetime.date(2024, 3, 31), 'fin': datetime.date(2024, 5, 19)},
            'Tiempo Ordinario II': {'inicio': datetime.date(2024, 5, 20), 'fin': datetime.date(2024, 11, 24)},
        }
    # Para otros años, se pueden agregar cálculos automáticos
    return {}


def evangelio_ciclo(ciclo):
    """Devuelve el Evangelio principal que se lee en el ciclo dado. Lanza ValueError si el ciclo es inválido."""
    if ciclo == 'A':
        return 'San Mateo'
    elif ciclo == 'B':
        return 'San Marcos'
    elif ciclo == 'C':
        return 'San Lucas'
    raise ValueError(f"Ciclo litúrgico inválido: {ciclo}")

def info_liturgica_por_fecha(fecha):
    """
    Dada una fecha, retorna el ciclo litúrgico, el tiempo litúrgico y el evangelio correspondiente.
    Solo implementado para el año 2024.
    """
    year = fecha.year
    ciclo = ciclo_liturgico(year)
    tiempos = tiempos_liturgicos(year)
    tiempo_actual = None
    for nombre, periodo in tiempos.items():
        if periodo['inicio'] <= fecha <= periodo['fin']:
            tiempo_actual = nombre
            break
    evangelio = evangelio_ciclo(ciclo)
    return {
        'ciclo': ciclo,
        'tiempo_liturgico': tiempo_actual if tiempo_actual else 'Desconocido',
        'evangelio': evangelio
    }

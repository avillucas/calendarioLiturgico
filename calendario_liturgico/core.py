# Nueva clase para acceso a datos del calendario católico
import os
class DataCalendarioCatolico:
    @staticmethod
    def obtener_hoy(locale='es'):
        """
        Retorna los datos del calendario católico para el día de hoy y el locale dado.
        """
        from datetime import date
        return DataCalendarioCatolico.obtener_por_fecha(date.today(), locale)
    """Permite obtener datos del calendario católico desde archivos en el directorio data."""
    DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')

    @staticmethod
    def obtener_por_fecha(fecha, locale='es'):
        """
        Retorna un diccionario con la fecha, día, mes, ciclo y para cada celebración: color, identificador y título.
        """
        archivo = f'universal-{locale}.txt'
        ruta = os.path.join(DataCalendarioCatolico.DATA_DIR, archivo)
        if not os.path.exists(ruta):
            raise FileNotFoundError(f"No existe el archivo de datos para locale: {locale}")

        dia = fecha.day
        mes = fecha.month
        ciclo = CicloLiturgico.obtener(fecha.year)
        celebraciones = []
        with open(ruta, encoding='utf-8') as f:
            lines = f.readlines()
        mes_encontrado = False
        for line in lines:
            if line.strip() == f'= {mes}':
                mes_encontrado = True
                continue
            if mes_encontrado:
                if line.startswith('='):
                    break
                if line.strip() and not line.strip().startswith('#'):
                    partes = line.split()
                    if partes and partes[0].isdigit() and int(partes[0]) == dia:
                        # Ejemplo de línea: 2 m basil_gregory : Santos Basilio el Grande...
                        # partes: [2, m, basil_gregory, :, ...]
                        color = None
                        identificador = None
                        titulo = None
                        # Buscar color (m, f, s, R, etc.) y el identificador
                        if len(partes) >= 4 and partes[1] in ['m', 'f', 's', 'R', 'V', 'f2.5', 'bvm', 'merici', 'e', 'E']:
                            color = partes[1]
                            identificador = partes[2]
                        elif len(partes) >= 3 and partes[1].isalpha():
                            color = partes[1]
                            identificador = partes[2]
                        # Título: después de ':'
                        if ':' in line:
                            titulo = line.split(':', 1)[1].strip()
                        celebraciones.append({
                            'color': color,
                            'identificador': identificador,
                            'titulo': titulo
                        })
        return {
            'fecha': fecha.isoformat(),
            'dia': dia,
            'mes': mes,
            'ciclo': ciclo,
            'celebraciones': celebraciones
        }
"""
Módulo principal para cálculos de fechas litúrgicas.
"""


class CicloLiturgico:
    """Determina el ciclo litúrgico (A, B o C) para un año dado."""
    @staticmethod
    def obtener(year):
        base = 2024
        ciclos = ['C', 'A', 'B']
        index = (year - base) % 3
        return ciclos[index]

    @staticmethod
    def evangelio(ciclo):
        if ciclo == 'A':
            return 'San Mateo'
        if ciclo == 'B':
            return 'San Marcos'
        if ciclo == 'C':
            return 'San Lucas'
        raise ValueError(f"Ciclo liturgico invalido: {ciclo}")


class TiempoLiturgico:
    """Calcula los tiempos litúrgicos para un año dado."""
    @staticmethod
    def obtener(year):
        if year == 2024:
            return {
                'adviento': {
                    'inicio': datetime.date(2023, 11, 26),
                    'fin': datetime.date(2023, 12, 24)
                },
                'navidad': {
                    'inicio': datetime.date(2023, 12, 25),
                    'fin': datetime.date(2024, 1, 7)
                },
                'tiempo_ordinario_i': {
                    'inicio': datetime.date(2024, 1, 8),
                    'fin': datetime.date(2024, 2, 13)
                },
                'cuaresma': {
                    'inicio': datetime.date(2024, 2, 14),
                    'fin': datetime.date(2024, 3, 23)
                },
                'semana_santa': {
                    'inicio': datetime.date(2024, 3, 24),
                    'fin': datetime.date(2024, 3, 30)
                },
                'pascua': {
                    'inicio': datetime.date(2024, 3, 31),
                    'fin': datetime.date(2024, 5, 19)
                },
                'tiempo_ordinario_ii': {
                    'inicio': datetime.date(2024, 5, 20),
                    'fin': datetime.date(2024, 11, 24)
                },
            }
        return {}

    @staticmethod
    def determinar_tiempo(fecha, tiempos):
        for nombre, periodo in tiempos.items():
            if periodo['inicio'] <= fecha <= periodo['fin']:
                return nombre
        return 'desconocido'


class CalendarioLiturgico:
    """Funciones principales del calendario litúrgico."""
    @staticmethod
    def calcular_pascua(year):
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

    @staticmethod
    def info_por_fecha(fecha):
        year = fecha.year
        ciclo = CicloLiturgico.obtener(year)
        tiempos = TiempoLiturgico.obtener(year)
        tiempo_actual = TiempoLiturgico.determinar_tiempo(fecha, tiempos)
        evangelio = CicloLiturgico.evangelio(ciclo)
        return {
            'ciclo': ciclo,
            'tiempo_liturgico': tiempo_actual,
            'evangelio': evangelio
        }


# Asegura que datetime esté disponible en el ámbito global para todas las clases
import datetime

# Métodos de compatibilidad para importación directa
calcular_pascua = CalendarioLiturgico.calcular_pascua
ciclo_liturgico = CicloLiturgico.obtener
tiempos_liturgicos = TiempoLiturgico.obtener
evangelio_ciclo = CicloLiturgico.evangelio
info_liturgica_por_fecha = CalendarioLiturgico.info_por_fecha

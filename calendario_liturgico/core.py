# Nueva clase para acceso a datos del calendario católico
import os
import json
from datetime import datetime, timedelta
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


class ContemplacionesSemana:
    """Permite obtener contemplaciones para la semana actual desde contemplaciones.json."""
    CONTEMPLACIONES_FILE = os.path.join(os.path.dirname(__file__), '..', 'contemplaciones.json')
    
    @staticmethod
    def obtener_contemplaciones_semana(fecha_referencia=None):
        """
        Retorna las contemplaciones de la semana que contiene la fecha de referencia.
        Si no se proporciona fecha_referencia, usa la fecha actual.
        
        Args:
            fecha_referencia (datetime.date, optional): Fecha de referencia para calcular la semana
            
        Returns:
            dict: Diccionario con contemplaciones de la semana:
                {
                    'contemplaciones': [
                        {
                            'id': int,
                            'ciclo': str,
                            'tiempo_liturgico': str,
                            'titulo': str,
                            'lecturas': str,
                            'resumen': str,
                            'link': str,
                            'fecha_estimada': str (YYYY-MM-DD)
                        }
                    ],
                    'semana': {
                        'inicio': str (YYYY-MM-DD),
                        'fin': str (YYYY-MM-DD)
                    }
                }
        """
        if fecha_referencia is None:
            from datetime import datetime as dt
            fecha_referencia = dt.now().date()
        
        # Calcular inicio y fin de la semana (lunes a domingo)
        dias_desde_lunes = fecha_referencia.weekday()
        inicio_semana = fecha_referencia - timedelta(days=dias_desde_lunes)
        fin_semana = inicio_semana + timedelta(days=6)
        
        # Cargar contemplaciones desde JSON
        try:
            with open(ContemplacionesSemana.CONTEMPLACIONES_FILE, 'r', encoding='utf-8') as f:
                contemplaciones = json.load(f)
        except FileNotFoundError:
            return {
                'contemplaciones': [],
                'semana': {
                    'inicio': inicio_semana.isoformat(),
                    'fin': fin_semana.isoformat()
                },
                'error': 'Archivo contemplaciones.json no encontrado'
            }
        except json.JSONDecodeError:
            return {
                'contemplaciones': [],
                'semana': {
                    'inicio': inicio_semana.isoformat(),
                    'fin': fin_semana.isoformat()
                },
                'error': 'Error al leer archivo contemplaciones.json'
            }
        
        # Filtrar contemplaciones para esta semana
        contemplaciones_semana = []
        
        # Obtener el ciclo actual para filtrar mejor
        ciclo_actual = CicloLiturgico.obtener(fecha_referencia.year)
        
        # Como las contemplaciones no tienen fecha exacta, usamos heurísticas:
        # 1. Priorizar contemplaciones del ciclo actual
        # 2. Buscar por tiempo litúrgico
        # 3. Tomar las más recientes si no hay coincidencias exactas
        
        tiempos_liturgicos = TiempoLiturgico.obtener(fecha_referencia.year)
        tiempo_actual = TiempoLiturgico.determinar_tiempo(fecha_referencia, tiempos_liturgicos)
        
        # Filtrar por ciclo y tiempo litúrgico
        contemplaciones_filtradas = []
        for cont in contemplaciones:
            if cont.get('ciclo') == ciclo_actual:
                if tiempo_actual != 'desconocido' and tiempo_actual.lower().replace('_', ' ') in cont.get('tiempo_liturgico', '').lower():
                    contemplaciones_filtradas.append(cont)
        
        # Si no hay suficientes, agregar del ciclo actual sin filtro de tiempo
        if len(contemplaciones_filtradas) < 7:
            for cont in contemplaciones:
                if cont.get('ciclo') == ciclo_actual and cont not in contemplaciones_filtradas:
                    contemplaciones_filtradas.append(cont)
                    if len(contemplaciones_filtradas) >= 7:
                        break
        
        # Si aún no hay suficientes, tomar las primeras 7
        if len(contemplaciones_filtradas) < 7:
            contemplaciones_filtradas = contemplaciones[:7]
        
        # Tomar máximo 7 contemplaciones para la semana
        contemplaciones_semana = contemplaciones_filtradas[:7]
        
        # Agregar fecha estimada para cada contemplación (distribuir en la semana)
        for i, cont in enumerate(contemplaciones_semana):
            fecha_estimada = inicio_semana + timedelta(days=i)
            cont['fecha_estimada'] = fecha_estimada.isoformat()
        
        return {
            'contemplaciones': contemplaciones_semana,
            'semana': {
                'inicio': inicio_semana.isoformat(),
                'fin': fin_semana.isoformat()
            },
            'ciclo_actual': ciclo_actual,
            'tiempo_liturgico_actual': tiempo_actual
        }
    
    @staticmethod
    def obtener_contemplacion_hoy(fecha_referencia=None):
        """
        Retorna la contemplación para el día de hoy.
        
        Args:
            fecha_referencia (datetime.date, optional): Fecha de referencia, si no se proporciona usa hoy
            
        Returns:
            dict: Contemplación del día o None si no hay
        """
        if fecha_referencia is None:
            from datetime import datetime as dt
            fecha_referencia = dt.now().date()
            
        semana_contemplaciones = ContemplacionesSemana.obtener_contemplaciones_semana(fecha_referencia)
        
        # Buscar la contemplación del día específico
        dia_semana = fecha_referencia.weekday()  # 0=lunes, 6=domingo
        
        if 'contemplaciones' in semana_contemplaciones and len(semana_contemplaciones['contemplaciones']) > dia_semana:
            return semana_contemplaciones['contemplaciones'][dia_semana]
        
        return None
    
    @staticmethod
    def obtener_contemplaciones_semana_formato_simple(fecha_referencia=None):
        """
        Retorna las contemplaciones de esta semana en formato simplificado.
        
        Args:
            fecha_referencia (datetime.date, optional): Fecha de referencia para calcular la semana
            
        Returns:
            list: Lista de objetos con las claves:
                {
                    'fecha': str (YYYY-MM-DD),
                    'lectura': str,
                    'ciclo': str,
                    'tiempoLiturgico': str,
                    'contemplacionTitulo': str,
                    'contemplacionResumen': str
                }
        """
        if fecha_referencia is None:
            from datetime import datetime as dt
            fecha_referencia = dt.now().date()
        
        # Obtener contemplaciones completas
        semana_datos = ContemplacionesSemana.obtener_contemplaciones_semana(fecha_referencia)
        
        if 'error' in semana_datos:
            return []
        
        # Transformar al formato solicitado
        contemplaciones_formato_simple = []
        
        for cont in semana_datos.get('contemplaciones', []):
            contemplacion_simple = {
                'fecha': cont.get('fecha_estimada', ''),
                'lectura': cont.get('lecturas', ''),
                'ciclo': cont.get('ciclo', ''),
                'tiempoLiturgico': cont.get('tiempo_liturgico', ''),
                'contemplacionTitulo': cont.get('titulo', ''),
                'contemplacionResumen': cont.get('resumen', '')
            }
            contemplaciones_formato_simple.append(contemplacion_simple)
        
        return contemplaciones_formato_simple


# Asegura que datetime esté disponible en el ámbito global para todas las clases
import datetime

# Métodos de compatibilidad para importación directa
calcular_pascua = CalendarioLiturgico.calcular_pascua
ciclo_liturgico = CicloLiturgico.obtener
tiempos_liturgicos = TiempoLiturgico.obtener
evangelio_ciclo = CicloLiturgico.evangelio
info_liturgica_por_fecha = CalendarioLiturgico.info_por_fecha

"""
Calendario Litúrgico - Librería para cálculos litúrgicos católicos
"""

from .core import (
    CalendarioLiturgico,
    CicloLiturgico,
    TiempoLiturgico,
    DataCalendarioCatolico,
    ContemplacionesSemana,
    calcular_pascua,
    ciclo_liturgico,
    tiempos_liturgicos,
    evangelio_ciclo,
    info_liturgica_por_fecha
)

__version__ = "0.1.0"
__all__ = [
    'CalendarioLiturgico',
    'CicloLiturgico', 
    'TiempoLiturgico',
    'DataCalendarioCatolico',
    'ContemplacionesSemana',
    'calcular_pascua',
    'ciclo_liturgico',
    'tiempos_liturgicos',
    'evangelio_ciclo',
    'info_liturgica_por_fecha'
]

from .core import *
from .core import info_liturgica_por_fecha

import datetime
import pytest
from calendario_liturgico.core import (
    calcular_pascua,
    ciclo_liturgico,
    tiempos_liturgicos,
    evangelio_ciclo,
    info_liturgica_por_fecha
)

def test_calcular_pascua():
    assert calcular_pascua(2024) == datetime.date(2024, 3, 31)
    assert calcular_pascua(2025) == datetime.date(2025, 4, 20)

def test_ciclo_liturgico():
    assert ciclo_liturgico(2024) == 'C'
    assert ciclo_liturgico(2025) == 'A'
    assert ciclo_liturgico(2026) == 'B'

def test_tiempos_liturgicos():
    tiempos = tiempos_liturgicos(2024)
    assert 'Adviento' in tiempos
    assert tiempos['Adviento']['inicio'] == datetime.date(2023, 11, 26)
    assert tiempos['Adviento']['fin'] == datetime.date(2023, 12, 24)

def test_evangelio_ciclo():
    assert evangelio_ciclo('A') == 'San Mateo'
    assert evangelio_ciclo('B') == 'San Marcos'
    assert evangelio_ciclo('C') == 'San Lucas'
    with pytest.raises(ValueError):
        evangelio_ciclo('X')

def test_info_liturgica_por_fecha():
    fecha = datetime.date(2024, 3, 31)  # Pascua
    info = info_liturgica_por_fecha(fecha)
    assert info['ciclo'] == 'C'
    assert info['tiempo_liturgico'] == 'Pascua'
    assert info['evangelio'] == 'San Lucas'

    fecha = datetime.date(2024, 2, 14)  # Miércoles de Ceniza
    info = info_liturgica_por_fecha(fecha)
    assert info['tiempo_liturgico'] == 'Cuaresma'

    fecha = datetime.date(2024, 1, 8)  # Bautismo del Señor
    info = info_liturgica_por_fecha(fecha)
    assert info['tiempo_liturgico'] == 'Tiempo Ordinario I'

    fecha = datetime.date(2024, 11, 24)  # Cristo Rey
    info = info_liturgica_por_fecha(fecha)
    assert info['tiempo_liturgico'] == 'Tiempo Ordinario II'

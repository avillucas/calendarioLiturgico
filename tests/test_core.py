import datetime
import pytest
from calendario_liturgico.core import (
    calcular_pascua,
    ciclo_liturgico,
    tiempos_liturgicos,
    evangelio_ciclo,
    info_liturgica_por_fecha,
    CalendarioLiturgico, CicloLiturgico, TiempoLiturgico
)

def test_calcular_pascua():
    assert calcular_pascua(2024) == datetime.date(2024, 3, 31)
    assert calcular_pascua(2025) == datetime.date(2025, 4, 20)
    # Test con clase
    assert CalendarioLiturgico.calcular_pascua(2024) == datetime.date(2024, 3, 31)

def test_ciclo_liturgico():
    assert ciclo_liturgico(2024) == 'C'
    assert ciclo_liturgico(2025) == 'A'
    assert ciclo_liturgico(2026) == 'B'
    # Test con clase
    assert CicloLiturgico.obtener(2024) == 'C'

def test_tiempos_liturgicos():
    tiempos = tiempos_liturgicos(2024)
    assert 'adviento' in tiempos
    assert tiempos['adviento']['inicio'] == datetime.date(2023, 11, 26)
    assert tiempos['adviento']['fin'] == datetime.date(2023, 12, 24)
    # Test con clase
    tiempos2 = TiempoLiturgico.obtener(2024)
    assert tiempos == tiempos2

def test_evangelio_ciclo():
    # Cobertura total: ValueError en CicloLiturgico.evangelio
    with pytest.raises(ValueError):
        CicloLiturgico.evangelio(None)
    assert evangelio_ciclo('A') == 'San Mateo'
    assert evangelio_ciclo('B') == 'San Marcos'
    assert evangelio_ciclo('C') == 'San Lucas'
    with pytest.raises(ValueError):
        evangelio_ciclo('X')
    # Test con clase
    assert CicloLiturgico.evangelio('A') == 'San Mateo'
    with pytest.raises(ValueError):
        CicloLiturgico.evangelio('Z')
    with pytest.raises(ValueError):
        CicloLiturgico.evangelio(None)
    with pytest.raises(ValueError):
        CicloLiturgico.evangelio('')

def test_info_liturgica_por_fecha():
    fecha = datetime.date(2024, 3, 31)  # Pascua
    info = info_liturgica_por_fecha(fecha)
    assert info['ciclo'] == 'C'
    assert info['tiempo_liturgico'].lower() == 'pascua'
    assert info['evangelio'] == 'San Lucas'

    fecha = datetime.date(2024, 2, 14)  # Miércoles de Ceniza
    info = info_liturgica_por_fecha(fecha)
    assert info['tiempo_liturgico'].lower() == 'cuaresma'

    fecha = datetime.date(2024, 1, 8)  # Bautismo del Señor
    info = info_liturgica_por_fecha(fecha)
    assert info['tiempo_liturgico'].lower() == 'tiempo_ordinario_i'

    fecha = datetime.date(2024, 11, 24)  # Cristo Rey
    info = info_liturgica_por_fecha(fecha)
    assert info['tiempo_liturgico'].lower() == 'tiempo_ordinario_ii'

    # Test con clase
    info2 = CalendarioLiturgico.info_por_fecha(datetime.date(2024, 3, 31))
    assert info2['ciclo'] == 'C'
    assert info2['tiempo_liturgico'].lower() == 'pascua'
    assert info2['evangelio'] == 'San Lucas'

    # Fecha fuera de rango de tiempos definidos
    fecha = datetime.date(2024, 12, 25)
    info = info_liturgica_por_fecha(fecha)
    assert info['tiempo_liturgico'] == 'desconocido'

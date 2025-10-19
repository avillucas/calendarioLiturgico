import datetime
import pytest
from calendario_liturgico.core import (
    calcular_pascua,
    ciclo_liturgico,
    tiempos_liturgicos,
    evangelio_ciclo,
    info_liturgica_por_fecha,
    CalendarioLiturgico, CicloLiturgico, TiempoLiturgico, ContemplacionesSemana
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

def test_contemplaciones_semana_formato():
    """Verifica que la función retorna el formato correcto"""
    fecha = datetime.date(2024, 10, 18)  # Un viernes
    resultado = ContemplacionesSemana.obtener_contemplaciones_semana(fecha)
    
    # Verificar estructura básica
    assert 'contemplaciones' in resultado
    assert 'semana' in resultado
    assert 'ciclo_actual' in resultado
    assert 'tiempo_liturgico_actual' in resultado
    
    # Verificar semana
    assert 'inicio' in resultado['semana']
    assert 'fin' in resultado['semana']
    
    # Verificar que el inicio es lunes y fin es domingo
    inicio = datetime.datetime.fromisoformat(resultado['semana']['inicio']).date()
    fin = datetime.datetime.fromisoformat(resultado['semana']['fin']).date()
    assert inicio.weekday() == 0  # Lunes
    assert fin.weekday() == 6    # Domingo
    assert (fin - inicio).days == 6  # 7 días de diferencia

def test_contemplacion_hoy_formato():
    """Verifica que la función para hoy retorna formato correcto o None"""
    fecha = datetime.date(2024, 10, 18)
    resultado = ContemplacionesSemana.obtener_contemplacion_hoy(fecha)
    
    # Puede ser None si no hay contemplaciones o un diccionario válido
    if resultado is not None:
        assert isinstance(resultado, dict)
        # Verificar que tiene fecha_estimada si es una contemplación válida
        if 'fecha_estimada' in resultado:
            fecha_estimada = datetime.datetime.fromisoformat(resultado['fecha_estimada']).date()
            assert isinstance(fecha_estimada, datetime.date)

def test_semana_calculo_correcto():
    """Verifica que el cálculo de la semana es correcto para diferentes días"""
    # Lunes
    lunes = datetime.date(2024, 10, 14)
    resultado_lunes = ContemplacionesSemana.obtener_contemplaciones_semana(lunes)
    inicio_lunes = datetime.datetime.fromisoformat(resultado_lunes['semana']['inicio']).date()
    assert inicio_lunes == lunes
    
    # Viernes de la misma semana
    viernes = datetime.date(2024, 10, 18)
    resultado_viernes = ContemplacionesSemana.obtener_contemplaciones_semana(viernes)
    inicio_viernes = datetime.datetime.fromisoformat(resultado_viernes['semana']['inicio']).date()
    assert inicio_viernes == lunes  # Mismo inicio de semana
    
    # Domingo de la misma semana
    domingo = datetime.date(2024, 10, 20)
    resultado_domingo = ContemplacionesSemana.obtener_contemplaciones_semana(domingo)
    fin_domingo = datetime.datetime.fromisoformat(resultado_domingo['semana']['fin']).date()
    assert fin_domingo == domingo

def test_manejo_archivo_inexistente():
    """Verifica que maneja correctamente cuando no existe el archivo"""
    # Temporalmente cambiar la ruta del archivo
    ruta_original = ContemplacionesSemana.CONTEMPLACIONES_FILE
    ContemplacionesSemana.CONTEMPLACIONES_FILE = '/ruta/inexistente/contemplaciones.json'
    
    try:
        resultado = ContemplacionesSemana.obtener_contemplaciones_semana()
        assert 'error' in resultado
        assert len(resultado['contemplaciones']) == 0
    finally:
        # Restaurar ruta original
        ContemplacionesSemana.CONTEMPLACIONES_FILE = ruta_original

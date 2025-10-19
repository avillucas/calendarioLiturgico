#!/usr/bin/env python3
"""
Test rápido para verificar la nueva función de contemplaciones.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from calendario_liturgico.core import ContemplacionesSemana
from datetime import datetime, date

def test_contemplaciones_semana():
    """Test de la función obtener_contemplaciones_semana_formato_simple"""
    print("🔍 Probando función obtener_contemplaciones_semana_formato_simple...")
    
    # Probar con fecha de hoy
    contemplaciones = ContemplacionesSemana.obtener_contemplaciones_semana_formato_simple()
    
    print(f"📅 Contemplaciones encontradas: {len(contemplaciones)}")
    
    for i, cont in enumerate(contemplaciones, 1):
        print(f"\n📖 Contemplación {i}:")
        print(f"  Fecha: {cont['fecha']}")
        print(f"  Ciclo: {cont['ciclo']}")
        print(f"  Tiempo Litúrgico: {cont['tiempoLiturgico']}")
        print(f"  Lecturas: {cont['lectura'][:100]}..." if len(cont['lectura']) > 100 else f"  Lecturas: {cont['lectura']}")
        print(f"  Título: {cont['contemplacionTitulo'][:80]}..." if len(cont['contemplacionTitulo']) > 80 else f"  Título: {cont['contemplacionTitulo']}")
        print(f"  Resumen: {cont['contemplacionResumen'][:100]}..." if len(cont['contemplacionResumen']) > 100 else f"  Resumen: {cont['contemplacionResumen']}")
    
    return len(contemplaciones) > 0

def test_contemplacion_hoy():
    """Test de la función obtener_contemplacion_hoy"""
    print("\n🔍 Probando función obtener_contemplacion_hoy...")
    
    contemplacion = ContemplacionesSemana.obtener_contemplacion_hoy()
    
    if contemplacion:
        print("📖 Contemplación de hoy encontrada:")
        print(f"  Título: {contemplacion.get('titulo', 'Sin título')}")
        print(f"  Ciclo: {contemplacion.get('ciclo', 'Sin ciclo')}")
        print(f"  Tiempo: {contemplacion.get('tiempo_liturgico', 'Sin tiempo')}")
        print(f"  Lecturas: {contemplacion.get('lecturas', 'Sin lecturas')}")
        return True
    else:
        print("❌ No se encontró contemplación para hoy")
        return False

if __name__ == "__main__":
    print("🧪 Ejecutando tests de contemplaciones...\n")
    
    success1 = test_contemplaciones_semana()
    success2 = test_contemplacion_hoy()
    
    if success1 and success2:
        print("\n✅ Todos los tests pasaron exitosamente!")
    else:
        print("\n❌ Algunos tests fallaron")
        sys.exit(1)
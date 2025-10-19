#!/usr/bin/env python3
"""
Ejemplo de uso de la función obtener_contemplaciones_semana_formato_simple.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from calendario_liturgico.core import ContemplacionesSemana
from datetime import datetime, date

def ejemplo_contemplaciones_semana():
    """Ejemplo de uso de la función de contemplaciones de la semana"""
    print("📅 Calendario Litúrgico - Contemplaciones de esta semana")
    print("=" * 60)
    
    # Obtener contemplaciones de esta semana con el formato solicitado
    contemplaciones = ContemplacionesSemana.obtener_contemplaciones_semana_formato_simple()
    
    print(f"📖 Se encontraron {len(contemplaciones)} contemplaciones para esta semana\n")
    
    # Mostrar cada contemplación con el formato solicitado
    for i, cont in enumerate(contemplaciones, 1):
        print(f"\n� Contemplación {i}:")
        print(f"  📅 Fecha: {cont['fecha']}")
        print(f"  🔄 Ciclo: {cont['ciclo']}")
        print(f"  ⛪ Tiempo Litúrgico: {cont['tiempoLiturgico']}")
        print(f"  📚 Lecturas: {cont['lectura']}")
        print(f"  📝 Título: {cont['contemplacionTitulo']}")
        print(f"  📄 Resumen: {cont['contemplacionResumen'][:150]}..." if len(cont['contemplacionResumen']) > 150 else f"  📄 Resumen: {cont['contemplacionResumen']}")
        print("  " + "-"*50)
    
    return contemplaciones

def ejemplo_json_output():
    """Ejemplo de salida en formato JSON"""
    import json
    
    print("📄 Ejemplo de salida JSON:")
    print("=" * 60)
    
    contemplaciones = ContemplacionesSemana.obtener_contemplaciones_semana_formato_simple()
    
    # Convertir a JSON para mostrar estructura
    json_output = json.dumps(contemplaciones, indent=2, ensure_ascii=False)
    print(json_output)
    
    return contemplaciones

if __name__ == "__main__":
    print("🧪 Ejemplos de uso de contemplaciones...\n")
    
    # Ejemplo básico
    contemplaciones = ejemplo_contemplaciones_semana()
    
    print("\n" + "=" * 60 + "\n")
    
    # Ejemplo JSON
    ejemplo_json_output()
    
    print(f"\n✅ Ejemplo completado. Se procesaron {len(contemplaciones)} contemplaciones.")
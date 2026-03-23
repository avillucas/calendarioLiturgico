#!/usr/bin/env python3
"""
Script para crear un JSON simplificado con contemplaciones por fecha de inicio de semana.
"""

import sys
import os
import json
from datetime import datetime, date, timedelta

# Agregar el directorio del proyecto al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from calendario_liturgico.core import ContemplacionesSemana

def crear_json_semanal_simple(num_semanas=26):
    """
    Crea un JSON simple con contemplaciones por fecha de inicio de semana.
    
    Args:
        num_semanas (int): Número de semanas a procesar
        
    Returns:
        dict: JSON con contemplaciones por semana
    """
    # Fecha actual
    fecha_actual = date.today()
    
    # Calcular el lunes de esta semana
    dias_desde_lunes = fecha_actual.weekday()
    primer_lunes = fecha_actual - timedelta(days=dias_desde_lunes)
    
    resultado = {}
    
    for i in range(num_semanas):
        inicio_semana = primer_lunes + timedelta(weeks=i)
        
        # Obtener contemplaciones en formato simple
        contemplaciones = ContemplacionesSemana.obtener_contemplaciones_semana_formato_simple(inicio_semana)
        
        # Usar fecha de inicio como clave
        fecha_clave = inicio_semana.isoformat()
        
        resultado[fecha_clave] = contemplaciones
    
    return resultado

def main():
    """Función principal para generar el JSON semanal simple."""
    print("📅 Generando JSON semanal simple...")
    
    # Generar para 26 semanas (medio año)
    datos = crear_json_semanal_simple(26)
    
    # Guardar en el directorio fechas
    archivo_salida = "fechas/contemplaciones_semanas_simple.json"
    
    try:
        with open(archivo_salida, 'w', encoding='utf-8') as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        
        print(f"✅ Archivo creado: {archivo_salida}")
        print(f"📊 Semanas generadas: {len(datos)}")
        print(f"📏 Tamaño: {os.path.getsize(archivo_salida) / 1024:.1f} KB")
        
        # Mostrar ejemplo
        primera_fecha = list(datos.keys())[0]
        print(f"📖 Ejemplo - Semana del {primera_fecha}:")
        print(f"   Contemplaciones: {len(datos[primera_fecha])}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
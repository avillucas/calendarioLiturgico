#!/usr/bin/env python3
"""
Script para generar un JSON con contemplaciones organizadas por semanas.
Cada semana estará identificada por su fecha de inicio (lunes).
"""

import sys
import os
import json
from datetime import datetime, date, timedelta

# Agregar el directorio del proyecto al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from calendario_liturgico.core import ContemplacionesSemana

def generar_contemplaciones_por_semanas(semanas_a_generar=52):
    """
    Genera un JSON con contemplaciones organizadas por semanas.
    
    Args:
        semanas_a_generar (int): Número de semanas a generar desde hoy
        
    Returns:
        dict: Diccionario con contemplaciones por semana
    """
    resultado = {
        "metadata": {
            "generado_en": datetime.now().isoformat(),
            "descripcion": "Contemplaciones litúrgicas organizadas por semanas",
            "formato_fecha": "YYYY-MM-DD",
            "total_semanas": semanas_a_generar
        },
        "semanas": {}
    }
    
    # Fecha actual
    fecha_actual = date.today()
    
    # Calcular el lunes de esta semana como punto de partida
    dias_desde_lunes = fecha_actual.weekday()
    primer_lunes = fecha_actual - timedelta(days=dias_desde_lunes)
    
    print(f"📅 Generando contemplaciones para {semanas_a_generar} semanas...")
    print(f"🗓️  Comenzando desde el lunes: {primer_lunes}")
    
    for i in range(semanas_a_generar):
        # Calcular la fecha de inicio de cada semana (lunes)
        inicio_semana = primer_lunes + timedelta(weeks=i)
        fin_semana = inicio_semana + timedelta(days=6)
        
        # Obtener contemplaciones para esta semana
        contemplaciones = ContemplacionesSemana.obtener_contemplaciones_semana_formato_simple(inicio_semana)
        
        # Usar la fecha de inicio como clave
        clave_semana = inicio_semana.isoformat()
        
        resultado["semanas"][clave_semana] = {
            "inicio_semana": inicio_semana.isoformat(),
            "fin_semana": fin_semana.isoformat(),
            "numero_semana": i + 1,
            "contemplaciones": contemplaciones,
            "total_contemplaciones": len(contemplaciones)
        }
        
        if (i + 1) % 10 == 0:
            print(f"✅ Procesadas {i + 1} semanas...")
    
    return resultado

def guardar_json(datos, archivo_salida):
    """Guarda los datos en un archivo JSON."""
    try:
        with open(archivo_salida, 'w', encoding='utf-8') as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        print(f"💾 Archivo guardado exitosamente: {archivo_salida}")
        return True
    except Exception as e:
        print(f"❌ Error al guardar archivo: {e}")
        return False

def main():
    """Función principal."""
    print("🔧 Generador de contemplaciones por semanas")
    print("=" * 50)
    
    # Configuración
    SEMANAS_A_GENERAR = 52  # Un año completo
    ARCHIVO_SALIDA = os.path.join("fechas", "contemplaciones_por_semanas.json")
    
    try:
        # Generar datos
        datos = generar_contemplaciones_por_semanas(SEMANAS_A_GENERAR)
        
        # Guardar archivo
        if guardar_json(datos, ARCHIVO_SALIDA):
            print(f"\n✅ Proceso completado exitosamente!")
            print(f"📊 Estadísticas:")
            print(f"   - Total de semanas generadas: {datos['metadata']['total_semanas']}")
            print(f"   - Archivo de salida: {ARCHIVO_SALIDA}")
            print(f"   - Tamaño del archivo: {os.path.getsize(ARCHIVO_SALIDA) / 1024:.1f} KB")
            
            # Mostrar ejemplo de una semana
            primera_semana = list(datos["semanas"].keys())[0]
            ejemplo = datos["semanas"][primera_semana]
            print(f"\n📖 Ejemplo - Semana del {ejemplo['inicio_semana']}:")
            print(f"   - Contemplaciones: {ejemplo['total_contemplaciones']}")
            if ejemplo['contemplaciones']:
                primera_cont = ejemplo['contemplaciones'][0]
                print(f"   - Primera contemplación: {primera_cont['contemplacionTitulo'][:60]}...")
        
    except Exception as e:
        print(f"❌ Error durante la generación: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
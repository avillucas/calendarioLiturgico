# Calendario Litúrgico

Librería Python para calcular fechas importantes del calendario litúrgico cristiano (Pascua, Adviento, Navidad, Cuaresma, Pentecostés, ciclos dominicales, etc).

## Instalación


Clona el repositorio y entra en la carpeta del proyecto:

```bash
git clone https://github.com/avillucas/calendarioLiturgico.git
cd calendarioLiturgico
```

Instala la librería en modo editable (recomendado para desarrollo):

```bash
pip install -e .
```

## Uso básico

```python
from calendario_liturgico import calcular_pascua, ciclo_liturgico, info_liturgica_por_fecha
import datetime

# Fecha de Pascua
print(calcular_pascua(2024))  # 2024-03-31

# Ciclo litúrgico
print(ciclo_liturgico(2024))  # 'C'

# Información litúrgica de una fecha
fecha = datetime.date(2024, 3, 31)
info = info_liturgica_por_fecha(fecha)
print(info)
# {'ciclo': 'C', 'tiempo_liturgico': 'Pascua', 'evangelio': 'San Lucas'}
```

## Ejecutar pruebas unitarias

Puedes correr los tests con pytest:

```bash
pip install -r requirements-dev.txt
pytest tests/
```

O usando Docker (no requiere instalar dependencias en tu sistema):

```bash
docker build -t calendario-liturgico-test .
docker run --rm calendario-liturgico-test
```

## Funcionalidades
- Cálculo de la fecha de Pascua
- Determinación del ciclo litúrgico (A, B, C)
- Identificación del tiempo litúrgico y evangelio para una fecha dada (2024)

## Próximas funciones
- Cálculo automático de tiempos litúrgicos para otros años
- Fechas móviles y fijas de otros ciclos

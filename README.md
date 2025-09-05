# Ejemplo: obtener los datos del día de hoy

```python
from calendario_liturgico.core import DataCalendarioCatolico

info_hoy = DataCalendarioCatolico.obtener_hoy()
print(info_hoy)
# Salida ejemplo:
# {
#   'fecha': '2025-09-04',
#   'dia': 4,
#   'mes': 9,
#   'ciclo': 'B',
#   'celebraciones': [
#     {'color': 'm', 'identificador': 'gregory_great', 'titulo': 'San Gregorio Magno, Papa y Doctor de la Iglesia'},
#     # ... otras celebraciones si las hay
#   ]
# }
```
## Métodos principales de la librería

- `calcular_pascua(year)`: Devuelve la fecha de Pascua para el año dado.
- `ciclo_liturgico(year)`: Devuelve el ciclo litúrgico (A, B o C) para el año dado.
- `tiempos_liturgicos(year)`: Devuelve las fechas de inicio y fin de los principales tiempos litúrgicos para el año dado.
- `evangelio_ciclo(ciclo)`: Devuelve el Evangelio principal que se lee en el ciclo dado.
- `info_liturgica_por_fecha(fecha)`: Devuelve el ciclo, tiempo litúrgico y evangelio para una fecha dada.
- `DataCalendarioCatolico.obtener_por_fecha(fecha, locale='es')`: Devuelve la fecha, día, mes, ciclo y una lista de celebraciones (cada una con color, identificador y título) para la fecha y locale dados, leyendo los datos desde los archivos en el directorio `data`.
# Ejemplo de uso con datos del calendario católico

```python
from calendario_liturgico.core import DataCalendarioCatolico
import datetime

# Obtener datos del calendario para el 2 de enero en español
fecha = datetime.date(2024, 1, 2)
info = DataCalendarioCatolico.obtener_por_fecha(fecha)
print(info)
# Salida ejemplo:
# {
#   'fecha': '2024-01-02',
#   'dia': 2,
#   'mes': 1,
#   'ciclo': 'C',
#   'celebraciones': [
#     {'color': 'm', 'identificador': 'basil_gregory', 'titulo': 'Santos Basilio el Grande y Gregorio de Nacianzo, Obispos y Doctores de la Iglesia'}
#   ]
# }
```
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
from calendario_liturgico import (
	CalendarioLiturgico, CicloLiturgico, TiempoLiturgico,
	calcular_pascua, ciclo_liturgico, info_liturgica_por_fecha
)
import datetime

# Usando funciones directas (compatibilidad)
print(calcular_pascua(2024))  # 2024-03-31
print(ciclo_liturgico(2024))  # 'C'
info = info_liturgica_por_fecha(datetime.date(2024, 3, 31))
print(info)
# {'ciclo': 'C', 'tiempo_liturgico': 'Pascua', 'evangelio': 'San Lucas'}

# Usando las clases
print(CalendarioLiturgico.calcular_pascua(2024))
print(CicloLiturgico.obtener(2024))
print(CicloLiturgico.evangelio('C'))
print(TiempoLiturgico.obtener(2024))
print(CalendarioLiturgico.info_por_fecha(datetime.date(2024, 3, 31)))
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

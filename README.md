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

# Ejemplo: obtener contemplaciones de esta semana

```python
from calendario_liturgico.core import ContemplacionesSemana

# Obtener contemplaciones de la semana actual en formato simplificado
contemplaciones_semana = ContemplacionesSemana.obtener_contemplaciones_semana_formato_simple()

print(f"Contemplaciones de esta semana: {len(contemplaciones_semana)}")

for cont in contemplaciones_semana:
    print(f"- {cont['fecha']}: {cont['contemplacionTitulo']}")
    print(f"  Ciclo: {cont['ciclo']}, Tiempo: {cont['tiempoLiturgico']}")
    print(f"  Lecturas: {cont['lectura']}")
    print(f"  Resumen: {cont['contemplacionResumen'][:100]}...")

# También disponible el formato completo original
contemplaciones_completas = ContemplacionesSemana.obtener_contemplaciones_semana()
print(f"Semana del {contemplaciones_completas['semana']['inicio']} al {contemplaciones_completas['semana']['fin']}")
print(f"Ciclo litúrgico: {contemplaciones_completas['ciclo_actual']}")

# Obtener solo la contemplación de hoy
contemplacion_hoy = ContemplacionesSemana.obtener_contemplacion_hoy()
if contemplacion_hoy:
    print(f"Contemplación de hoy: {contemplacion_hoy['titulo']}")
    print(f"Lecturas: {contemplacion_hoy['lecturas']}")
    print(f"Link: {contemplacion_hoy['link']}")
```

# Ejemplo: obtener los datos del día de hoy

## Métodos principales de la librería

- `calcular_pascua(year)`: Devuelve la fecha de Pascua para el año dado.
- `ciclo_liturgico(year)`: Devuelve el ciclo litúrgico (A, B o C) para el año dado.
- `tiempos_liturgicos(year)`: Devuelve las fechas de inicio y fin de los principales tiempos litúrgicos para el año dado.
- `evangelio_ciclo(ciclo)`: Devuelve el Evangelio principal que se lee en el ciclo dado.
- `info_liturgica_por_fecha(fecha)`: Devuelve el ciclo, tiempo litúrgico y evangelio para una fecha dada.
- `DataCalendarioCatolico.obtener_por_fecha(fecha, locale='es')`: Devuelve la fecha, día, mes, ciclo y una lista de celebraciones (cada una con color, identificador y título) para la fecha y locale dados, leyendo los datos desde los archivos en el directorio `data`.
- `ContemplacionesSemana.obtener_contemplaciones_semana(fecha_referencia=None)`: Devuelve las contemplaciones para la semana que contiene la fecha de referencia (o la semana actual si no se especifica).
- `ContemplacionesSemana.obtener_contemplaciones_semana_formato_simple(fecha_referencia=None)`: Devuelve las contemplaciones de la semana en formato simplificado con las claves: fecha, lectura, ciclo, tiempoLiturgico, contemplacionTitulo, contemplacionResumen.
- `ContemplacionesSemana.obtener_contemplacion_hoy(fecha_referencia=None)`: Devuelve la contemplación del día específico.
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

## Desarrollo y Testing

### Usando Docker Compose (Recomendado)

Este proyecto incluye configuración de Docker Compose para facilitar el desarrollo y testing:

```bash
# Construir las imágenes
make build
# o
docker-compose build

# Ejecutar tests
make test
# o
docker-compose run --rm tests

# Ejecutar tests con cobertura
make coverage
# o
docker-compose run --rm coverage

# Verificar formato del código
make lint
# o
docker-compose run --rm lint

# Desarrollar interactivamente
make dev
# o
docker-compose run --rm dev

# Ver todos los comandos disponibles
make help
```

### Usando pip tradicional

También puedes instalar las dependencias directamente:

```bash
pip install -r requirements-dev.txt
pytest tests/
```

### Usando Docker simple

O usando Docker sin compose:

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

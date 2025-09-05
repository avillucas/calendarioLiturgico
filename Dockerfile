# Dockerfile para probar la librería Calendario Litúrgico
FROM python:3.10-slim
WORKDIR /app
COPY . /app
RUN pip install --upgrade pip && \
    pip install build && \
    pip install . && \
    pip install -r requirements-dev.txt
# Construye el paquete wheel y source
RUN python3 -m build
# Ejecuta coverage al iniciar el contenedor
CMD coverage run -m pytest && coverage report -m

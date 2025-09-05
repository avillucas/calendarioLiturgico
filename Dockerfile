# Dockerfile para probar la librería Calendario Litúrgico
FROM python:3.10-slim
WORKDIR /app
COPY . /app
RUN pip install --upgrade pip && \
    pip install . && \
    pip install -r requirements-dev.txt
CMD ["pytest", "tests/test_core.py", "--maxfail=1", "--disable-warnings", "-v"]

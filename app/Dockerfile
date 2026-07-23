# Este archivo va en app/Dockerfile (sin extensión, se llama literal
# "Dockerfile"). Imagen base ligera de Python.
FROM python:3.12-slim

WORKDIR /app

# Copiamos primero requirements.txt y lo instalamos ANTES de copiar
# el resto del código: así Docker cachea esta capa, y si después
# cambiás app.py pero no las dependencias, el build no reinstala
# Flask de nuevo, solo reconstruye la capa del código.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]
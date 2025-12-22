# Imagen base liviana
FROM python:3.10-slim

# Instalación de zona horaria y dependencias esenciales
RUN apt-get update -y && \
    apt-get install -y tzdata && \
    rm -rf /var/lib/apt/lists/*
 
ENV TZ=America/Argentina/Buenos_Aires
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Copiar requirements e instalar
# Asegúrate de que gunicorn esté dentro de requirements.txt
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto de la aplicación
COPY . .

# Exponer el puerto que usa Cloud Run por defecto
EXPOSE 8080

# Comando para iniciar Gunicorn
# "main:app" significa: busca en el archivo main.py el objeto llamado app
# --bind 0.0.0.0:8080 permite conexiones externas
# --timeout 0 es recomendado para Cloud Run para evitar cortes prematuros
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "1", "--threads", "8", "--timeout", "0", "main:app"]
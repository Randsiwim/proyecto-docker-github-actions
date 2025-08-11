# Imagen base ligera de Python
FROM python:3.12-slim

# Directorio de trabajo
WORKDIR /app

# Copia archivos
COPY . /app

# Instala dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Expone puerto
EXPOSE 5000

# Comando para correr la app
CMD ["python", "app.py"]
# usamos una imagen base de Python
FROM python:3.9-slim

# creamos el directorio de trabajo dentro del contenedor
WORKDIR /app

# copiamos el archivo de requerimientos y los instalamos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copiamos el resto del código de la API
COPY . .

# exponemos el puerto 5000 para la red interna
EXPOSE 5000

# comando para ejecutar la aplicacion
CMD ["python", "app.py"]
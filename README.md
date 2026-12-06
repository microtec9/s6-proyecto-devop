# Proyecto DevOps - Catálogo de Documentos

Este es el proyecto de la Semana 6 de DevOps. Básicamente, es una página web local que muestra un catálogo de documentos y se conecta a una API para sacar los datos. Lo armé usando Docker para que todo corra junto de forma fácil.

## ¿Qué incluye?
- Un **frontend** hecho con Nginx (que es la página web que se ve en el navegador).
- Una **API** hecha con Python Flask (que entrega los datos del catálogo).
- Todo se comunica por una red interna de Docker Compose.

## ¿Cómo ejecutarlo?
Para levantarlo, tienes que tener Docker Desktop instalado y corriendo. Abres la terminal en la carpeta del proyecto y escribes:
```bash
docker compose up -d --build
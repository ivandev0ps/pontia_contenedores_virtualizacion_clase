# Dockerfile para Data Engineering: paso 1

Este primer contenedor ejecuta un pequeño proceso ETL: lee `datos.csv`, agrega las unidades por categoría y muestra el resultado.

Desde la raíz del proyecto, construye la imagen:

```bash
docker build -t etl-demo:step1 ./ejemplo_dockerfile_data_engineering
```

Ejecuta el job:

```bash
docker run --rm etl-demo:step1
```

El Dockerfile introduce cuatro instrucciones:

- `FROM` elige la imagen base con Python instalado.
- `WORKDIR` establece el directorio de trabajo dentro de la imagen.
- `COPY` incorpora el código y el CSV al construir la imagen.
- `CMD` define el proceso que se ejecuta al arrancar el contenedor.

En este paso los datos quedan incluidos en la imagen. En la siguiente iteración podemos montar la entrada desde el equipo para cambiar el CSV sin reconstruirla.
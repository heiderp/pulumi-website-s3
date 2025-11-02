# Proyecto Pulumi: Sitio Web Estático en AWS S3

Este proyecto utiliza Pulumi para crear y gestionar un bucket de Amazon S3 configurado como un sitio web estático.

## Descripción

El objetivo principal de este proyecto es alojar un sitio web estático en un bucket de S3. El bucket se configura para permitir el acceso público a los archivos y define un documento de índice y uno de error.

## Requisitos Previos

Antes de comenzar, asegúrate de tener lo siguiente instalado y configurado:

- [Pulumi CLI](https://www.pulumi.com/docs/get-started/install/).
- [Python 3.13 o superior](https://www.python.org/downloads/).
- [Node.js y npm](https://nodejs.org/en/download/) (opcional para ciertas configuraciones).
- [AWS CLI](https://aws.amazon.com/cli/) configurado con credenciales válidas.
- [Virtualenv](https://pypi.org/project/virtualenv/) configurado para gestionar dependencias de Python.

## Instalación

1. Clona este repositorio:
    ```bash
    git clone <URL_DEL_REPOSITORIO>
    cd test-s3
    ```

2. Crea y activa un entorno virtual:
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # En Windows usa .venv\Scripts\activate
    ```

3. Instala las dependencias:
    ```bash
    pip install -r requirements.txt
    ```

4. Configura las variables de entorno en un archivo `.env`:
    ```env
    PATH_CONTENT_WEBSITE=./website
    ```

5. Verifica que el directorio `website` contenga los archivos `index.html` y `error.html`.

## Uso

1. Realiza un previsualización del stack:
    ```bash
    pulumi preview
    ```

2. Aplica los cambios para crear los recursos:
    ```bash
    pulumi up
    ```

3. Una vez desplegado, obtendrás la URL del sitio web:
    ```bash
    Exportar:
      bucket_name   : <nombre-del-bucket>
      website_url   : http://<bucket-url>
    ```

4. Para eliminar los recursos creados:
    ```bash
    pulumi destroy
    ```

## Estructura del Proyecto

- `__main__.py`: Script principal que define los recursos de Pulumi.
- `Pulumi.yaml`: Archivo de configuración del stack.
- `website/`: Carpeta que contiene los archivos del sitio web estático (`index.html`, `error.html`, etc.).
- `.env`: Archivo opcional para definir variables de entorno locales.
- `pyproject.toml`: Archivo de dependencias y configuración del proyecto.
- `README.md`: Este archivo.

## Recursos Creados

- Bucket S3 público para alojar el sitio web estático.
- Configuración del bucket para habilitar el hosting de sitio web.
- Política de bucket que permite acceso público a los archivos.

## Notas

- Asegúrate de no subir información sensible como credenciales al repositorio.
- AWS puede cobrar por el almacenamiento y el tráfico de red de los recursos creados.

## Licencia

Este proyecto está bajo la licencia MIT. Consulta el archivo `LICENSE` para más detalles.


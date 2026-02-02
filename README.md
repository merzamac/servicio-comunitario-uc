# Servicio Comunitario UC

Automatizar solicitudes por correo de servicio comunitario

## Descripción

Este proyecto tiene como objetivo automatizar el proceso de solicitudes por correo de servicio comunitario. Utiliza Python y Gmail para procesar los correos electrónicos y extraer información relevante.

## Requisitos

- Python 3.13
- EZGmail 2025.11.11
- polars 1.35.2
- fastexcel 0.18.0
- loguru 0.7.3
- PDM (Python Dependency Manager)

## Instalación

1. Clona este repositorio en tu máquina local:
   ```bash
   git clone https://github.com/merzamac/servicio-comunitario-uc.git
   ```

## Instala las dependencias:

    ```bash
    pdm install
    ```

## Uso

- Configura las rutas de entrada y salida en el archivo `config/config.ini.`

## Ejecuta el siguiente comando para iniciar el servicio:

- Ejecutar `run.bat` en la carpeta `scripts/.`

## credenciales

- El archivo `JSON` con las credenciales debe estar ubicado en la carpeta `auth/`, en la misma altura del proyecto.

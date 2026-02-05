# Widget Notes App

Aplicación para Windows, sencilla, con el fin de tomar notas rápidas. Las notas son persistentes, siempre visibles y se pueden gestionar desde la bandeja del sistema.

<div align="center">
  <img src="app_icon.png" width="200" />
</div>

## Características

- **Notas Flotantes**: Ventanas sin bordes y transparentes que se quedan sobre otras ventanas.
- **Gestión desde Bandeja**: Icono en system tray para crear notas, ocultarlas todas o salir.
- **Persistencia**: Las notas se guardan automáticamente y se restauran al abrir la aplicación.
- **Personalización**:
  - Cambio de tema (Claro/Oscuro).
  - Ajuste de opacidad.
- **Funcionalidades Extra**:
  - Búsqueda de texto (`Ctrl+F`).
  - Exportación a `.txt`.

## Atajos de Teclado

- `Ctrl + N`: Nueva Nota
- `Ctrl + W`: Ocultar Nota Actual
- `Ctrl + Shift + W`: Ocultar Todas las Notas
- `Ctrl + ,`: Abrir Configuración
- `Ctrl + Q`: Salir de la Aplicación

## Instalación y Ejecución

1.  **Clonar el repositorio**:

    ```bash
    git clone <repo>
    cd Widget_App
    ```

2.  **Crear entorno virtual e instalar dependencias**:

    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    pip install -r requirements.txt
    ```

3.  **Ejecutar la aplicación**:
    ```bash
    python main.py
    ```

## Crear Ejecutable (.exe)

Para crear un ejecutable distribuible de un solo archivo:

```bash
pyinstaller --noconfirm --onefile --windowed --icon "app_icon.png" --name "WidgetNotes" --add-data "app_icon.png;." main.py
```

El ejecutable se generará en la carpeta `dist/`.

## Licencia

Este proyecto es de código abierto y está en proceso de desarrollo. Siéntete libre de usarlo, modificarlo y mejorarlo. Las contribuciones son bienvenidas.

# PDF Tools

**Herramientas libres y locales para organizar documentos PDF y preparar impresiones.**

[English](../README.md) · [Licencia MIT](../LICENSE)

## Funciones

- Separar cada hoja de un PDF de doble página: izquierda/derecha o arriba/abajo.
- Invertir el orden de lectura y recortar opcionalmente la línea divisoria.
- Unir documentos y cambiar el orden de los archivos.
- Extraer páginas por números y rangos, por ejemplo: `1-3, 5, 9-10`.
- Adaptar proporcionalmente a carta, A4, legal estadounidense o tamaño de origen, con orientación y margen configurable.
- Descargar el resultado, abrir la vista previa y cambiar entre español e inglés.

## Instalación

Instala [Python](https://www.python.org/downloads/) 3.10 o superior. Extrae el proyecto en una carpeta.

En Windows, haz doble clic en `start-windows.bat`. Si prefieres usar una terminal:

```powershell
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe app.py
```

En Linux o macOS:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

El navegador abrirá http://127.0.0.1:8765. Mantén abierta la terminal; Ctrl+C detiene el programa. La instalación inicial requiere internet; el procesamiento posterior es local.

## Cómo separar un libro

1. Abre **Separar doble página** y carga el PDF.
2. Selecciona la distribución original y el orden de lectura.
3. Elige Carta y orientación vertical, por ejemplo, y un margen adecuado a la impresora.
4. Si hay una línea divisoria, prueba un recorte pequeño (en milímetros totales). Comienza con 0 y revisa el resultado.
5. Pulsa Procesar PDF, revisa la vista previa y descarga el resultado. Imprime al 100 % cuando corresponda.

## Limitaciones y privacidad

El corte es exactamente en el centro, no detecta automáticamente páginas desiguales. Al adaptar o separar, el contenido visible se escala sin deformación ni rasterización, pero se descartan las anotaciones y formularios interactivos. No se preservan firmas digitales ni se garantiza conservar marcadores, enlaces, metadatos o estructuras de accesibilidad. El contenido recortado puede permanecer internamente: no sirve para eliminar datos confidenciales. No admite PDF cifrados ni escalas UserUnit especiales en operaciones de diseño. Máximo 30 archivos, 100 MiB y 2500 páginas de salida. Los PDF complejos pueden requerir bastante memoria. Legal estadounidense mide 8.5 × 14 pulgadas y no equivale necesariamente al oficio colombiano.

La aplicación escucha solamente en el equipo local; no envía documentos a servicios externos ni guarda copias de forma persistente. Está pensada para uso personal, no como servidor público ni entorno aislado para PDF maliciosos.

## Desarrollo

Python 3.10+, pypdf, HTML, CSS y JavaScript sin dependencias de frontend.

```bash
python -m unittest discover -s tests -v
```

Licencia MIT para el código del proyecto; pypdf mantiene su licencia BSD-3-Clause. La versión 1.0.0 es la versión inicial, sin estadísticas de adopción atribuidas.

[Publicar en GitHub](PUBLISH.es.md) · [Contribuir (ES/EN)](../CONTRIBUTING.md)

# Publicar PDF Tools en GitHub

1. Extrae el ZIP y prueba la aplicación siguiendo el README.
2. Inicia sesión en [GitHub](https://github.com/) y abre [New repository](https://github.com/new).
3. Nombre: `pdf-tools`. Descripción: `Herramientas locales de código abierto para separar, unir y preparar archivos PDF para impresión.`
4. Selecciona **Public**. No agregues README, .gitignore ni licencia desde GitHub: ya están incluidos.
5. Pulsa **Create repository**.
6. En la página del nuevo repositorio, elige **uploading an existing file** (o Add file → Upload files). Arrastra el contenido de la carpeta extraída, incluidos los archivos ocultos si tu sistema los muestra. No subas el ZIP, `.venv`, documentos privados ni contraseñas.
7. Escribe como mensaje de commit `Initial release of PDF Tools` y confirma.

Alternativa recomendada, con [Git](https://git-scm.com/downloads) instalado, desde la carpeta del proyecto:

```bash
git init -b main
git add .
git commit -m "Initial release of PDF Tools"
git remote add origin https://github.com/TU-USUARIO/pdf-tools.git
git push -u origin main
```

Sustituye TU-USUARIO por tu nombre de GitHub. Si Git te solicita configurar autor o autenticarte, sigue sus indicaciones. Antes de publicar, puedes personalizar el titular de copyright en LICENSE.

El flujo de GitHub Actions incluido ejecuta las pruebas en cada push y PR. No incluye despliegue web: la aplicación se ejecuta localmente. Puedes crear una release etiquetada v1.0.0 una vez probado el proyecto.

## Solicitud a programas de código abierto

Presenta el repositorio solo con información verdadera: versión inicial, funcionalidad comprobada y objetivos. No afirmes popularidad, contribuciones, estrellas ni impacto que no exista. La publicación de un repositorio nuevo no garantiza elegibilidad ni aprobación. Mantén el proyecto, resuelve problemas y documenta mejoras reales.

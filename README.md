# Juan Antonio Sánchez Plaza · Currículum interactivo

Portfolio estático de Juan Antonio Sánchez Plaza, desarrollador web sénior PHP / Full Stack, para [GitHub Pages](https://djsabas.github.io/Porfolio/), sincronizado con la presentación actual de Sites. Dos vistas principales: RR. HH. y TECH. Desde mi trayectoria también se accede a Emprendimiento, donde presento mis iniciativas propias, trabajos independientes y actividad artística. Incluye 50 hitos, 34 formaciones, cinco casos y cuatro repositorios públicos seleccionados. Los casos destacados se muestran en este orden: Sabas Secure Development, límites para Contact Form 7, estadísticas de tutorías (beta), mantenimiento y gestión de software corporativo, y cuadre y envío de nóminas de la CAM. No se consultan APIs para obtener contenido durante la visita.

Para compartir en LinkedIn, utiliza la URL estable [`/Porfolio/`](https://djsabas.github.io/Porfolio/). La ruta `/Porfolio/rrhh/` redirige a `/?view=hr` dentro del portfolio.

La fotografía `assets/avatar.jpg` y las imágenes `avatar_pixel.jpg` y `avatar_zoom.jpg` conservan sus bytes originales. El retrato muestra pixelart al pasar el ratón y también admite teclado o una pulsación. La demostración de procesos incluye contadores y funciona con movimiento reducido; sus tiempos son ilustrativos, sin atribuir ahorros reales.

En la vista TECH, `main · Mi trayectoria` es el eje visual y sigue mostrando los títulos oficiales; los empleos, cursos y reconocimientos permanecen en sus ramas de especialización. Las instrucciones y la leyenda desplegable se adaptan a dispositivos móviles.

## Mantener el contenido

Edita `source/src/career.json`, `source/src/presentation.json` y `source/src/emprendimiento.json`. Las fichas de emprendimiento solo enlazan dominios verificados; la identidad del cliente de la aplicación a medida no se publica sin confirmar autorización. Las plantillas están en `source/src/`; los generadores de HTML y SVG, en `source/`. Los controles y estilos compartidos están en `source/assets/`. Los archivos antiguos `assets/json/`, `data/` y los controladores de la versión anterior se conservan como historial; el currículum actual utiliza exclusivamente la fuente normalizada de `source/src/`.

Con Python 3.12, sin dependencias de producción:

```text
python tools/build_pages.py
python tools/validate_pages.py
python -m unittest discover -s source/tests
node --check assets/app.js
node --check assets/portrait.js
```

El constructor adapta enlaces, preferencias de audiencia y canonical a `/Porfolio/`; `source/dist/` es una carpeta intermedia ignorada por Git. No se debe publicar configuración de Sites ni copiar documentos personales de verificación. La descarga principal enlaza `assets/cv-juan-antonio-sanchez-plaza-senior-php.pdf`, CV con perfil PHP sénior y estructura de lectura lineal. Las tres variantes pueden regenerarse mediante `python tools/build_cvs.py` tras construir las páginas, en un entorno con Chrome y pdftotext. El CV sénior y el general comparten los cinco casos destacados del portfolio. La trayectoria completa conserva su enfoque cronológico. La revisión visual sigue siendo necesaria antes de publicar. He desarrollado o mantenido 8 aplicaciones y he llegado a atender 10 centros (actualmente 4, con unos 60–80 usuarios por centro). El comparador de nóminas de la CAM ahorra unas 8–10 horas de revisión por centro al mes. Otra herramienta, independiente, cifra cada nómina y la envía a su empleado.

## Visibilidad SEO

Las páginas de RR. HH. y TECH contienen HTML indexable con el nombre completo en el título, la descripción, el contenido y datos estructurados de persona (`ProfilePage` / `Person`). Se mantienen canónicas diferenciadas, `robots.txt`, `sitemap.xml`, Open Graph y enlaces a LinkedIn y GitHub. El fichero `source/build.py` es la fuente de metadatos de publicación; los artefactos estáticos se regeneran con `python tools/build_pages.py`. La indexación y las posiciones no están garantizadas: requieren publicación y rastreo por buscadores.

## Publicación

GitHub Pages utiliza `main` y la carpeta raíz. Los archivos HTML de la raíz y sus secciones ya están construidos; `.nojekyll` conserva su tratamiento estático. Antes de integrar un cambio, regenera, valida y revisa su PR. No es necesario instalar Python ni ejecutar un backend en el alojamiento.

Las rutas antiguas de sobre mí, cursos y proyectos conducen a las secciones actuales mediante destinos locales fijos. Los casos corporativos se describen sin enlaces privados, código empresarial, nóminas o registros de alumnos. En las páginas, fichas y currículums se emplean denominaciones funcionales, como «software corporativo propio de la empresa» y «software especializado de RR. HH.», en lugar de los nombres de las aplicaciones internas. La beta de tutorías conserva su validación pendiente y la modernización técnica su estado de evolución.

Las preferencias de tema y audiencia se guardan solo en el navegador; no hay formularios de envío, analítica añadida o cuentas de usuario. El código ofrece estructura accesible, estados textuales y navegación por teclado. SonarQube y escáneres dedicados no forman parte de una certificación de esta entrega.

## Nota sobre el nombre «Porfolio» (diciembre de 2026)

El texto visible ya dice «Portfolio»; lo que conserva la grafía «Porfolio» es el nombre del repositorio y, por tanto, la URL de GitHub Pages. Renombrar el repositorio a «Portfolio» rompería `https://djsabas.github.io/Porfolio/` sin redirección, porque GitHub no redirige las URL de sitios de proyecto de Pages al renombrar. Si se decide corregir también la URL, debe hacerse como migración coordinada aparte: renombrar el repositorio, regenerar con la nueva base `/Portfolio/` (constantes `ORIGIN` y `PREFIX` en `tools/build_pages.py`) y actualizar los enlaces externos ya compartidos, como el de LinkedIn. Idealmente, valorar antes un dominio propio.

# Se validan contratos reales de navegación del sitio publicado bajo una subcarpeta.
from pathlib import Path
# Se interpreta HTML sin ejecutar scripts o consultar servicios externos.
from html.parser import HTMLParser
# Se separan fragmentos y consultas antes de comprobar archivos locales.
from urllib.parse import urlsplit, unquote
# Se compara la representación con la fuente curricular común.
import json
# Se detectan versiones técnicas mediante patrones generales, sin publicarlas en las reglas.
import re
# Se fija la raíz de los archivos que publica Pages.
ROOT = Path(__file__).resolve().parents[1]
# Se mantiene un inventario explícito de las páginas principales generadas.
PAGES = ['index.html', 'rrhh/index.html', 'tech/index.html', 'cv/index.html', 'privacidad/index.html', 'fuentes/index.html']
# Se añaden los casos actuales sin duplicar su catálogo.
PAGES += ['casos/' + case['id'] + '/index.html' for case in json.loads((ROOT / 'source/src/presentation.json').read_text(encoding='utf-8'))['cases']]
# Se incluyen la portada de emprendimiento y todas sus fichas individuales.
PAGES += ['emprendimiento/index.html'] + ['emprendimiento/' + item['id'] + '/index.html' for item in json.loads((ROOT / 'source/src/emprendimiento.json').read_text(encoding='utf-8'))['products']]
# Se acumulan errores de todos los documentos antes de emitir el resultado.
errors = []
# Se reúnen enlaces y recursos que realmente aparecen en los atributos del documento.
class PageProbe(HTMLParser):
    # Se inicializan las colecciones de una página aislada.
    def __init__(self):
        # Se utiliza el parser estándar sin dependencias adicionales.
        super().__init__()
        # Se conserva el inventario de referencias e identificadores.
        self.references, self.ids = [], []
    # Se analizan atributos relevantes sin interpretar contenido de scripts.
    def handle_starttag(self, tag, attrs):
        # Se convierten los atributos en un mapa local.
        attrs = dict(attrs)
        # Se recopilan las referencias de navegación y recursos.
        self.references.extend(attrs[key] for key in ['href', 'src'] if key in attrs)
        # Se comprueba también que los identificadores del documento sean únicos.
        if 'id' in attrs:
            # Se registra la referencia declarada por este elemento.
            self.ids.append(attrs['id'])
# Se verifica cada página principal con el mismo prefijo público.
for name in PAGES:
    # Se abre únicamente una ruta conocida del constructor.
    content = (ROOT / name).read_text(encoding='utf-8')
    # Se impide divulgar las versiones concretas de los entornos PHP corporativos.
    if re.search(r'\bPHP\s+\d+\.\d+\b|\b\d+\.\d+\s*(?:→|a)\s*(?:PHP\s*)?\d+\.\d+\b', content, flags=re.IGNORECASE):
        # Se evita publicar información técnica interna en páginas accesibles.
        errors.append(name + ': versiones corporativas de PHP expuestas')
    # Se inspecciona la página generada, no una copia escrita para las pruebas.
    probe = PageProbe()
    # Se extraen sus atributos de navegación.
    probe.feed(content)
    # Se impide publicar IDs repetidos que rompan fichas, filtros o anclas.
    if len(probe.ids) != len(set(probe.ids)):
        # Se identifica la página sin imprimir su contenido profesional.
        errors.append(name + ': identificadores duplicados')
    # Se comprueba que los metadatos principales identifiquen el sitio de GitHub.
    if 'rel="canonical" href="https://djsabas.github.io/Porfolio/' not in content:
        # Se distingue la URL canónica de enlaces de fuente a otros sitios.
        errors.append(name + ': canonical de Pages ausente')
    # Se garantiza que el alias compartido redirige a la vista de RR. HH. de la raíz.
    if name == 'rrhh/index.html' and 'content="0;url=/Porfolio/?view=hr"' not in content:
        # Se evita que una regeneración rompa el acceso directo desde enlaces antiguos.
        errors.append(name + ': redirección a RR. HH. ausente')
    # Se comprueba que la vista técnica explica main sin cambiar su clasificación académica.
    if name == 'tech/index.html' and ('main · Mi trayectoria' not in content or 'graph-reading-guide' not in content or 'graph-help' not in content):
        # Se evita publicar un mapa sin las ayudas de lectura aprobadas.
        errors.append(name + ': falta la guía explicativa del mapa')
    # Se revisan todas las referencias que apuntan al alojamiento local.
    for reference in probe.references:
        # Se ignoran enlaces externos y anclas internas, que no son rutas de archivo.
        if not reference.startswith('/'):
            # Se continúa con el siguiente recurso de este documento.
            continue
        # Se exige el prefijo del proyecto incluso al alternar de audiencia.
        if not reference.startswith('/Porfolio/'):
            # Se impide navegar accidentalmente al sitio raíz de la cuenta.
            errors.append(name + ': referencia fuera de /Porfolio/')
            # Se evita interpretar como archivo una ruta ya inválida.
            continue
        # Se obtiene una ruta local sin parámetros o fragmentos.
        relative = unquote(urlsplit(reference).path[len('/Porfolio/'):])
        # Se resuelve el archivo dentro de la raíz del repositorio.
        target = (ROOT / relative).resolve()
        # Se protege también la validación frente a referencias con traversal.
        if not target.is_relative_to(ROOT):
            # Se registra el intento sin leer archivos externos.
            errors.append(name + ': ruta fuera del repositorio')
            # Se continúa sin consultar el destino externo al proyecto.
            continue
        # Se interpreta una ruta de sección como su documento index.html.
        target = target / 'index.html' if target.is_dir() else target
        # Se comprueba la existencia del recurso público que se enlaza.
        if not target.is_file():
            # Se identifica un enlace roto sin seguirlo por red.
            errors.append(name + ': recurso no encontrado ' + relative)
# Se preserva la selección pública de cuatro repositorios y se prioriza la skill propia.
projects = json.loads((ROOT / 'source/src/career.json').read_text(encoding='utf-8'))['projects']
# Se comprueba que el primer destacado es el conjunto público de skills de seguridad.
if len(projects) != 4 or projects[0]['repo'] != 'Skill-desarrollo-seguro' or any(project['repo'] == 'OCR-para-PDF' for project in projects):
    # Se señala una regresión en el catálogo profesional publicado.
    errors.append('proyectos: selección pública incorrecta')
# Se confirma que ambas audiencias enlazan al nuevo caso y conservan el repositorio público.
for name in ['index.html', 'tech/index.html']:
    # Se lee únicamente el HTML estático publicado para la audiencia correspondiente.
    page = (ROOT / name).read_text(encoding='utf-8')
    # Se comprueba el destino interno sin aceptar el caso OCR antiguo como destacado.
    if '/Porfolio/casos/sabas-secure-development/' not in page or '/Porfolio/casos/ocr-pdf/' in page:
        # Se evita que una regeneración devuelva el proyecto sustituido.
        errors.append(name + ': falta el nuevo caso de seguridad')
    # Se exige el destino exacto del repositorio verificado públicamente.
    if 'https://github.com/djSaBaS/Skill-desarrollo-seguro' not in page:
        # Se identifica la pérdida del enlace a la herramienta publicada.
        errors.append(name + ': falta el repositorio de seguridad')
# Se comunica un resultado compacto para desarrollo y publicación.
print(json.dumps({'pages': len(PAGES), 'errors': errors}, ensure_ascii=False))
# Se entrega un fallo explícito cuando no se cumplen los contratos.
raise SystemExit(bool(errors))

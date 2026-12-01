# Se generan fichas de emprendimiento desde datos editoriales locales.
from html import escape
# Se validan identificadores antes de crear rutas públicas.
import re

# Se mantiene una ruta pública estable para la tercera área.
AREA = 'emprendimiento'
# Se limita la navegación externa a destinos comprobados.
VERIFIED_LINKS = {'https://www.jmmoldes.com/', 'https://jasd.es/'}

# Se devuelve navegación accesible e independiente de JavaScript.
def area_navigation():
    # Se evita transferir filtros de la trayectoria a esta área.
    return '<nav class="mode-switch entrepreneurship-nav" aria-label="Áreas del portfolio"><a href="/?view=hr">RR. HH.</a><a href="/tech/">TECH</a><a href="/emprendimiento/" aria-current="page">Emprendimiento</a></nav>'

# Se escapa cada campo antes de incorporarlo al documento HTML.
def field(item, key):
    # Se conservan vacíos los datos que el titular no ha proporcionado.
    return escape(item.get(key, ''), quote=True)

# Se genera la ficha de un proyecto sin publicar enlaces privados.
def card(item, detail=False):
    # Se distingue el estado textual del periodo de actividad.
    parts = ['<article class="project-card"><div class="project-content">', f'<h3>{field(item, "name")}</h3>', f'<p class="case-status">{field(item, "state")} · {field(item, "period")}</p>']
    # Se incluyen únicamente las propiedades editoriales existentes.
    for key, label in [('sector', 'Sector'), ('description', ''), ('stack', 'Tecnologías'), ('visibility', 'Visibilidad'), ('goal', 'Objetivo')]:
        # Se evita mostrar etiquetas sin contenido.
        if item.get(key):
            # Se codifica el texto sin interpretar HTML de entrada.
            parts.append(f'<p>{("<strong>" + label + ":</strong> ") if label else ""}{field(item, key)}</p>')
    # Se publica un enlace externo solo si pertenece al conjunto comprobado.
    if item.get('url') in VERIFIED_LINKS:
        # Se utiliza una etiqueta de enlace descriptiva.
        parts.append(f'<a class="text-link" href="{field(item, "url")}" rel="noopener noreferrer">Visitar web de {field(item, "name")} ↗</a>')
    # Se enlaza la página individual cuando existe un identificador validado.
    if not detail and item.get('id'):
        # Se rechazan identificadores que puedan alterar la ruta de destino.
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', item['id']):
            # Se detiene la generación ante un dato inválido.
            raise ValueError('Identificador de proyecto no válido')
        # Se ofrece una navegación interna real y accesible.
        parts.append(f'<a class="text-link" href="/{AREA}/{field(item, "id")}/">Ver ficha de {field(item, "name")} ↗</a>')
    # Se cierra el artículo semántico.
    return ''.join(parts) + '</div></article>'

# Se agrupan las fichas sin confundir clientes con productos propios.
def section(title, items):
    # Se mantiene el diseño de tarjetas compartido con la vista técnica.
    return f'<section><h2>{escape(title)}</h2><div class="projects-grid">' + ''.join(card(item) for item in items) + '</div></section>'

# Se genera la portada y las fichas individuales de emprendimiento.
def entrepreneurship_pages(data):
    # Se identifica el proyecto cuya titularidad no se ha especificado.
    historical = [item for item in data['products'] if item['id'] == 'diario-el-viso']
    # Se mantiene la clasificación explícita de las iniciativas propias.
    products = [item for item in data['products'] if item['id'] != 'diario-el-viso']
    # Se inicia el contenido con navegación y alcance editorial.
    body = area_navigation() + '<p class="eyebrow">feature/emprendimiento · desde 2000</p><p>Iniciativas independientes de Juan Antonio Sánchez Plaza: tecnología, productos propios, servicios digitales y eventos. Las etapas pueden coexistir con la trayectoria laboral sin implicar dedicación exclusiva.</p>'
    # Se separan las iniciativas comerciales de los servicios para terceros.
    body += section('Productos e iniciativas propias', products)
    # Se identifica la actividad editorial de titularidad no confirmada.
    body += section('Otros proyectos editoriales', historical)
    # Se muestra la experiencia web y sus tecnologías sin atribuir autorías no confirmadas.
    body += '<section><h2>Desarrollo y mantenimiento web para clientes</h2><p>' + escape(data['webStack']) + '</p><p>Las fechas reflejan los trabajos realizados, no necesariamente la disponibilidad actual de los sitios.</p><div class="projects-grid">' + ''.join(card(item) for item in data['clients']) + '</div></section>'
    # Se describe el software a medida sin identificar al cliente no autorizado.
    body += section('Aplicaciones a medida', data['software'])
    # Se presentan los eventos y su estado sin atribuir actividad continua.
    dj = data['dj']
    # Se codifican también los textos de la trayectoria artística.
    body += f'<section><h2>{field(dj, "name")} · DJ y eventos</h2><p>{field(dj, "period")} · {field(dj, "state")}</p><ul>' + ''.join(f'<li>{escape(item)}</li>' for item in dj['items']) + '</ul></section>'
    # Se declara la fecha de revisión y las limitaciones de los dominios.
    body += '<p class="section-note">Información facilitada por el titular. Revisión: 30 de noviembre de 2026. Solo se enlazan dominios cuya página y actividad se han podido comprobar. No se divulgan repositorios privados, credenciales ni datos corporativos.</p><p><a class="text-link" href="/?view=hr#contacto">Contacto para colaboraciones y oportunidades comerciales ↗</a></p>'
    # Se crea un registro para la portada indexable.
    pages = [(AREA, 'Emprendimiento y proyectos personales', body, 'Emprendimiento de Juan Antonio Sánchez Plaza: StatsFut, El Mentiroso del Fútbol, proyectos web, software a medida y DJ SaBaS.')]
    # Se valida cada identificador antes de utilizarlo en una ruta.
    for item in data['products']:
        # Se fuerza la misma validación que aplica la portada.
        card(item)
        # Se ofrece una ficha individual sin dependencia de scripts.
        detail_body = area_navigation() + '<p><a class="text-link" href="/emprendimiento/">← Todos los proyectos</a></p>' + card(item, detail=True)
        # Se conserva una descripción específica para buscadores.
        pages.append((f'{AREA}/{item["id"]}', item['name'], detail_body, item['description']))
    # Se devuelve el catálogo completo para el generador y el sitemap.
    return pages

# Se aporta un resumen independiente y breve para el CV profesional.
def entrepreneurship_cv(data):
    # Se conserva el foco técnico sin confundir pruebas con comercialización.
    return '<h2>Emprendimiento y proyectos propios</h2>' + ''.join(f'<article class="cv-entry"><h3>{field(item, "name")} | {field(item, "period")}</h3><p>{field(item, "state")}. {field(item, "description")} {field(item, "stack")}.</p></article>' for item in data['products'][:2]) + '<p>Desarrollo y mantenimiento de sitios WordPress, proyectos editoriales, comercio electrónico y software a medida. <a href="/emprendimiento/">Consultar trayectoria independiente completa</a>.</p>'

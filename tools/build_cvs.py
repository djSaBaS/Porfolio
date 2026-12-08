# Se generan tres CV de texto seleccionable a partir del contenido local autorizado.
import html
# Se leen los datos editoriales normalizados.
import json
# Se comprueba la disponibilidad de los programas del entorno de construcción.
import shutil
# Se ejecutan comandos con argumentos fijos, sin intérprete de comandos.
import subprocess
# Se aíslan los documentos temporales del directorio público.
import tempfile
# Se resuelven rutas relativas al propio repositorio.
from pathlib import Path
# Se importa solo el renderizador local de los destacados profesionales.
import sys

# Se identifica la raíz sin depender del directorio de ejecución.
ROOT = Path(__file__).resolve().parents[1]
# Se fija el destino autorizado de los documentos.
ASSETS = ROOT / 'assets'
# Se reutiliza el catálogo del portfolio sin duplicar la lógica editorial.
sys.path.insert(0, str(ROOT / 'source'))
from presentation import cv_highlights
# Se carga la cronología profesional normalizada.
CAREER = json.loads((ROOT / 'source/src/career.json').read_text(encoding='utf-8'))
# Se carga el catálogo de emprendimiento aprobado.
ENTRE = json.loads((ROOT / 'source/src/emprendimiento.json').read_text(encoding='utf-8'))
# Se lee el mismo orden de casos que ven las dos audiencias en el portfolio.
PRESENTATION = json.loads((ROOT / 'source/src/presentation.json').read_text(encoding='utf-8'))
# Se mantiene un estilo de impresión A4, sin recursos remotos ni JavaScript.
CSS = '@page{size:A4;margin:13mm}body{font-family:Arial,sans-serif;font-size:10pt;line-height:1.32;color:#17212b}h1{font-size:23pt;margin:0 0 4pt}h2{font-size:14pt;color:#18554e;border-bottom:1px solid #aebdbb;margin:14pt 0 6pt;break-after:avoid}h3{font-size:11pt;margin:8pt 0 2pt;break-after:avoid}p{margin:2pt 0 5pt}article{break-inside:avoid}a{color:#18554e;text-decoration:none}ul{margin:3pt 0 6pt;padding-left:17pt}.compact{font-size:9pt;line-height:1.23}.compact h2{margin:9pt 0 3pt}.compact h3{margin:6pt 0 2pt}.compact .cv-training{break-before:page}.general{line-height:1.28}.general h2{margin-top:12pt}.general h3{margin-top:7pt}'

# Se escapa cualquier valor editorial antes de incorporarlo al HTML.
def esc(value):
    # Se utiliza el escape estándar con protección de atributos.
    return html.escape(str(value), quote=True)

# Se genera una entrada curricular compacta y semántica.
def entry(title, period, description, stack=''):
    # Se conserva la fecha y se añade la tecnología solo cuando existe.
    return f'<article><h3>{esc(title)}</h3><p><strong>{esc(period)}</strong></p><p>{esc(description)}</p>' + (f'<p>{esc(stack)}</p>' if stack else '') + '</article>'

# Se compone la cabecera común sin información confidencial.
def header(subtitle):
    # Se conservan el nombre y los canales de contacto ya autorizados.
    # La fecha se actualiza solo en los dos PDF de esta revisión.
    updated = '08/12/2026' if subtitle != 'Trayectoria completa' else '01/12/2026'
    return '<h1>Juan Antonio Sánchez Plaza</h1><p><strong>' + esc(subtitle) + '</strong> · Madrid, España</p><p>juanantoniosanchezplaza@hotmail.com · github.com/djSaBaS · linkedin.com/in/juanantoniosanchezplaza</p><p>djsabas.github.io/Porfolio/ · Actualizado: ' + updated + '</p>'

# Se crea un resumen de los dos productos con su estado real.
def products_summary():
    # Se distingue la fase de desarrollo de una comercialización efectiva.
    return '<h2>Productos propios en desarrollo</h2>' + ''.join(entry(item['name'], item['period'] + ' · ' + item['state'], item['description'], item.get('stack', '')) for item in ENTRE['products'][:2])

# Se genera la versión profesional sin reconstruir datos que no existen.
def professional_body():
    # Se reutiliza el CV HTML normalizado y ya anonimizado.
    content = (ROOT / 'cv/index.html').read_text(encoding='utf-8')
    # Se conserva el cuerpo normalizado a partir del perfil, sin repetir la cabecera.
    profile = '<h2>Perfil profesional</h2>'
    # Se separa la navegación y la cabecera originales del documento.
    main = content.split(profile, 1)[1].split('</main>', 1)[0]
    # Se incluye únicamente el contenido profesional y los proyectos autorizados.
    return header('CV sénior PHP / Full Stack') + profile + main

# Se genera una trayectoria general o completa a partir de los datos existentes.
def chronology_body(full):
    # Se conserva el perfil técnico como contexto, sin mezclar empleos y proyectos.
    parts = [header('Trayectoria completa' if full else 'CV profesional y proyectos personales'), '<h2>Perfil profesional</h2><p>Soy desarrollador web sénior especializado en PHP y MySQL/MariaDB. Trabajo con JavaScript, Python y WordPress, desarrollo nuevas funcionalidades, mantengo aplicaciones y automatizo procesos.</p><h2>Experiencia profesional</h2>']
    # Se ordena la experiencia de la más reciente a la histórica.
    events = sorted(CAREER['events'], key=lambda item: (item['start'], item['id']), reverse=True)
    # Se mantienen todos los empleos en ambas versiones.
    for event in events:
        # Se evita atribuir los proyectos independientes a una relación laboral.
        if event['kind'] == 'work':
            # Se conserva la descripción y el periodo facilitados por el titular.
            # El CV completo conserva su redacción; la selección usa la síntesis actualizada.
            summary = event['summary'] if full else event.get('cvSummary', event['summary'])
            parts.append(entry(event['title'] + ' · ' + event['entity'], event['dates'], summary, ', '.join(event['skills'])))
    # El CV general incorpora los casos del portfolio sin cambiar la trayectoria completa.
    if not full:
        parts.append(cv_highlights(PRESENTATION, CAREER['projects']))
    # Se describen los productos propios, incluyendo los estados de actividad.
    parts.append('<h2>Emprendimiento y proyectos propios</h2>')
    # Se publica el catálogo independiente sin atribuir titularidad no confirmada.
    for item in ENTRE['products']:
        # Se reserva el proyecto de titularidad no confirmada para otra sección.
        if item['id'] != 'diario-el-viso':
            # Se mantiene el estado individual de cada iniciativa.
            parts.append(entry(item['name'], item['period'] + ' · ' + item['state'], item['description'], item.get('stack', '')))
    # Se separa el proyecto editorial histórico sin atribuir propiedad.
    parts.append('<h2>Otros proyectos editoriales</h2>')
    # Se recupera exclusivamente el proyecto de titularidad no confirmada.
    historical = next(item for item in ENTRE['products'] if item['id'] == 'diario-el-viso')
    # Se mantiene la actividad documentada y su estado histórico.
    parts.append(entry(historical['name'], historical['period'], historical['description'], historical.get('stack', '')))
    # Se distinguen los trabajos realizados para clientes.
    parts.append('<h2>Desarrollo y mantenimiento web para clientes</h2><p>' + esc(ENTRE['webStack']) + '</p>')
    # Se conservan nombres, periodos y autoría cuando consta.
    for item in ENTRE['clients']:
        # Se incorpora el alcance profesional, sin dominios no verificados.
        parts.append(entry(item['name'], item['period'] + ' · ' + item['state'], item['description'], item.get('stack', '')))
    # Se separa el desarrollo de aplicaciones a medida.
    parts.append('<h2>Software a medida</h2>')
    # Se evita divulgar la identidad del cliente sin confirmación.
    for item in ENTRE['software']:
        # Se preserva el alcance técnico y el estado operativo no confirmado.
        parts.append(entry(item['name'], item['period'] + ' · ' + item['state'], item['description'], item['stack']))
    # Se conserva la cronología de DJ y eventos.
    dj = ENTRE['dj']
    # Se mantiene el carácter intermitente de la actividad.
    parts.append('<h2>DJ SaBaS y eventos</h2><p>' + esc(dj['period'] + ' · ' + dj['state']) + '</p><ul>' + ''.join('<li>' + esc(item) + '</li>' for item in dj['items']) + '</ul>')
    # Se separa la formación del historial profesional.
    parts.append('<h2>Formación y reconocimientos</h2>')
    # Se conserva toda la formación en el CV completo y la oficial o reciente en el general.
    for event in events:
        # Se excluyen los empleos y los proyectos ya descritos.
        if event['kind'] in {'education', 'recognition'} and (full or event['official'] or event['start'] >= '2023'):
            # Se preserva la naturaleza de cada acreditación.
            parts.append(entry(event['title'] + ' · ' + event['entity'], event['dates'], event['category'], ', '.join(event['skills'])))
    # Se devuelve el contenido de lectura lineal para impresión.
    return ''.join(parts)

# Se prepara un documento independiente y sin recursos externos.
def document(title, body, compact=False, general=False):
    # Se mantiene la codificación y el idioma correctos.
    # Se ajusta el espaciado del CV general sin alterar la trayectoria completa.
    layout = 'compact' if compact else 'general' if general else ''
    return '<!doctype html><html lang="es"><head><meta charset="utf-8"><title>' + esc(title) + '</title><style>' + CSS + '</style></head><body class="' + layout + '">' + body + '</body></html>'

# Se construye cada PDF y se comprueba que contiene texto recuperable.
def generate():
    # Se utiliza Chrome local del entorno de compilación.
    chrome = shutil.which('google-chrome') or shutil.which('chromium')
    # Se exige una herramienta de extracción de texto para comprobar el resultado.
    pdftotext = shutil.which('pdftotext')
    # Se detiene la generación si falta alguna herramienta.
    if not chrome or not pdftotext:
        # Se evita reemplazar documentos con resultados no comprobados.
        raise RuntimeError('Se requiere Chrome y pdftotext')
    # Se define el destino de cada variante sin utilizar entradas externas.
    variants = [
        ('cv-juan-antonio-sanchez-plaza-senior-php.pdf', professional_body(), True),
        ('cv-juan-antonio-sanchez-plaza.pdf', chronology_body(False), False),
        ('cv-completo-juan-antonio-sanchez-plaza.pdf', chronology_body(True), False),
    ]
    # Se generan primero todos los documentos en un directorio aislado.
    with tempfile.TemporaryDirectory() as folder:
        # Se utiliza una ruta controlada para los documentos temporales.
        tmp = Path(folder)
        # Se verifica cada variante antes de reemplazar los PDF publicados.
        for filename, body, compact in variants:
            # Se crea un HTML exclusivamente a partir de datos locales.
            source = tmp / (filename + '.html')
            # Se codifican los acentos y el marcado con UTF-8.
            source.write_text(document(filename, body, compact, general=filename == 'cv-juan-antonio-sanchez-plaza.pdf'), encoding='utf-8')
            # Se reserva el resultado fuera del árbol público.
            output = tmp / filename
            # Se utiliza un perfil temporal y se desactiva la red de fondo del navegador.
            subprocess.run([chrome, '--headless', '--disable-gpu', '--disable-background-networking', '--no-pdf-header-footer', f'--user-data-dir={tmp / "profile"}', f'--print-to-pdf={output}', source.as_uri()], check=True, timeout=90, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            # Se extrae texto del PDF producido y no del HTML original.
            result = subprocess.run([pdftotext, str(output), '-'], check=True, timeout=30, capture_output=True, text=True)
            # Se exige que todos los documentos contengan los dos proyectos y el titular.
            if not all(term in result.stdout for term in ('Juan Antonio Sánchez Plaza', 'StatsFut', 'El Mentiroso del Fútbol')):
                # Se bloquea la sustitución si el contenido esperado no se puede recuperar.
                raise RuntimeError('PDF incompleto: ' + filename)
        # Se reemplazan únicamente los tres documentos después de superar la verificación.
        for filename, _, _ in variants:
            # Se conserva el nombre público estable de cada descarga.
            shutil.copyfile(tmp / filename, ASSETS / filename)
    # Se comunica una validación de contenido sin imprimir datos curriculares.
    print('Tres PDF generados y verificados mediante extracción de texto.')

# Se permite ejecutar el constructor como herramienta independiente.
if __name__ == '__main__':
    # Se generan las tres variantes de CV.
    generate()

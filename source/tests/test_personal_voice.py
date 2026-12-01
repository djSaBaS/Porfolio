# Se verifica la voz personal y la navegación pública del portfolio.
import json
# Se leen únicamente las fuentes versionadas de contenido.
from pathlib import Path
# Se ejecutan las comprobaciones con el marco de pruebas estándar.
import unittest
# Se comprueban los patrones de lenguaje editorial que no deben reaparecer.
import re

# Se localiza el proyecto de forma independiente al directorio de ejecución.
ROOT = Path(__file__).resolve().parents[1]

# Se protegen las decisiones de presentación solicitadas.
class PersonalVoiceTests(unittest.TestCase):
    # Se verifica que las fichas no incluyen atribuciones a un narrador externo.
    def test_editorial_voice(self):
        # Se define el patrón de expresiones que deben quedar fuera del contenido público.
        forbidden = re.compile(r'según el titular|facilitad[oa]s? por (?:el|su) titular|declarad[oa]s? por el titular|aclarad[oa]s? por el titular|no se atribuye', re.I)
        # Se recorren las fuentes editoriales compartidas por las páginas y los CV.
        for name in ('career.json', 'presentation.json', 'emprendimiento.json'):
            # Se carga cada catálogo sin modificar su contenido.
            source = (ROOT / 'src' / name).read_text(encoding='utf-8')
            # Se garantiza que las fórmulas eliminadas no vuelvan a incorporarse.
            self.assertIsNone(forbidden.search(source), name)
        # Se verifica que el dato del evento permanece disponible.
        career = json.loads((ROOT / 'src/career.json').read_text(encoding='utf-8'))
        # Se identifica la ficha artística por su identificador estable.
        dj = next(event for event in career['events'] if event['id'] == 'entre-dj')
        # Se exige la conservación de la cifra de asistentes.
        self.assertIn('más de 700 asistentes', dj['summary'])

    # Se valida la cabecera simplificada y el acceso alternativo.
    def test_navigation(self):
        # Se inspecciona la plantilla que comparten RR. HH. y TECH.
        page = (ROOT / 'src/page.html').read_text(encoding='utf-8')
        # Se descarta la pestaña de emprendimiento junto al selector de vista.
        self.assertNotIn('<a href="/emprendimiento/">Emprendimiento</a>', page)
        # Se verifica que la sección de fuentes no está en el pie.
        self.assertNotIn('href="/fuentes/"', page)
        # Se comprueba que la trayectoria sigue enlazando a los proyectos independientes.
        trajectory = (ROOT / 'src/sections/trajectory.html').read_text(encoding='utf-8')
        # Se conserva un enlace interno accesible sin JavaScript.
        self.assertIn('href="/emprendimiento/"', trajectory)

    # Se evita mostrar comparaciones de fechas entre actividades distintas.
    def test_no_calendar_overlap_notes(self):
        # Se comprueba el generador de fichas y la plantilla de trayectoria.
        for path in ('build.py', 'src/sections/trajectory.html'):
            # Se lee cada fuente que construye el contenido visible.
            source = (ROOT / path).read_text(encoding='utf-8')
            # Se exige que no se incorporen anotaciones editoriales de coincidencia.
            self.assertNotRegex(source, r'Coincidencias de calendario|Actividad simultánea con otras etapas|Los periodos pueden solaparse')

# Se comprueban las fronteras de publicación de los proyectos independientes.
import json
# Se localiza el catálogo sin utilizar servicios externos.
from pathlib import Path
# Se ejecutan las pruebas con la biblioteca estándar.
import unittest
# Se permite importar los módulos locales independientemente del orden de descubrimiento.
import sys
# Se fija la raíz de la fuente antes de importar sus módulos.
ROOT = Path(__file__).resolve().parents[1]
# Se añade únicamente la carpeta local del proyecto.
sys.path.insert(0, str(ROOT))
# Se importa el generador que produce las fichas reales.
from emprendimiento import card, entrepreneurship_pages, entrepreneurship_cv
# Se importa el modelo de rutas que usa el gráfico.
from graph import graph_routes, metro_graph

# Se validan los requisitos principales de la tercera área.
class EntrepreneurshipTests(unittest.TestCase):
    # Se utiliza el catálogo de producción de forma aislada.
    def setUp(self):
        # Se conserva la fuente sin modificaciones entre pruebas.
        self.data = json.loads((ROOT / 'src/emprendimiento.json').read_text(encoding='utf-8'))

    # Se comprueba que cada iniciativa tiene una página independiente.
    def test_pages_and_public_links(self):
        # Se obtiene el resultado real del generador.
        pages = entrepreneurship_pages(self.data)
        # Se exige la portada y las siete fichas sin rutas duplicadas.
        self.assertEqual(len(pages), 8)
        # Se comprueba la unicidad de las rutas.
        self.assertEqual(len({page[0] for page in pages}), len(pages))
        # Se exige un enlace verificado y ningún enlace a repositorios privados.
        self.assertIn('href="https://www.jmmoldes.com/"', pages[0][2])
        # Se incluye el segundo dominio cuya actividad ha sido comprobada.
        self.assertIn('href="https://jasd.es/"', pages[0][2])
        # Se protege la separación entre escaparate y código privado.
        self.assertNotIn('href="https://github.com/', pages[0][2])
        # Se verifica que el CV menciona los dos productos en desarrollo.
        self.assertIn('StatsFut', entrepreneurship_cv(self.data))
        # Se conserva el segundo producto en el resumen profesional.
        self.assertIn('El Mentiroso del Fútbol', entrepreneurship_cv(self.data))

    # Se verifica que contenido y enlaces no autorizados no se ejecutan.
    def test_escaping_and_url_allowlist(self):
        # Se usa un caso ficticio adversarial sin datos personales.
        item = {'id': 'prueba', 'name': '<script>alert(1)</script>', 'period': '2026', 'state': 'Prueba', 'url': 'javascript:alert(1)'}
        # Se obtiene el marcado real de la ficha.
        output = card(item)
        # Se exige que la etiqueta original permanezca como texto.
        self.assertNotIn('<script>', output)
        # Se rechaza el protocolo arbitrario como destino.
        self.assertNotIn('javascript:', output)
        # Se verifica el rechazo de rutas manipuladas.
        item['id'] = '../privado'
        # Se impide que el catálogo escriba fuera de la ruta pública.
        with self.assertRaises(ValueError):
            # Se ejecuta el renderer con el identificador inválido.
            card(item)

    # Se comprueba que la rama nace de main y se mantiene abierta.
    def test_branch_from_main(self):
        # Se lee la misma trayectoria que consume el gráfico publicado.
        career = json.loads((ROOT / 'src/career.json').read_text(encoding='utf-8'))
        # Se valida el modelo de ramas completo.
        route = graph_routes(career)['emprendimiento']
        # Se exige el origen solicitado por el titular.
        self.assertEqual(route['parent'], 'main')
        # Se exige el inicio real y un periodo abierto.
        self.assertEqual(route['periods'][0]['start'], '2000')
        # Se evita representar como finalizada una actividad con productos activos.
        self.assertIsNone(route['periods'][0]['end'])
        # Se comprueba que el resultado incorpora la rama en el SVG.
        self.assertIn('data-graph-branch="emprendimiento"', metro_graph(career))

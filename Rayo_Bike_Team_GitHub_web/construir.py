"""Genera la carpeta sitio/ a partir de fuente/plantilla.html. Solo usa Python 3.

Cada bloque de la plantilla lleva data-v con las páginas donde aparece.
"""
import json, re, shutil
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).parent
FUENTE, SALIDA = RAIZ / 'fuente', RAIZ / 'sitio'
DOMINIO = 'https://rayobiketeam.com'
WHATSAPP = 'https://wa.me/525653265720?text='

PAGINAS = {
    'inicio': ('Rayo Bike Team | Triatlón, ciclismo y running en Cuautitlán Izcalli', 'Entrenamientos personalizados de triatlón, ciclismo y carrera, a distancia y en grupo. Empieza desde tu nivel actual con Rayo Bike Team.'),
    'triatlon': ('Entrenamiento de triatlón | Rayo Bike Team', 'Prepara tu primer triatlón, Sprint, olímpico o 70.3 con un plan personalizado de natación, ciclismo y carrera.'),
    'ciclismo': ('Entrenamiento de ciclismo | Rayo Bike Team', 'Desde tus primeras rutas hasta un gran fondo, con un plan de ciclismo hecho para tu nivel, tus días y tu objetivo.'),
    'running': ('Entrenamiento de running | Rayo Bike Team', 'Empieza a correr o prepara 5K, 10K, medio maratón y maratón con un plan que avanza a tu ritmo.'),
    'metodologia': ('Metodología | Rayo Bike Team', 'Evaluación inicial, plan en TrainingPeaks, seguimiento y revisión de metas: así trabajamos en Rayo Bike Team.'),
    'equipo': ('Somos Rayo: historia y equipo | Rayo Bike Team', 'Conoce a los atletas, la historia y al entrenador de Rayo Bike Team, en Cuautitlán Izcalli.'),
    'planes': ('Planes y precios | Rayo Bike Team', 'Mensualidad de $950 MXN e inscripción de $600 MXN con playera. Consulta qué incluye el plan y sus condiciones.'),
    'eventos': ('Eventos y sesiones | Rayo Bike Team', 'Sesiones grupales y competencias confirmadas de Rayo Bike Team.'),
    'contacto': ('Contacto | Rayo Bike Team', 'Escríbenos por WhatsApp o llena el formulario para empezar a entrenar con Rayo Bike Team.'),
    'privacidad': ('Aviso de privacidad | Rayo Bike Team', 'Qué datos pide Rayo Bike Team, para qué los usa y cómo ejercer tus derechos.'),
    'terminos': ('Términos y condiciones | Rayo Bike Team', 'Precios, renovación, pausas, cancelaciones y reembolsos de Rayo Bike Team.'),
    'gracias': ('Gracias | Rayo Bike Team', 'Recibimos tu solicitud.'),
    'no-encontrada': ('Página no encontrada | Rayo Bike Team', 'No encontramos esta página.'),
}
DISCIPLINAS = {'triatlon': 'Triatlón', 'ciclismo': 'Ciclismo', 'running': 'Running'}
SIN_INDEXAR = {'gracias', 'no-encontrada'}


def ruta(p):
    return '/' if p == 'inicio' else f'/{p}/'


class Recorte(HTMLParser):
    """Ubica los elementos que no pertenecen a la página."""
    def __init__(self, texto, pagina):
        super().__init__(convert_charrefs=False)
        self.pagina, self.cortes, self.pila = pagina, [], None
        self.inicios = [0]
        for linea in texto.splitlines(True):
            self.inicios.append(self.inicios[-1] + len(linea))
        self.feed(texto)

    def pos(self):
        f, c = self.getpos()
        return self.inicios[f - 1] + c

    def handle_starttag(self, tag, attrs):
        if self.pila:
            if tag == self.pila[0]:
                self.pila[1] += 1
            return
        a = dict(attrs)
        fuera = 'data-v' in a and self.pagina not in a['data-v'].split()
        if fuera or a.get('data-no') == self.pagina:
            self.pila = [tag, 1, self.pos()]

    def handle_endtag(self, tag):
        if self.pila and tag == self.pila[0]:
            self.pila[1] -= 1
            if not self.pila[1]:
                self.cortes.append((self.pila[2], self.pos() + len(tag) + 3))
                self.pila = None


def pagina_html(cuerpo, p):
    for ini, fin in reversed(Recorte(cuerpo, p).cortes):
        cuerpo = cuerpo[:ini] + cuerpo[fin:]
    cuerpo = re.sub(r'(<[^>]*data-v="[^"]*"[^>]*?) hidden(?=[ >])', r'\1', cuerpo)
    cuerpo = re.sub(r' data-(?:v|no)="[^"]*"', '', cuerpo)

    de = f' de {DISCIPLINAS[p].lower()}' if p in DISCIPLINAS else ''
    general = f'¡Hola! Me interesan los entrenamientos personalizados{de} de Rayo Bike Team.'
    inscribir = (f'¡Hola! Me interesa inscribirme a los entrenamientos personalizados{de} de Rayo Bike Team.'
                 if de else '¡Hola! Me interesa inscribirme a Rayo Bike Team.')
    cuerpo = re.sub(r'data-wa(="inscribir")? href="[^"]*"',
                    lambda m: f'data-wa href="{WHATSAPP}{quote(inscribir if m[1] else general)}"', cuerpo)

    cuerpo = re.sub(r'<li><a href="#%s">' % re.escape(p), f'<li><a href="#{p}" aria-current="page">', cuerpo)
    cuerpo = re.sub(r'href="#([a-z-]+)"', lambda m: f'href="{ruta(m[1])}"' if m[1] in PAGINAS else m[0], cuerpo)
    cuerpo = re.sub(r'(?<=[", ])img/', '/img/', cuerpo)
    cuerpo = cuerpo.replace(' netlify-honeypot="empresa" novalidate', ' netlify-honeypot="empresa" action="/gracias/"')
    if p in DISCIPLINAS:
        cuerpo = cuerpo.replace(f'<option>{DISCIPLINAS[p]}</option>', f'<option selected>{DISCIPLINAS[p]}</option>')

    titulo, desc = PAGINAS[p]
    url = DOMINIO + ruta(p)
    if p in SIN_INDEXAR:
        seo = '<meta name="robots" content="noindex">'
    else:
        seo = (f'<link rel="canonical" href="{url}">\n<meta property="og:type" content="website">\n<meta property="og:locale" content="es_MX">\n'
               f'<meta property="og:title" content="{titulo}">\n<meta property="og:description" content="{desc}">\n<meta property="og:url" content="{url}">\n'
               f'<meta property="og:image" content="{DOMINIO}/img/compartir.jpg">\n<meta name="twitter:card" content="summary_large_image">')
    if p == 'inicio':
        datos = {'@context': 'https://schema.org', '@type': 'SportsOrganization', 'name': 'Rayo Bike Team', 'url': DOMINIO + '/',
                 'logo': DOMINIO + '/img/Rayo_Bike-13.webp', 'image': DOMINIO + '/img/compartir.jpg', 'email': 'hola@rayobiketeam.com',
                 'telephone': '+525653265720', 'sport': ['Triatlón', 'Ciclismo', 'Running'],
                 'address': {'@type': 'PostalAddress', 'addressLocality': 'Cuautitlán Izcalli', 'addressRegion': 'Estado de México', 'addressCountry': 'MX'},
                 'sameAs': ['https://www.instagram.com/rayobiketeam']}
        seo += '\n<script type="application/ld+json">' + json.dumps(datos, ensure_ascii=False) + '</script>'
    return f'''<!DOCTYPE html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
{seo}
<link rel="icon" href="/img/favicon.png">
<link rel="preload" href="/poppins-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/estilos.css">
</head>
<body>
{cuerpo.strip()}
<script src="/sitio.js" defer></script>
</body>
</html>
'''


def main():
    t = (FUENTE / 'plantilla.html').read_text('utf-8')
    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    SALIDA.mkdir()
    css = '\n'.join(x.strip() for x in re.findall(r'<style>(.*?)</style>', t, re.S))
    (SALIDA / 'estilos.css').write_text(css.replace('url(poppins', 'url(/poppins') + '\n', 'utf-8')
    cuerpo = t[t.index('<body>') + 6:t.index('<script>')]
    cuerpo = re.sub(r'<style>.*?</style>\n?', '', cuerpo, flags=re.S)
    cuerpo = re.sub(r'<!--.*?-->\n?', '', cuerpo, flags=re.S)
    for p in PAGINAS:
        destino = SALIDA / '404.html' if p == 'no-encontrada' else SALIDA / ruta(p).strip('/') / 'index.html'
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(re.sub(r'\n{3,}', '\n\n', pagina_html(cuerpo, p)), 'utf-8')
    shutil.copytree(FUENTE / 'img', SALIDA / 'img')
    for f in ('poppins-400.woff2', 'sitio.js'):
        shutil.copy(FUENTE / f, SALIDA)
    urls = ''.join(f'<url><loc>{DOMINIO}{ruta(p)}</loc></url>\n' for p in PAGINAS if p not in SIN_INDEXAR)
    (SALIDA / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', 'utf-8')
    (SALIDA / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n', 'utf-8')
    (SALIDA / '_headers').write_text('/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n/img/*\n  Cache-Control: public, max-age=604800\n/poppins-400.woff2\n  Cache-Control: public, max-age=31536000, immutable\n', 'utf-8')
    print(f'Listo: {len(PAGINAS)} páginas en {SALIDA}')


if __name__ == '__main__':
    main()

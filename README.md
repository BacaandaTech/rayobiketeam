# Rayo Bike Team · WEB-001-A · V1.1
Sitio estático sin compilación ni dependencias de Node. Publica esta carpeta (la que contiene index.html) en Netlify mediante Deploy manually o un repositorio con publish directory `.`. Para previsualizar localmente: `python -m http.server 8000` desde esta carpeta. Las rutas usan raíz del dominio.

## Antes de producción
- En Netlify, habilita la detección de Forms y vuelve a desplegar; verifica que aparezca `prospectos`, configura notificaciones y realiza una prueba real de envío. El formulario necesita Netlify para procesarse; no funciona como envío real en un servidor local.
- Revisa y completa el aviso de privacidad con identidad/domicilio del responsable, mecanismos de derechos y demás requisitos aplicables antes de captar datos. La página incluida es preliminar. Define política de pausas, cancelaciones y reembolsos antes de contratar.
- Confirma autorización de publicación de las fotografías (incluidos eventuales derechos de fotografía de competencias). No se alteraron rasgos, uniformes ni cuerpos; se aplicó orientación EXIF, reducción de tamaño y compresión WebP, con recorte visual CSS. Los 18 registros de origen corresponden a 16 fotografías únicas; inventario-fotos.json documenta duplicados. No se inventaron fotos, testimonios, fechas ni certificaciones. La certificación y experiencia del entrenador fueron proporcionadas por el responsable del equipo; falta verificar el documento acreditativo.
- La tipografía Poppins se carga desde Google Fonts con fallback local Arial; revisar esta conexión externa en aviso de privacidad. Komet no se distribuye ni se activa hasta confirmar su licencia web. No se incluyen archivos de fuentes.
- Los eventos `whatsapp_click`, `lead_form_start`, `lead_form_submit` y `lead_confirmation_page` se prepararon en dataLayer; no se envían a GA4 hasta configurar GTM/GA4 y el consentimiento correspondiente. El evento submit registra intento, no éxito; verificar conversiones con Netlify Forms. No se incluyen IDs de medición inventados.
- Configura dominio rayobiketeam.com y HTTPS, verifica sitemap y Search Console. No hay cambios en DNS ni publicación realizada desde este paquete.
- MI RAYO, autenticación, CSV y panel admin corresponden a fases posteriores. Los contenidos se modifican en HTML; no se incluye CMS. No se publican testimonios o calendario con datos inventados. 

## Estructura
`index.html` inicio; carpetas con páginas de disciplina, metodología, equipo, planes, eventos, contacto, privacidad, términos y gracias. `assets/css/site.css` diseño responsive; `assets/js/site.js` menú, UTMs y eventos; `assets/img/` imágenes WebP y logos; `netlify.toml` configuración; sitemap/robots/404.

## Cambios V1.1
Historia breve en inicio, historia completa y sección profesional en /equipo/, frase de marca en todos los pies de página. Se reutilizan las fotos 01 y 02 del lote original y se incorporan dos imágenes adicionales optimizadas. No se altera la configuración de Netlify ni el formulario. No se requieren variables nuevas.

## V1.2 — Editorial Sport
Rediseño global, heroes fotográficos comerciales, nueva fotografía de ciclismo y comunidad como protagonista en Somos Rayo. No cambia la configuración de Netlify ni los formularios.

# Sitio de Rayo Bike Team

Sitio estático para Netlify. No usa librerías.

## Publicar

**Con GitHub (recomendado).** Sube esta carpeta a tu repositorio y conéctalo en Netlify. `netlify.toml` ya trae la configuración. Si los archivos no quedan en la raíz del repositorio, indica la carpeta en *Base directory*.

**Sin GitHub.** Arrastra solo la carpeta `sitio/` a Netlify.

Prueba primero en una dirección temporal de Netlify antes de mover el dominio.

## Después del primer despliegue

1. Activa la detección de formularios en Netlify y vuelve a desplegar.
2. Envía una solicitud de prueba y confirma que aparece en el formulario `prospectos`.
3. Agrega una notificación por correo a hola@rayobiketeam.com y comprueba que llegue.
4. Revisa el sitio en tu celular, incluidos los botones de WhatsApp.
5. Conecta rayobiketeam.com, confirma HTTPS y registra `sitemap.xml` en Search Console.

## Editar

- `fuente/plantilla.html`: textos, secciones y estilos. Cada bloque indica en `data-v` en qué páginas aparece.
- `fuente/sitio.js`: menú, carruseles y formulario.
- `fuente/img/`: fotos y logos.
- `construir.py`: títulos, descripciones, dominio y mensajes de WhatsApp.

No edites `sitio/`: se vuelve a crear con `python3 construir.py`.

## Pendientes

- Domicilio completo en el aviso de privacidad y los términos.
- Revisión legal de ambos textos.
- Autorización de las personas que aparecen en las fotos y derechos de las fotos de competencias.
- Analítica (GA4 o GTM). Al agregarla, actualiza la sección de cookies del aviso.

# Rayo Bike Team: guía de estilo
> Adaptación de `DESIGN_SPORT.md` a las especificaciones WEB-001-A. Editorial, casi monocromo, con el rojo Rayo como única voz fuerte.

**Tema:** claro, con bandas oscuras y de color.

La tipografía enorme y la fotografía de borde a borde hacen el trabajo. No hay tarjetas, sombras ni degradados. El protagonista es el atleta y su proceso. El tono es cercano: español de México, sin intimidar a principiantes ni prometer resultados.

## Colores

| Nombre | Valor | Token | Uso |
|---|---|---|---|
| Negro profundo | `#111318` | `--negro` | Portadas, bandas oscuras y texto sobre blanco o verde |
| Blanco | `#FFFFFF` | `--blanco` | Bandas claras y texto sobre negro o rojo |
| Rojo Rayo | `#A3031E` | `--rojo` | Color principal: historia, cierre, menú móvil y precio |
| Verde Rayo | `#6C8E71` | `--verde` | Acento secundario: sesiones grupales. Lleva texto negro |
| Gris carbón | `#22262D` | `--carbon` | Fondo mientras carga una foto |
| Gris neutro | `#AEB4BD` | `--gris` | Texto secundario, solo sobre negro |

- No usar `#EF2559`.
- Rojo y verde se aplican como banda completa, nunca como detalle repartido. Máximo una banda verde por página.
- No poner texto rojo sobre negro ni gris neutro sobre blanco: no alcanzan el contraste AA.

## Tipografía

**Poppins**, peso 400 en todo el sistema. La jerarquía sale de la escala. Komet queda como opción si se confirma su licencia web.

| Rol | Tamaño | Interlineado | Tracking |
|---|---|---|---|
| Titular de portada | Llena el ancho de la pantalla | 1.04 | 0.1em, mayúsculas |
| Título de sección | 26 a 50px | 1.12 | 0.1em, mayúsculas |
| Subtítulo | 18px | 1.3 | 0.1em, mayúsculas |
| Cuerpo | 16 a 18px | 1.6 | 0.02em |
| Botones y navegación | 13px | 1.3 | 0.1em, mayúsculas |

El titular de portada se calcula con `(100vw - márgenes) / n`, donde `n` es el ancho de la línea más larga medido en em (`--n` en escritorio, `--m` en móvil). Si cambia el texto, hay que volver a medirlo.

## Espacio y forma

- Aire vertical por sección: 72px en móvil, 120px en escritorio.
- Márgenes laterales: 20 a 60px.
- Radio: 0 en todo, también en botones.
- Líneas de 1px para separar listas, precios y preguntas.
- Retícula: una columna o 50/50. En menos de 760px todo pasa a una columna.

## Logotipos

| Archivo | Dónde |
|---|---|
| `Rayo_Bike-11` (horizontal blanco) | Navegación sobre negro |
| `Rayo_Bike-12` (isotipo blanco) | Favicon sobre rojo y marca de agua en la banda de historia |
| `Rayo_Bike-13` (vertical con rojo) | Cierre del sitio, sobre blanco |

Los demás oficiales (07, 08, 09, 10, 14 y 15) siguen disponibles según el fondo. No deformar, recolorear ni redibujar.

## Fotografía

- Solo fotos reales del equipo, de borde a borde, sin radio ni sombra.
- El encuadre se resuelve con `object-position`; el archivo no se altera.
- Si una foto lleva texto encima, usa un velo negro plano al 50% y coloca el texto abajo, lejos de las caras.
- Prioridad a fotos grupales. Como máximo una foto individual del entrenador.

## Componentes

- **Botón:** rectangular, con fondo sólido y mínimo 50px de alto. Rojo con texto blanco sobre fondo blanco; blanco con texto negro sobre negro, rojo o foto; negro con texto blanco sobre verde. Los botones juntos miden lo mismo; en móvil se apilan a todo el ancho.
- **Carrusel del plan:** cambia cada 5 segundos, con botones de anterior, pausa y siguiente. Se detiene mientras alguien lo usa.
- **Mensajes de WhatsApp:** nombran la disciplina de la página abierta. Sin disciplina, usan el mensaje general. «Quiero inscribirme» lo dice de forma explícita.
- **Historia:** una sola columna de lectura, en capítulos cortos separados por líneas.
- **Navegación:** tres enlaces, logo al centro y cuatro enlaces. En menos de 1060px: menú, logo y WhatsApp.
- **Portada:** titular a todo el ancho, una frase, botones y foto a sangre.
- **Disciplina:** foto con título, frase y botón. Triatlón a todo el ancho; ciclismo y running en 50/50.
- **Bloque editorial:** texto y foto en 50/50.
- **Precio:** cifra gigante en rojo y desglose con líneas.
- **Formulario:** campos con línea inferior y etiqueta siempre visible. El error se explica debajo del campo.
- **Iconos:** SVG de trazo fino. Sin emojis ni símbolos Unicode.

## Ritmo de bandas en el inicio

Negro, fotos, blanco, negro, rojo, foto, blanco, verde, blanco, negro, blanco.

## Qué cambió respecto a DESIGN_SPORT.md

| Regla original | Ahora | Motivo |
|---|---|---|
| Sin ningún color en la interfaz | Bandas en rojo y verde | Paleta de marca |
| Negro `#000000` | `#111318` | Paleta de marca |
| Tracking 0.1em en todo | 0.02em en textos corridos | Lectura y accesibilidad |
| Todo en mayúsculas | Mayúsculas solo en títulos, botones y navegación | Lectura |
| Portada solo tipográfica | Titular y foto en la primera pantalla | Mostrar a los atletas |
| Texto centrado sobre la foto | Texto en la parte baja | No tapar caras |
| Botones redondeados de contorno | Rectangulares con fondo sólido | Más visibles |
| Sin formulario | Formulario de prospectos | Captación |
| Iconos de perfil y bolsa | WhatsApp | No es una tienda |

## Accesibilidad y movimiento

Objetivo WCAG 2.2 AA: foco visible, navegación por teclado, etiquetas reales y textos alternativos. El movimiento es mínimo y se apaga con `prefers-reduced-motion`.

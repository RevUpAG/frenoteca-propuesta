# Frenoteca — Sitio web

Nuevo sitio web de **Frenoteca S.A.S.** (Medellín, Colombia), por Rev Up Agency Group.

### ▶ Ver en vivo

**https://revupag.github.io/frenoteca-propuesta/**

Pensado primero para el celular y para público mayor: trato de «tú», letra de 18 px,
botones grandes con texto, pocas secciones.

---

## Qué contiene

| Ruta | Qué es |
|---|---|
| `index.html` | **Inicio**: llamar al fijo y WhatsApp, «¿Qué necesita?», por qué Frenoteca, cotización por WhatsApp, fotos del taller, opiniones, preguntas frecuentes y cómo llegar. |
| `<servicio>/` | **Una página por servicio** (pastillas, discos, campanas y zapatas, cilindros, mangueras) más **frenos para carros blindados** y **marcas**, cada una con título único y WhatsApp con código propio (`WEB-PAS`, `WEB-DIS`…). |
| `herramientas/generar.py` | Genera todas las páginas. **Los textos se editan aquí** y luego: `python3 herramientas/generar.py`. |
| `assets/css/brand.css` · `sitio.css` | Sistema de marca y estilos del sitio. |
| `assets/js/app.js` | Menú, «abierto ahora», cotización → WhatsApp, mapa bajo demanda, fotos ampliables y el Mustang que sigue el cursor (solo con mouse). Sin librerías. |

## Branding

Logo, color y fotos del cliente; nada se inventó.

- **Color** — rojo `#c52b2d`, tomado del logo nuevo (`LOGO FRENOTECA.ai`); antes se usaba el `#d41111` de la web vieja. Además negro `#000`, blanco, `#f3f3f3`, `#6a6a6a`, `#333a4d`, y el verde oficial de WhatsApp `#25d366` en sus botones. El rojo no varía en ningún estado (tampoco al pasar el mouse).
- **Tipografía** — **Nunito** en todo el sitio: sans redondeada, cercana y muy legible. Alojada en el propio sitio (WOFF2 latín, 4 pesos de ≈ 16 KB).
- **Logo** — el logo nuevo de Frenoteca (`LOGO FRENOTECA.ai`, entregado por el cliente). Los trazos vectoriales del archivo se convirtieron a SVG sin redibujar (`assets/img/logo-frenoteca.svg`, blanco para fondos rojos) y se comprobó superponiéndolos al original. El ícono de la pestaña y la imagen para compartir salen de las mesas de trabajo del mismo archivo.
- **Fotos** — las del taller son las publicadas en su web. Las de cada servicio (`assets/img/servicios/`) son fotos de estudio generadas con IA (Seedream 5 Pro, sin logos de marcas), aprobadas por Rev Up el 7 de octubre de 2026.

## Datos a confirmar con el cliente


- Años de experiencia: «más de 40 años en el mercado», según el cliente.
- Textos de señales, «qué incluye» y preguntas frecuentes de cada servicio: redactados por nosotros, a validar.
- Las reseñas se enlazan a Google (4,6 ★ · 360); no se muestran textos de reseñas inventados.
- Festivos: lista `FESTIVOS` en `assets/js/app.js` (aviso «abierto ahora» y cotizador). Cargar los del año siguiente cada diciembre, igual que en Google Business Profile.
- Contacto: todas las llamadas van al fijo (604) 448 2194; el celular 312 833 4755 se usa solo para WhatsApp.
- Horario: lunes a viernes 8:00 a. m. – 4:30 p. m. y sábados 8:00 a. m. – 1:00 p. m., jornada continua. No se reservan citas: se atiende en orden de llegada.
- Tono: profesional y claro; posicionamiento premium; nunca hablar de precio bajo, «barato», «económico» ni «descuento».

## SEO

- Palabras clave: frenos en Medellín (principal), talleres de frenos en Medellín, frenos cerca de mí, frenos y discos, discos de freno, empresa de frenos en Medellín, frenos premium en Medellín; y cada producto + «en Medellín».
- Cada página tiene título y descripción propios, `canonical`, datos estructurados (`AutoRepair`, `Service`, `BreadcrumbList`, `FAQPage`), `sitemap.xml` y `robots.txt`.
- **Al publicar en el dominio del cliente**: en `herramientas/generar.py` cambiar `BASE` por el dominio y poner `INDEXAR = True`. Mientras sea propuesta, el sitio no se indexa.
- Fuera del sitio, lo que más pesa en búsquedas locales («cerca de mí»): la ficha de Google Business Profile (categoría «Taller de frenos», fotos, horario, responder reseñas) y que nombre, dirección y teléfono sean idénticos en todos lados.

## WordPress (www.frenoteca.com)

El sitio se monta con el plugin propio **Frenoteca 2026** (`wordpress/frenoteca-2026/`). No toca el tema ni las páginas de WordPress.

1. `python3 herramientas/generar.py --wp` genera las páginas con rutas de frenoteca.com (indexables).
2. **Automático:** al subir a `main`, la Action `Publicar en WordPress` genera el plugin y lo sube por la API de cPanel (HTTPS 2083) a `wp-content/plugins/frenoteca-2026/` (requiere el secreto `CPANEL_TOKEN`; el FTP no sirve porque el firewall de Dongee bloquea los puertos de datos desde GitHub). A mano: copiar `assets/` al plugin, comprimirlo en ZIP y subirlo por cPanel.
3. **Ajustes → Frenoteca 2026**: vista previa solo para administradores (`/?f26=1`, salir con `/?f26=0`) y el interruptor que lo enciende para todos (purga LiteSpeed).
4. Con el sitio encendido, las URL anteriores redirigen (301): campanas, zapatas-de-frenos → campanas-y-zapatas; cilindro-maestro, cilindro-de-rueda → cilindros; taller, contáctenos, quiénes-somos, inicio → inicio. Mapa del sitio propio: `/frenoteca-sitemap.xml`.
5. Para volver al sitio anterior: apagar el interruptor o desactivar el plugin.

### Estado del servidor (9 nov 2026)
- Plugin Frenoteca 2026 **1.2.0** instalado por cPanel → Administrador de archivos (no hay usuario de WordPress del sitio real).
- `public_html/robots.txt`: archivo físico (antes de Yoast) con `Sitemap: https://www.frenoteca.com/frenoteca-sitemap.xml`.
- `public_html/.htaccess`: bloque «BEGIN Frenoteca» arriba del todo (redirección a https://www en un salto + `CacheLookup on`). Copia en `wordpress/para-subir/`.
- cPanel → Dominios → **Force HTTPS Redirect apagado** a propósito (si se enciende, vuelven los 2 saltos).
- PHP de la cuenta: **8.1** (cPanel → Seleccionar versión PHP, CloudLinux). Antes 7.4. Es la más alta que ofrece el hosting. TTFB ~0,6 s → ~0,4 s.

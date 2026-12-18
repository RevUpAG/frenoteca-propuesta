"""Genera el sitio de Frenoteca: inicio (index.html) y una página por servicio (<servicio>/index.html).

Uso:  python3 herramientas/generar.py
Todo el contenido vive aquí; cabecera, pie e iconos son comunes a todas las páginas.
"""
import json, os, sys, time
from guias import GUIAS
from urllib.parse import quote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = time.strftime("%Y%m%d%H%M")  # versión para romper la caché de CSS/JS
# Dos salidas: la propuesta (GitHub Pages, sin indexar) y `--wp`, el plugin de WordPress para www.frenoteca.com.
WP = "--wp" in sys.argv
BASE = "https://www.frenoteca.com/" if WP else "https://revupag.github.io/frenoteca-propuesta/"
ASSETS = BASE + "wp-content/plugins/frenoteca-2026/assets/" if WP else ""  # vacío = rutas relativas
INDEXAR = WP  # la propuesta no se indexa; el sitio real sí

# ---------------------------------------------------------------- Datos del negocio
GTM = "GTM-5DH8XRD"
WA = "573128334755"
CEL = "312 833 4755"
TEL = "(604) 448 2194"
TEL_HREF = "tel:+576044482194"
CEL_HREF = "tel:+573128334755"
EMAIL = "frenoteca@hotmail.com"
DIR = "Carrera 50 # 39-87, Medellín, Antioquia"
MAPS = "https://www.google.com/maps/search/?api=1&query=" + quote("Frenoteca S.A.S Carrera 50 39-87 Medellín")
WAZE = "https://www.waze.com/ul?ll=6.240469,-75.571513&navigate=yes"
RESENAS = MAPS
# Ficha de Google de Frenoteca: mismo CID del mapa incrustado (0x447979612f651610 en decimal)
FICHA_GOOGLE = "https://www.google.com/maps?cid=4934108325075031568"
MAPA_EMBED = ("https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d1983.0881946436834!2d-75.571513!3d6.240469"
              "!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x0%3A0x447979612f651610!2sFRENOTECA%20S.A.S!5e0!3m2!1ses!2sco!4v1599831261457!5m2!1ses!2sco")


def wa(servicio=None, code="INI"):
    """Enlace de WhatsApp con mensaje según el servicio y código de origen (para medir)."""
    txt = f"Hola Frenoteca, quisiera una cotización de {servicio}." if servicio else "Hola Frenoteca, quisiera información sobre sus servicios."
    return f"https://wa.me/{WA}?text=" + quote(txt)  # sin «Ref»: el mensaje queda limpio; GTM mide la página con location.pathname


# Tono: cercano, trato de «tú». Posicionamiento premium: nunca «económico», «barato» ni «descuento».
SERVICIOS = [
    dict(slug="revision-de-frenos", nombre="Revisión de frenos", msg="una revisión de frenos", code="REV", img="revision-de-frenos", icon="search",
         title="Revisión de Frenos en Medellín Sin Costo | Frenoteca",
         h1="Revisión de frenos sin costo", mismo_dia=True,
         alt="Revisión de frenos en Medellín: camioneta en el elevador del taller Frenoteca",
         desc="Revisión de frenos sin costo y sin cita en Medellín: pastillas, discos, campanas, líquido y mangueras. Te decimos qué necesita tu carro antes de cambiar nada.",
         intro="Revisamos tus frenos sin costo y sin cita: pastillas, discos, campanas, líquido y mangueras. Te mostramos qué encontramos antes de cambiar cualquier pieza.",
         parrafo="<strong>Revisión de frenos en Medellín</strong>: en Frenoteca la revisión es sin costo. Mientras otros talleres la cobran, nosotros revisamos todo el sistema, te explicamos el estado de cada pieza y solo cotizamos lo que de verdad hace falta. Estamos en la Carrera 50 # 39-87, cerca de ti, con más de 40 años como taller de frenos.",
         senales_t="¿Cuándo hacer una revisión de frenos?",
         senales=["Chillido o ruido metálico al frenar", "Vibración en el pedal o en el timón", "El pedal se siente blando o se va al fondo", "Testigo de frenos encendido en el tablero", "Antes de un viaje largo por carretera"],
         pasos_t="Así es la revisión de frenos",
         pasos=[("car", "Llegas sin cita", "Te atendemos en orden de llegada, de lunes a sábado."),
                ("search", "Revisamos el sistema", "Pastillas, discos, campanas, cilindros, mangueras y líquido."),
                ("chat", "Te mostramos el estado", "Te explicamos qué está bien y qué necesita cambio."),
                ("shield", "Tú decides", "La revisión no tiene costo, cambies o no alguna pieza.")],
         resenas=[("Luis Eduardo Alvarez Vera", "Me atrevería a decir que es el mejor lugar para hacer revisión y mantenimiento a cualquier tipo de auto en frenos. Buena atención, repuestos originales y precios justos."),
                  ("Ferney Posada", "Muy buena atención, buen espacio, con recepción para espera y muy puntuales en el tiempo de atención."),
                  ("Valentina Gomez", "Servicio excelente. Me sentí muy segura en dejar mi carro y me lo devolvieron en condición excelente.")],
         texto=[
             ("h2", "¿Qué incluye la revisión de frenos?"),
             ("ul", ["<strong>Pastillas y discos:</strong> medimos el desgaste de las pastillas y el espesor de los discos.",
                     "<strong>Campanas y zapatas:</strong> revisamos el freno trasero en los carros que lo usan, y el freno de mano.",
                     "<strong>Circuito hidráulico:</strong> buscamos fugas en <a href=\"{s}cilindros/\">cilindros</a> y <a href=\"{s}mangueras/\">mangueras</a> y revisamos el nivel y el estado del líquido.",
                     "<strong>Prueba del pedal:</strong> comprobamos que el pedal esté firme y que el carro frene parejo, sin irse hacia un lado."]),
             ("h2", "Revisión de frenos cerca de ti, sin cita"),
             ("p", "No necesitas reservar: llega a la Carrera 50 # 39-87, en La Candelaria, de lunes a viernes de 8:00 a. m. a 4:30 p. m. o los sábados de 8:00 a. m. a 1:00 p. m. Tenemos sala de espera mientras revisamos tu carro. Si quieres, escríbenos antes por WhatsApp con la marca, el modelo y el año."),
             ("h2", "¿Cada cuánto revisar los frenos?"),
             ("p", "Como referencia, en cada mantenimiento del carro o cada 10.000 km, y siempre que notes una de las señales de arriba. Si manejas mucho en las lomas de Medellín, en tráfico pesado o tienes un <a href=\"{s}blindados/\">carro blindado</a>, conviene revisarlos con más frecuencia. Lee también <a href=\"{s}guias/senales-de-frenos-desgastados/\">7 señales de que tus frenos necesitan revisión</a>."),
             ("tip", "Si después de la revisión tu carro necesita cambio de pastillas o discos, en la mayoría de los casos queda listo el mismo día. Mira la <a href=\"{s}reparacion-de-frenos/\">reparación y cambio de frenos</a>."),
         ],
         faq=[("¿La revisión de frenos tiene costo?", "No. En Frenoteca la revisión de frenos es sin costo, cambies o no alguna pieza."),
              ("¿Necesito cita para la revisión de frenos?", "No. Te atendemos en orden de llegada, de lunes a viernes de 8:00 a. m. a 4:30 p. m. y los sábados de 8:00 a. m. a 1:00 p. m."),
              ("¿Qué revisan en los frenos?", "Pastillas, discos, campanas y zapatas, cilindros, mangueras, líquido de frenos y el funcionamiento del pedal y del freno de mano."),
              ("¿Dónde hay un taller de revisión de frenos cerca de mí en Medellín?", "Frenoteca está en la Carrera 50 # 39-87, La Candelaria, Medellín, de fácil acceso desde cualquier barrio de la ciudad.")]),
    dict(slug="reparacion-de-frenos", nombre="Reparación de frenos", msg="una reparación de frenos", code="REP", img="reparacion-de-frenos", icon="wrench",
         title="Reparación y Cambio de Frenos en Medellín | Frenoteca",
         h1="Reparación y cambio de frenos", mismo_dia=True,
         alt="Reparación de frenos en Medellín: camioneta en revisión en el taller Frenoteca",
         desc="Reparación, arreglo y cambio de frenos en Medellín: pastillas, discos, campanas, cilindros y mangueras. Listo el día, sin cita y con revisión sin costo.",
         intro="Reparación, arreglo y cambio de frenos para todo tipo de carro, con repuestos de marcas premium. En la mayoría de casos queda listo el mismo día y sin cita.",
         parrafo="<strong>Reparación de frenos en Medellín</strong>: primero hacemos la <a href=\"{s}revision-de-frenos/\">revisión de frenos sin costo</a> y luego reparamos solo lo que hace falta. Tenemos el repuesto y el taller en un solo lugar, con la maquinaria para rectificar discos y campanas, y más de 40 años como especialistas en frenos.",
         senales_t="Señales de que tus frenos necesitan reparación",
         senales=["Ruido metálico o chillido al frenar", "El carro tarda más en detenerse", "Vibración al frenar", "Pedal blando o que se va al fondo", "Manchas de líquido cerca de las ruedas"],
         pasos_t="Así es la reparación de frenos",
         pasos=[("search", "Revisión sin costo", "Encontramos la causa del problema."),
                ("chat", "Cotización clara", "Te explicamos qué hay que reparar y con qué repuesto."),
                ("wrench", "Reparamos", "Cambio o rectificado por especialistas en frenos."),
                ("shield", "Prueba y entrega", "Probamos el frenado y te entregamos el carro.")],
         resenas=[("Juan Felipe Laverde Botero", "Expertos en frenos de toda clase de vehículos, con gran disponibilidad de repuestos y la maquinaria necesaria para rectificado de discos y campanas. Atención oportuna y rápida."),
                  ("Andres Orozco", "Excelente servicio y asesoría. Muy rápidos en los trabajos que realizan."),
                  ("Carlos Santiago Villa Duque", "El mejor lugar para cambiar frenos de todo Medellín.")],
         texto=[
             ("h2", "Qué reparamos en el sistema de frenos"),
             ("ul", ["<a href=\"{s}pastillas/\">Cambio de pastillas de freno</a>, la reparación más común.",
                     "<a href=\"{s}discos/\">Discos de freno</a>: rectificado cuando el disco tiene espesor suficiente o cambio cuando no.",
                     "<a href=\"{s}campanas-y-zapatas/\">Campanas y zapatas</a> del freno trasero y ajuste del freno de mano.",
                     "<a href=\"{s}cilindros/\">Cilindro maestro (bomba de frenos) y cilindros de rueda</a>.",
                     "<a href=\"{s}mangueras/\">Mangueras de freno</a> resecas o con fuga.",
                     "<a href=\"{s}blindados/\">Frenos para carros blindados</a> y <a href=\"{s}marcas/\">frenos Brembo y premium</a>."]),
             ("h2", "Arreglo de frenos el mismo día"),
             ("p", "En la mayoría de carros, el cambio de pastillas o de discos queda listo el mismo día. Trabajos más grandes, como un cilindro maestro o repuestos que hay que pedir, pueden tomar más tiempo: te lo decimos desde la cotización para que sepas cuándo recoges tu carro."),
             ("h2", "Repuestos originales y homologados"),
             ("p", "Trabajamos con Brembo, Bosch, ATE, Incolbestos, Fremax e Icer, en referencias originales (las mismas con las que salió tu carro de fábrica) y homologadas (que cumplen las especificaciones del fabricante). Te asesoramos según tu carro y tu forma de manejar."),
             ("tip", "¿No sabes qué tiene tu carro? Empieza por la revisión: es sin costo y te decimos exactamente qué necesita."),
         ],
         faq=[("¿Cuánto se demora la reparación de frenos?", "En la mayoría de carros el cambio de pastillas o discos queda listo el mismo día. Si hay que pedir un repuesto, te avisamos el tiempo desde la cotización."),
              ("¿Rectifican discos y campanas?", "Sí. Si el disco o la campana tiene espesor suficiente, se puede rectificar; si no, recomendamos cambiarlo por seguridad."),
              ("¿Necesito cita para arreglar los frenos?", "No. Te atendemos en orden de llegada y la revisión es sin costo."),
              ("¿Qué marcas de repuestos usan?", "Brembo, Bosch, ATE, Incolbestos, Fremax, Icer y repuestos originales, según tu carro.")]),
    dict(slug="pastillas", nombre="Pastillas de freno", msg="pastillas de freno", code="PAS", img="pastillas", icon="pad",
         title="Pastillas de Freno Medellín: Cambio el Mismo Día | Frenoteca",
         h1="Cambio de pastillas de freno", mismo_dia=True,
         alt="Cambio de pastillas de freno en Medellín",
         desc="Pastillas de freno en Medellín: cerámicas, semimetálicas y orgánicas de Brembo, Bosch y ATE, instaladas el mismo día y sin cita. Revisión sin costo.",
         intro="Cambiamos tus pastillas de freno el mismo día y sin cita. Instalación por especialistas con Brembo, Bosch, ATE e Incolbestos. Revisión de frenos sin costo.",
         parrafo="<strong>Cambio de pastillas de freno en Medellín</strong>: revisamos el desgaste, te confirmamos la referencia exacta para tu carro y hacemos la instalación de las pastillas en nuestro taller de la Carrera 50 # 39-87. Al terminar probamos el frenado contigo, para que salgas seguro.",
         pasos_t="Así es el cambio de pastillas",
         pasos=[("search", "Revisamos tus frenos", "Medimos el desgaste de pastillas y discos, sin costo."),
                ("chat", "Te cotizamos según tu carro", "Referencia exacta para tu marca, modelo y año."),
                ("wrench", "Instalamos las pastillas", "Instalación de pastillas de freno por especialistas."),
                ("shield", "Probamos y te entregamos", "Probamos el frenado y te entregamos el carro.")],
         resenas=[("Santiago Mesa", "El servicio es excelente, te atienden rápidamente y realizan el mantenimiento rápido."),
                  ("Felipe Mejía Uribe", "Muy buen servicio, el joven Alejandro me atendió con mucha disposición y los frenos quedaron excelentes."),
                  ("Carlos Santiago Villa Duque", "El mejor lugar para cambiar frenos de todo Medellín.")],
         senales_t="¿Cuándo revisarlas?",
         senales=["Chillido o ruido metálico al frenar", "Mayor distancia para detener el vehículo", "Testigo de frenos encendido en el tablero"],
         # Texto propio de la categoría (mismos bloques que las guías): la página que responde a «pastillas de freno»
         texto=[
             ("h2", "Cambio de pastillas de freno para tu carro"),
             ("p", "Las pastillas de freno son la pieza que más trabaja en el sistema de frenos: cada vez que pisas el pedal, se aprietan contra el disco para detener el carro. Por eso también son la que más rápido se desgasta. En Frenoteca hacemos el cambio y la instalación de pastillas de freno con el repuesto y el taller en un solo lugar, con marcas como Brembo, Bosch, Incolbestos y ATE, en referencias originales y homologadas."),
             ("h2", "Tipos de pastillas de freno"),
             ("ul", ["<strong>Cerámicas:</strong> frenan suave, hacen poco ruido y sueltan poco polvo en los rines. Suelen durar más y son comunes en carros de uso diario.",
                     "<strong>Semimetálicas:</strong> llevan fibras metálicas que soportan mejor el calor. Son buena opción para camionetas, carros pesados y manejo exigente, aunque pueden ser más ruidosas y gastar un poco más el disco.",
                     "<strong>Orgánicas:</strong> hechas de fibras y resinas, son silenciosas y suaves con el disco, pero se desgastan más rápido y aguantan menos el calor."]),
             ("tabla", [["Tipo", "Ruido y polvo", "Calor y peso", "Duración", "Ideal para"],
                        ["Cerámica", "Poco", "Bien", "Alta", "Uso diario en ciudad"],
                        ["Semimetálica", "Más ruido", "Muy bien", "Media", "Camionetas, carga y lomas"],
                        ["Orgánica", "Poco", "Menos", "Baja", "Manejo suave"]]),
             ("h2", "¿Cómo elegir las pastillas correctas?"),
             ("p", "La pastilla correcta depende de tu carro y de cómo lo usas. Esto es lo que revisamos contigo:"),
             ("ul", ["La referencia exacta para la marca, el modelo y el año de tu vehículo.",
                     "Cómo y por dónde manejas: ciudad, carretera o las lomas de Medellín.",
                     "El peso: camionetas, carros con carga o <a href=\"{s}blindados/\">carros blindados</a>.",
                     "Si prefieres el repuesto original o uno homologado de <a href=\"{s}marcas/\">marcas premium</a>."]),
             ("h2", "Señales de desgaste"),
             ("p", "El chillido al frenar suele ser el primer aviso de que la pastilla se está acabando. Si el ruido ya es metálico, es probable que esté rayando el disco y que también toque cambiarlo. Otras señales son la vibración en el pedal, que el carro se vaya hacia un lado o que necesite más distancia para detenerse."),
             ("h2", "¿Cada cuánto se cambian las pastillas de freno?"),
             ("p", "No hay un kilometraje fijo: como referencia general, muchas duran entre 30.000 y 50.000 km, y en Medellín las lomas y el tráfico de pare y arranque las gastan antes. Lo seguro es revisarlas en cada mantenimiento."),
             ("p", "¿Cuántos kilómetros duran? Lee nuestra guía <a href=\"{s}guias/cada-cuanto-cambiar-pastillas-de-freno/\">¿Cada cuánto se cambian las pastillas de freno?</a>"),
             ("tip", "La <a href=\"{s}revision-de-frenos/\">revisión de frenos es sin costo</a>: revisamos el desgaste de tus pastillas y te decimos si ya toca cambiarlas."),
         ],
         faq=[("¿Cuánto se demora el cambio de pastillas?", "En la mayoría de carros el cambio de pastillas queda listo el mismo día. No necesitas cita: te atendemos en orden de llegada."),
              ("¿Cada cuánto se cambian las pastillas?", "Como referencia general, muchas duran entre 30.000 y 50.000 km, pero depende del carro, del tipo de pastilla y de cómo y por dónde manejas. En nuestro taller revisamos su desgaste sin costo y te indicamos el momento adecuado para el cambio."),
              ("¿Qué pastillas son mejores: cerámicas, semimetálicas u orgánicas?", "Depende del uso. Las cerámicas son silenciosas y duraderas para el día a día; las semimetálicas aguantan mejor el calor y el peso; las orgánicas son suaves, pero se gastan más rápido. Te asesoramos según tu carro y tu forma de manejar."),
              ("¿Qué marcas de pastillas de freno manejan?", "Brembo, Bosch, Incolbestos, ATE e importadas, en referencias originales y homologadas para todo tipo de vehículo."),
              ("¿Venden las pastillas o también las instalan?", "Las dos cosas. Tenemos el repuesto y el taller que lo instala en un solo lugar, en la Carrera 50 # 39-87, Medellín."),
              ("¿Necesito cita para el cambio de pastillas?", "No. Atendemos en orden de llegada. Si quieres confirmar la referencia para tu carro antes de venir, escríbenos por WhatsApp con marca, modelo y año.")]),
    dict(slug="discos", nombre="Discos de freno", msg="discos de freno", code="DIS", actualizado="2026-11-24", img="discos", icon="disc",
         title="Discos de Freno en Medellín: Revisión y Cambio",
         desc="Discos de freno en Medellín: medimos el espesor sin costo, rectificamos si el disco da y lo cambiamos si no. Brembo, Fremax y originales. Sin cita.",
         parrafo="<strong>Discos de freno en Medellín</strong>: medimos el espesor y el estado de tus discos y solo recomendamos cambiarlos cuando hace falta. Trabajamos discos nacionales, importados y de equipo original, con marcas como Brembo y Fremax. Lee también <a href=\"{s}guias/cuando-cambiar-discos-de-freno/\">¿rectificar o cambiar los discos?</a>",
         intro="Discos de freno nacionales, importados y de equipo original para todo tipo de vehículo, fabricados bajo altos estándares de calidad.",
         senales_t="¿Cuándo revisarlos?",
         senales=["Vibración en el timón o en el pedal al frenar", "Rayas o surcos visibles en el disco", "El vehículo se desvía al frenar"],
         # Texto propio de la categoría: responde a «discos de freno» y «rectificar discos»
         texto=[
             ("h2", "Cambio de discos de freno en Medellín"),
             ("p", "Los discos son las piezas redondas contra las que aprietan las pastillas para detener el carro. Duran más que las pastillas, pero también se desgastan. Antes de cambiar nada medimos su espesor y revisamos su estado, y te decimos si todavía sirven, si se pueden rectificar o si toca cambiarlos."),
             ("h2", "¿Rectificar o cambiar los discos?"),
             ("p", "Rectificar es pulir la superficie del disco para dejarla pareja. Solo es posible si al disco le queda grosor suficiente: cada disco tiene un espesor mínimo marcado por el fabricante."),
             ("tabla", [["Qué encontramos", "Qué hacemos"],
                        ["Superficie dispareja y espesor suficiente", "Se puede rectificar"],
                        ["Espesor por debajo del mínimo del fabricante", "Se cambia"],
                        ["Rayas o surcos profundos", "Se cambia"],
                        ["Disco deformado que hace vibrar el pedal o el timón", "Se cambia"],
                        ["Grietas o manchas azuladas por recalentamiento", "Se cambia"]]),
             ("h2", "Señales de que los discos necesitan revisión"),
             ("ul", ["Vibración en el timón o en el pedal al frenar.",
                     "Rayas o surcos que se ven o se sienten en el disco.",
                     "El carro se va hacia un lado al frenar.",
                     "Ruido metálico: la pastilla puede haber llegado al metal y estar rayando el disco."]),
             ("h2", "¿Los discos se cambian con las pastillas?"),
             ("p", "No siempre. Si los discos tienen buen espesor y la superficie está pareja, basta con las <a href=\"{s}pastillas/\">pastillas</a>. Lo que sí va parejo es el eje: los discos se cambian de a dos, los de adelante o los de atrás, para que el carro frene igual de ambos lados."),
             ("h2", "Discos nacionales, importados y de equipo original"),
             ("p", "Trabajamos discos nacionales, importados y de equipo original, con marcas como Brembo y Fremax, y tenemos el repuesto y el taller en un solo lugar. También para <a href=\"{s}blindados/\">carros blindados</a>, donde el peso exige más a los discos. Conoce las <a href=\"{s}marcas/\">marcas que manejamos</a>."),
             ("tip", "La <a href=\"{s}revision-de-frenos/\">revisión de frenos es sin costo</a> y sin cita: medimos tus discos y te decimos qué necesitan. Más detalle en la guía <a href=\"{s}guias/cuando-cambiar-discos-de-freno/\">¿rectificar o cambiar los discos de freno?</a>"),
         ],
         faq=[("¿Siempre se cambian junto con las pastillas?", "No necesariamente. Evaluamos el espesor y el estado del disco y recomendamos el cambio solo cuando es necesario."),
              ("¿Los discos se cambian por pares?", "Sí, por eje: los dos de adelante o los dos de atrás, para que el frenado sea parejo."),
              ("¿Rectifican discos de freno?", "Sí. Si el disco tiene espesor suficiente, se puede rectificar; si no, recomendamos cambiarlo por seguridad."),
              ("¿Cuánto se demora el cambio de discos?", "En la mayoría de carros el cambio de discos queda listo el mismo día. Si hay que pedir un repuesto, te avisamos el tiempo desde la cotización.")]),
    dict(slug="campanas-y-zapatas", nombre="Campanas y zapatas", msg="campanas o zapatas de freno", code="CAM", img="campanas-y-zapatas", icon="drum",
         title="Campanas y zapatas de freno en Medellín",
         intro="Campanas y zapatas originales para vehículos livianos y pesados, fabricadas bajo altos estándares de calidad.",
         parrafo="<strong>Campanas y zapatas de freno en Medellín</strong>: muchos carros frenan con discos adelante y campanas atrás. Revisamos el desgaste de las zapatas, el estado de la campana y el freno de mano, y te confirmamos la referencia para tu vehículo.",
         senales_t="¿Cuándo revisarlas?",
         senales=["El freno de mano no sostiene el vehículo", "Ruido de roce en las ruedas traseras", "El pedal baja más de lo habitual"],
         faq=[("¿Mi carro usa campanas o discos atrás?", "Muchos vehículos usan discos adelante y campanas atrás. Cuéntanos marca, modelo y año, y te confirmamos la referencia.")]),
    dict(slug="cilindros", nombre="Cilindros de freno", msg="un cilindro de freno", code="CIL", img="cilindros", icon="cylinder",
         title="Cilindros de freno en Medellín | Bomba y rueda",
         intro="Cilindro maestro (bomba de frenos) y cilindros de rueda en referencias originales y homologadas de marcas reconocidas.",
         parrafo="<strong>Cilindros de freno en Medellín</strong>: si el pedal se va al fondo o ves líquido cerca de las ruedas, revisamos el cilindro maestro y los cilindros de rueda y te decimos qué hay que reemplazar antes de que el frenado falle.",
         senales_t="¿Cuándo revisarlos?",
         senales=["El pedal se va hasta el fondo", "Manchas de líquido cerca de las ruedas", "Disminuye el nivel del líquido de frenos"],
         faq=[("¿Se puede reparar un cilindro de rueda?", "Por seguridad recomendamos su reemplazo. Contamos con referencias originales y homologadas para cada vehículo.")]),
    dict(slug="mangueras", nombre="Mangueras de freno", msg="mangueras de freno", code="MAN", img="mangueras", icon="hose",
         title="Mangueras de freno en Medellín",
         intro="Contamos con mangueras de alta calidad para todos los vehículos. Estas piezas de seguridad del sistema de frenos cumplen un papel fundamental dentro de su funcionamiento.",
         parrafo="<strong>Mangueras de freno en Medellín</strong>: una manguera reseca o con fuga deja el pedal blando. Revisamos todo el circuito hidráulico y cambiamos las mangueras por referencias de alta calidad para tu carro.",
         senales_t="¿Cuándo revisarlas?",
         senales=["Manguera reseca o agrietada", "Humedad o fuga de líquido de frenos", "Pedal de freno blando"],
         faq=[]),
]
EXTRAS = [
    dict(slug="blindados", nombre="Frenos para carros blindados", msg="frenos para un carro blindado", code="BLI", img="blindados", icon="shield",
         title="Frenos para carros blindados en Medellín",
         intro="Repuestos de freno para carros blindados en marcas de alto desempeño, con la asesoría de especialistas en sistemas de frenos.",
         parrafo="<strong>Frenos para carros blindados en Medellín</strong>: el peso del blindaje exige más a pastillas, discos y líquido. Elegimos referencias de alto desempeño pensadas para el peso real de tu vehículo y te recomendamos cada cuánto revisarlas. Más detalles en nuestra <a href=\"{s}guias/frenos-para-carros-blindados/\">guía de frenos para blindados</a>.",
         senales_t="¿Por qué revisarlos con más frecuencia?",
         senales=["El peso adicional exige más del sistema de frenos", "Pastillas y discos se desgastan más rápido", "Una revisión a tiempo mantiene un frenado seguro"],
         faq=[]),
    dict(slug="marcas", nombre="Frenos premium", msg="frenos premium (Brembo, Bosch, ATE u otra marca)", code="MAR", img="marcas", icon="award",
         title="Frenos Brembo en Medellín | Instalación Premium · Frenoteca",
         h1="Frenos Brembo y premium", mismo_dia=True,
         alt="Disco de freno Brembo en el taller Frenoteca, Medellín",
         foto="galeria/taller-05",
         desc="Instalación de frenos Brembo, Bosch y ATE en Medellín, el mismo día y sin cita. Especialistas en frenos de alto desempeño con más de 40 años.",
         intro="Instalamos frenos Brembo, Bosch y ATE en Medellín, el mismo día y sin cita. Especialistas en frenos de alto desempeño.",
         parrafo="<strong>Instalación de frenos Brembo en Medellín</strong>: no solo vendemos la pieza, la instalamos. Elegimos la referencia Brembo, Bosch o ATE correcta para tu carro, hacemos la instalación de los frenos premium en nuestro taller y probamos el frenado antes de entregártelo.",
         carros_t="Frenos para tu carro",
         carros=["Toyota", "Mazda", "BMW", "Mercedes-Benz", "Audi", "Volkswagen", "Ford", "Jeep", "Tesla"],
         resenas=[("Luis Eduardo Alvarez Vera", "Me atrevería a decir que es el mejor lugar para hacer revisión y mantenimiento a cualquier tipo de auto en frenos. Buena atención, repuestos originales y precios justos."),
                  ("Simón Díez", "Excelente atención y servicio, muy buena calidad de insumos.")],
         marcas=True, senales_t="Te asesoramos para elegir",
         senales=["Original: la misma referencia con la que salió tu carro de fábrica", "Homologado: cumple las especificaciones del fabricante con la misma seguridad"],
         faq=[("¿Instalan frenos Brembo en Medellín?", "Sí. Hacemos la instalación de frenos Brembo, Bosch y ATE en nuestro taller de la Carrera 50 # 39-87. En la mayoría de carros queda listo el mismo día y no necesitas cita."),
              ("¿Qué son los frenos premium?", "Son pastillas, discos y demás piezas de marcas de alto desempeño como Brembo, Bosch o ATE: mejor frenado, menos ruido y mayor duración. En Frenoteca te asesoramos según tu carro y tu forma de manejar."),
              ("¿Dónde compro frenos premium en Medellín?", "En Frenoteca, Carrera 50 # 39-87, Medellín. Tenemos el repuesto y el taller que lo instala en un solo lugar.")]),
]
TODOS = SERVICIOS + EXTRAS
MARCAS = ["Brembo", "Bosch", "Incolbestos", "ATE", "Fremax", "Icer", "Repuestos originales Toyota", "Importadas"]

# ---------------------------------------------------------------- Iconos (SVG en línea)
ICONOS = {
    "wa": '<path class="icon-fill" d="M12 2a10 10 0 0 0-8.66 15l-1.3 4.76 4.87-1.28A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.18-1.14l-.3-.18-2.9.76.78-2.83-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.14c-.25-.12-1.46-.72-1.69-.8-.23-.08-.39-.12-.55.12-.17.25-.64.8-.78.97-.14.16-.29.18-.54.06a6.7 6.7 0 0 1-3.34-2.92c-.25-.43.25-.4.72-1.34.08-.16.04-.3-.02-.43-.06-.12-.55-1.33-.76-1.82-.2-.48-.4-.41-.55-.42h-.47a.9.9 0 0 0-.65.3 2.74 2.74 0 0 0-.86 2.04 4.76 4.76 0 0 0 1 2.53 10.9 10.9 0 0 0 4.18 3.7c1.55.67 2.16.73 2.94.61.47-.07 1.46-.6 1.66-1.18.21-.58.21-1.07.15-1.18-.06-.1-.22-.16-.47-.28Z"/>',
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.8 19.8 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.12 4.18 2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92Z"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    "clock": '<circle cx="12" cy="12" r="9.5"/><path d="M12 7v5l3 2"/>',
    "star": '<path class="icon-fill" d="m12 2.5 2.94 5.96 6.56.95-4.75 4.63 1.12 6.54L12 17.5l-5.87 3.08 1.12-6.54L2.5 9.41l6.56-.95L12 2.5Z"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "alert": '<circle cx="12" cy="12" r="9.5"/><path d="M12 7.5v5.5M12 16.5h.01"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "arrow-l": '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    "chev": '<path d="m6 9 6 6 6-6"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "close": '<path d="M18 6 6 18M6 6l12 12"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "disc": '<circle cx="12" cy="12" r="9.5"/><circle cx="12" cy="12" r="3"/><circle cx="12" cy="6.5" r=".6"/><circle cx="17.5" cy="12" r=".6"/><circle cx="12" cy="17.5" r=".6"/><circle cx="6.5" cy="12" r=".6"/>',
    "pad": '<path d="M3.5 8.5c0-1.7 1.3-3 3-3h11c1.7 0 3 1.3 3 3v2c0 4.4-3.6 8-8 8h-1c-4.4 0-8-3.6-8-8v-2Z"/><path d="M7 10.5h10"/>',
    "drum": '<circle cx="12" cy="12" r="9.5"/><circle cx="12" cy="12" r="6"/><path d="M12 9.5v5M9.5 12h5"/>',
    "cylinder": '<rect x="2.5" y="8" width="14" height="8" rx="2"/><path d="M16.5 10.5h5v3h-5M6.5 8V5.5M11.5 8V5.5"/>',
    "hose": '<path d="M3 5v4M3 7c7 0 5 10 12 10h3M18 15v4M21 15v4"/>',
    "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76Z"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/><path d="m9 12 2 2 4-4"/>',
    "award": '<circle cx="12" cy="8.5" r="6"/><path d="M8.2 13.9 7 22l5-3 5 3-1.2-8.1"/>',
    "gauge": '<path d="M3.3 17a10 10 0 1 1 17.4 0"/><path d="m12 14 4.5-4.5"/>',
    "search": '<circle cx="11" cy="11" r="7.5"/><path d="m21 21-4.35-4.35"/>',
    "chart": '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 6-7"/>',
    "calendar": '<rect x="3" y="4.5" width="18" height="17" rx="2"/><path d="M16 2.5v4M8 2.5v4M3 10h18"/>',
    "msg": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2Z"/>',
    "mobile": '<rect x="5.5" y="2" width="13" height="20" rx="2.5"/><path d="M11 18.5h2"/>',
    "layers": '<path d="m12 2 10 5-10 5L2 7l10-5Z"/><path d="m2 17 10 5 10-5M2 12l10 5 10-5"/>',
    "text": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><path d="M14 2v6h6M16 13H8M16 17H8"/>',
    "redirect": '<path d="m17 1 4 4-4 4"/><path d="M3 11V9a4 4 0 0 1 4-4h14M7 23l-4-4 4-4"/><path d="M21 13v2a4 4 0 0 1-4 4H3"/>',
    "image": '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="m21 15-5-5L5 21"/>',
    "car": '<path d="M3 17v-4.5L5.2 7h13.6l2.2 5.5V17"/><path d="M3 12.5h18M2 17h20"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
    "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
    "bolt": '<path d="M13 2 3 14h9l-1 8 10-12h-9l1-8Z"/>',
    "tag": '<path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8Z"/><circle cx="7" cy="7" r="1.5"/>',
    "nav": '<path d="m3 11 19-9-9 19-2-8-8-2Z"/>',
    "drop": '<path d="M12 2.5s6.5 7.2 6.5 11.7a6.5 6.5 0 0 1-13 0C5.5 9.7 12 2.5 12 2.5Z"/><path d="M9 14.5a3 3 0 0 0 3 3"/>',
    "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2Z"/><path d="M8 9h8M8 13h5"/>',
    "mail": '<rect x="2.5" y="4.5" width="19" height="15" rx="2"/><path d="m3 6 9 7 9-7"/>',
}


def ic(nombre, clase="icon"):
    if nombre == "wa":
        clase += " icon-wa"  # el logo de WhatsApp va en su verde original (ver brand.css)
    return f'<svg class="{clase}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONOS[nombre]}</svg>'


# ---------------------------------------------------------------- Plantilla base
def documento(*, title, desc, css, body, a, og, ruta="", body_class="", extra_head=""):
    """a = prefijo relativo hasta /assets (p. ej. '../')."""
    return f"""<!doctype html>
<html lang="es-CO" class="no-js">
<head>
<meta charset="utf-8">
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','{GTM}');</script>
<!-- End Google Tag Manager -->
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{"index, follow" if INDEXAR else "noindex, nofollow"}">
<link rel="canonical" href="{BASE}{ruta}">
<meta name="geo.region" content="CO-ANT">
<meta name="geo.placename" content="Medellín">
<meta name="theme-color" content="#c52b2d">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASE}{ruta}">
<meta property="og:site_name" content="Frenoteca">
<meta property="og:locale" content="es_CO">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{ASSETS or BASE + "assets/"}img/{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{a}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{a}assets/img/favicon-32.png" sizes="32x32">
<link rel="icon" href="{a}assets/img/favicon-192.png" sizes="192x192">
<link rel="apple-touch-icon" href="{a}assets/img/apple-touch-icon.png">
<link rel="preload" href="{a}assets/fonts/nunito-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{a}assets/fonts/nunito-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a}assets/css/brand.css?v={V}">
<link rel="stylesheet" href="{a}assets/css/{css}?v={V}">
<script>document.documentElement.classList.replace('no-js','js')</script>
{extra_head}</head>
<body class="{body_class}">
<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
{body}
<script src="{a}assets/js/app.js?v={V}" defer></script>
</body>
</html>
"""


def logo(a, alt="Frenoteca", clase="logo"):
    # Logo nuevo de Frenoteca, vectorial, convertido del archivo original LOGO FRENOTECA.ai (ver README).
    return f'<img class="{clase}" src="{a}assets/img/logo-frenoteca.svg?v={V}" width="864" height="155" alt="{alt}">'


# ---------------------------------------------------------------- Sitio: cabecera y pie
# Público mayor: letra grande, frases cortas, trato de «tú» y botones con texto (no solo íconos).
# Todas las llamadas van al teléfono fijo; el celular se usa solo para WhatsApp.
def cabecera(s, a, activo=""):
    cur = ' aria-current="page"'
    items = "".join(
        f'<li><a href="{s}{x["slug"]}/"{cur if x["slug"] == activo else ""}>{ic(x["icon"])}<span>{x["nombre"]}</span></a></li>'
        for x in TODOS)
    return f"""<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="site-header on-red" id="top">
  <div class="wrap header-in">
    <a class="brand" href="{s}" aria-label="Frenoteca, ir al inicio">{logo(a, "Frenoteca")}</a>
    <nav class="nav" id="menu" aria-label="Principal">
      <ul class="nav-list">
        <li class="has-sub">
          <a class="nav-sub-btn" href="{s}#servicios" aria-haspopup="true">Servicios {ic("chev")}</a>
          <ul class="sub" id="sub-servicios">{items}</ul>
        </li>
        <li><a href="{s}guias/">Guías</a></li>
        <li><a href="{s}#cotizar">Cotizar</a></li>
        <li><a href="{s}#preguntas">Preguntas</a></li>
        <li><a href="{s}#visitenos">Cómo llegar</a></li>
      </ul>
      <div class="nav-cta">
        <a class="btn btn-wa nav-wa" href="{wa()}">{ic("wa")} WhatsApp</a>
      </div>
    </nav>
    <button class="hdr-btn menu-btn" type="button" aria-expanded="false" aria-controls="menu">{ic("menu")}{ic("close")}<span>Menú</span></button>
  </div>
</header>"""


def estado_horario():
    return '<p class="abierto" data-abierto><span class="dot"></span><span data-abierto-txt>Lunes a viernes 8:00 a. m. – 4:30 p. m.</span></p>'


def horario_lista():
    return """<dl class="horario">
  <div><dt>Lunes a viernes</dt><dd>8:00 a. m. – 4:30 p. m.</dd></div>
  <div><dt>Sábado</dt><dd>8:00 a. m. – 1:00 p. m.</dd></div>
  <div><dt>Domingos y festivos</dt><dd>Cerrado</dd></div>
</dl>"""


def cabeza(eyebrow, titulo, id_, lead=""):
    """Encabezado de sección: rótulo, título y una frase de apoyo."""
    l = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<div class="section-head reveal"><p class="eyebrow">{eyebrow}</p><h2 class="title" id="{id_}">{titulo}</h2>{l}</div>'


def visitenos(a, compacto=False):
    mapa = "" if compacto else f"""<div class="map reveal">
      <iframe src="{MAPA_EMBED}" title="Mapa de Frenoteca en Google Maps" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
    </div>"""
    return f"""<section class="section visit" id="visitenos" aria-labelledby="visit-t">
  <div class="wrap visit-grid{" visit-compact" if compacto else ""}">
    <div class="visit-info">
      {cabeza("Ubicación", "Cómo llegar a Frenoteca", "visit-t")}
      {estado_horario()}
      <p class="visit-dir">{ic("pin")}<span>Carrera 50 # 39-87<br>Medellín, Antioquia</span></p>
      {horario_lista()}
      <div class="btn-col">
        <a class="btn btn-rojo btn-lg" href="{MAPS}" target="_blank" rel="noopener">{ic("nav")} Abrir en Google Maps</a>
        <a class="btn btn-borde btn-lg" href="{WAZE}" target="_blank" rel="noopener">{ic("nav")} Abrir en Waze</a>
      </div>
    </div>
    {mapa}
  </div>
</section>"""


def franja_txt(h):
    """Franja de una hora para la agenda: 8 → «8 – 9 a. m.»; 11 → «11 a. m. – 12 m.»."""
    f = lambda x: "12 m." if x == 12 else (f"{x} a. m." if x < 12 else f"{x - 12} p. m.")
    if h == 16:
        return "4 – 4:30 p. m."  # cierre L-V 4:30 p. m.
    a, b = f(h), f(h + 1)
    return f"{a.split(' ')[0]} – {b}" if a[-5:] == b[-5:] and h + 1 != 12 else f"{a} – {b}"


def cotizar(preseleccion=""):
    """Agenda paso a paso → mensaje de WhatsApp. En Frenoteca no se reservan citas (orden de llegada):
    el cliente cuenta qué necesita y cuándo piensa venir, y se le responde por WhatsApp."""
    servicios = [x for x in TODOS if x["slug"] not in ("marcas", "revision-de-frenos")]  # «No estoy seguro» ya pide la revisión
    opciones = "".join(
        f'<label class="opcion"><input type="radio" name="servicio" value="{x["nombre"]}" required{" checked" if x["slug"] == preseleccion else ""}>{ic(x["icon"])}<span>{x["nombre"]}</span></label>'
        for x in servicios) + f'<label class="opcion"><input type="radio" name="servicio" value="Revisión de frenos sin costo" required>{ic("search")}<span>No estoy seguro</span></label>'
    horas = "".join(f'<label class="opcion opcion-hora"><input type="radio" name="hora" value="{franja_txt(h)}" data-h="{h}" required><span>{franja_txt(h)}</span></label>' for h in range(8, 17))
    code = next((x["code"] for x in TODOS if x["slug"] == preseleccion), "INI")
    paso = lambda n, titulo, cuerpo, extra="": f'''<div class="wiz-paso" data-paso="{n}"{extra}>
        <p class="wiz-q">{titulo}</p>
        {cuerpo}
      </div>'''
    return f"""<section class="section cita bg-negro on-dark" id="cotizar" aria-labelledby="cita-t">
  <div class="wrap cita-grid">
    {cabeza("Cotizaciones", "Cotiza y consulta disponibilidad", "cita-t",
            "Responde unas preguntas rápidas y te enviamos todo por WhatsApp. Atendemos en orden de llegada.")}
    <form class="form wiz reveal" data-agenda data-wa="{WA}" data-code="{code}" novalidate>
      <div class="wiz-top">
        <span class="wiz-wa">{ic("wa")}</span>
        <div class="wiz-prog" aria-hidden="true"><span></span></div>
        <span class="wiz-n" aria-live="polite"></span>
      </div>
      {paso(1, '<label for="f-nombre">¡Hola! ¿Cómo te llamas?</label>', '<input id="f-nombre" name="nombre" autocomplete="name" placeholder="Tu nombre" required>')}
      {paso(2, '<label for="f-carro">¿Qué carro tienes?</label>', '<input id="f-carro" name="carro" placeholder="Marca, modelo y año. Ej.: Mazda 3, 2018" required>')}
      {paso(3, "¿Qué necesitas?", f'<div class="opciones" role="radiogroup" aria-label="Servicio">{opciones}</div>', ' data-auto')}
      {paso(4, '<label for="f-fecha">¿Qué día piensas venir?</label>', '<input id="f-fecha" name="fecha" type="date" required><p class="wiz-nota">Lunes a viernes 8:00 a. m. – 4:30 p. m. · Sábados 8:00 a. m. – 1:00 p. m. · Domingos y festivos cerrado</p>')}
      {paso(5, "¿A qué hora más o menos?", f'<div class="opciones opciones-hora" role="radiogroup" aria-label="Hora">{horas}</div>', ' data-auto')}
      {paso(6, '<label for="f-nota">¿Algo más que debamos saber? <span class="opcional">(opcional)</span></label>', '<textarea id="f-nota" name="nota" rows="3" placeholder="Ej.: chilla al frenar"></textarea>')}
      {paso(7, "¡Listo! Revisa tu mensaje", '<div class="wiz-resumen"></div>')}
      <p class="form-error" role="alert" aria-live="polite"></p>
      <div class="wiz-nav">
        <button class="btn btn-borde wiz-atras" type="button">{ic("arrow-l")} Atrás</button>
        <button class="btn btn-negro wiz-sig" type="button">Siguiente {ic("arrow")}</button>
        <button class="btn btn-wa btn-lg wiz-enviar" type="submit">{ic("wa")} Enviar por WhatsApp</button>
      </div>
    </form>
  </div>
</section>"""


def pie(s, a, code="INI", msg=None):
    return f"""<footer class="site-footer on-red">
  <div class="wrap footer-grid">
    <div>
      <a href="{s}" aria-label="Frenoteca, inicio">{logo(a)}</a>
      <p>Especialistas en frenos en Medellín. Más de 40 años en el mercado.</p>
      <p class="footer-links"><a href="{s}revision-de-frenos/">Revisión de frenos sin costo</a> · <a href="{s}reparacion-de-frenos/">Reparación de frenos</a> · <a href="{s}pastillas/">Cambio de pastillas</a></p>
    </div>
    <div class="footer-contact">
      <a href="{TEL_HREF}">{ic("phone")} {TEL}</a>
      <a href="{wa(msg, code)}">{ic("wa")} WhatsApp {CEL}</a>
      <a href="{MAPS}" target="_blank" rel="noopener">{ic("pin")} Carrera 50 # 39-87</a>
    </div>
    <div>{horario_lista()}</div>
  </div>
  <div class="wrap footer-bottom">
    <p>© 2026 Frenoteca S.A.S.</p>
  </div>
</footer>
<nav class="action-bar" aria-label="Contacto rápido">
  <a class="btn btn-wa" href="{wa(msg, code)}">{ic("wa")} WhatsApp</a>
</nav>
<a class="call-float" href="{TEL_HREF}" aria-label="Llamar al {TEL}">{ic("phone")}</a>
<a class="wa-float" href="{wa(msg, code)}" aria-label="Escríbenos por WhatsApp">
  <span class="wa-float-label">¿Te ayudamos? <strong>Escríbenos</strong></span>
  <span class="wa-float-btn">{ic("wa")}</span>
</a>"""


def tile(x, s, a):
    img = (f'<img src="{a}assets/img/servicios/{x["img"]}-mini.webp" srcset="{a}assets/img/servicios/{x["img"]}-mini.webp 640w, {a}assets/img/servicios/{x["img"]}.webp 1200w" sizes="(min-width: 800px) 25vw, 50vw" width="1200" height="675" alt="{x["nombre"]} en Medellín" loading="lazy" decoding="async">'
           if x["img"] else ic(x["icon"], "icon tile-ico"))
    return f"""<a class="tile reveal" href="{s}{x["slug"]}/">
  <span class="tile-img{"" if x["img"] else " tile-img-ico"}">{img}<span class="tile-badge">{ic(x["icon"])}</span></span>
  <span class="tile-name">{x["nombre"]}</span>
  {ic("arrow")}
</a>"""


FAQ = [
    ("¿Hacen cambio y mantenimiento de frenos en Medellín?", "Sí. Hacemos cambio de pastillas, discos, campanas, zapatas, cilindros y mangueras, y mantenimiento completo del sistema de frenos de tu carro, con revisión sin costo."),
    ("¿Cuánto se demora el cambio de frenos?", "En la mayoría de carros queda listo el mismo día. No necesitas cita."),
    ("¿Necesito cita para ser atendido?", "No. Atendemos en orden de llegada dentro de nuestro horario. Si quieres confirmar disponibilidad antes de venir, escríbenos por WhatsApp."),
    ("¿La revisión de frenos tiene costo?", "No. La revisión de frenos es sin costo: revisamos pastillas, discos, campanas, líquido y mangueras y te decimos qué necesita tu carro antes de hacer cualquier cambio."),
    ("¿Cómo saber si mis frenos necesitan revisión?", "Ruidos al frenar, vibración en el pedal o en el timón, un pedal blando o una mayor distancia de frenado son señales para revisar el sistema cuanto antes."),
    ("¿Cómo puedo solicitar una cotización?", "Escríbenos por WhatsApp con la marca, el modelo y el año de tu carro."),
    ("¿Con qué marcas trabajan?", "Brembo, Bosch, Incolbestos, ATE, Fremax, Icer, repuestos originales Toyota y marcas importadas, en referencias originales y homologadas."),
    ("¿Cuál es el horario de atención?", "Lunes a viernes de 8:00 a. m. a 4:30 p. m. y sábados de 8:00 a. m. a 1:00 p. m., en jornada continua. Domingos y festivos cerrado."),
    ("¿Dónde están ubicados?", "En la Carrera 50 # 39-87, Medellín. Tenemos patio para recibir tu carro."),
    ("¿Hay un taller de frenos cerca de mí en Medellín?", "Estamos en la Carrera 50 # 39-87, en Medellín, cerca de ti y de fácil acceso desde cualquier barrio de la ciudad. Ábrenos en Google Maps o Waze y llega directo."),
    ("¿Manejan frenos premium en Medellín?", "Sí. Trabajamos con marcas premium como Brembo, Bosch y ATE, en referencias originales y homologadas, instaladas por especialistas con más de 40 años de experiencia. Escríbenos por WhatsApp y te asesoramos."),
]


def faq_html(items, titulo=None):
    if not items:
        return ""
    qs = "".join(f"""<details class="faq-item"><summary><span>{q}</span>{ic("chev")}</summary><p>{r}</p></details>""" for q, r in items)
    head = cabeza("Preguntas frecuentes", titulo, "preguntas-t") if titulo else ""
    attrs = ' id="preguntas" aria-labelledby="preguntas-t"' if titulo else ' aria-label="Preguntas"'
    return f"""<section class="section section-tight"{attrs}>
  <div class="wrap faq-wrap">{head}<div class="faq reveal">{qs}</div></div>
</section>"""


GALERIA = [
    ("taller-01", "Taller de frenos en Medellín – Frenoteca, vista de la sede"),
    ("taller-03", "Revisión de frenos Medellín: camioneta en el elevador del taller"),
    ("taller-05", "Disco de freno Brembo en exhibición"),
    ("taller-02", "Taller de frenos en Medellín – Frenoteca, entrada principal"),
    ("taller-04", "Vehículo comercial en revisión"),
    ("taller-06", "Automóvil en el patio del taller"),
    ("taller-07", "Camioneta con el capó abierto en revisión"),
    ("taller-08", "Carro clásico en el patio de Frenoteca"),
    ("taller-09", "Barril de Brembo en el patio"),
    ("taller-10", "El taller de noche, con carros listos para entregar"),
]


def ld(data):
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n'


def ld_faq(items):
    return ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in items]}) if items else ""


TEL_LD = "+57 604 448 2194"
DIRECCION_LD = {"@type": "PostalAddress", "streetAddress": "Carrera 50 # 39-87", "addressLocality": "Medellín",
                "addressRegion": "Antioquia", "addressCountry": "CO"}


def negocio_ref():
    """Referencia a #negocio en Service/BlogPosting: con dirección y teléfono, o Google la marca como LocalBusiness incompleto."""
    return {"@id": BASE + "#negocio", "@type": "AutoRepair", "name": "Frenoteca S.A.S.", "address": DIRECCION_LD, "telephone": TEL_LD}


def jsonld():
    data = {
        "@context": "https://schema.org", "@type": ["Organization", "AutoRepair"], "name": "Frenoteca S.A.S.",
        "@id": BASE + "#negocio", "url": BASE, "image": (ASSETS or BASE + "assets/") + "img/og-sitio.jpg", "logo": (ASSETS or BASE + "assets/") + "img/favicon-192.png",
        "description": "Taller y empresa de frenos en Medellín con más de 40 años: pastillas, discos, campanas, zapatas, cilindros y mangueras.",
        "areaServed": [{"@type": "City", "name": "Medellín"}],
        "hasMap": MAPS, "priceRange": "$$",
        "sameAs": [FICHA_GOOGLE],
        "knowsAbout": ["Frenos", "Pastillas de freno", "Discos de freno", "Campanas y zapatas", "Cilindros de freno", "Mangueras de freno", "Frenos para carros blindados"],
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": x["nombre"], "url": BASE + x["slug"] + "/"}} for x in TODOS],
        "telephone": TEL_LD, "email": EMAIL,
        "address": DIRECCION_LD,
        "geo": {"@type": "GeoCoordinates", "latitude": 6.240469, "longitude": -75.571513},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "16:30"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:00", "closes": "13:00"}],
        "brand": [{"@type": "Brand", "name": m} for m in ["Brembo", "Bosch", "Incolbestos", "ATE", "Fremax", "Icer", "Toyota"]],
    }
    return ld(data)


# ---------------------------------------------------------------- Sitio: inicio
def inicio():
    s, a = (BASE, ASSETS[:-7]) if WP else ("./", "")
    # 6 tarjetas (servicios + blindados): filas completas; «Marcas» queda en el menú y en «Por qué Frenoteca»
    tiles = "".join(tile(x, s, a) for x in TODOS)
    galeria = "".join(
        f'<button class="gal-item" type="button" data-full="{a}assets/img/galeria/{f}.webp" aria-label="Ampliar foto: {alt}"><img src="{a}assets/img/galeria/{f}-mini.webp" alt="{alt}" loading="lazy" decoding="async"></button>'
        for f, alt in GALERIA)
    estrellas = ic("star") * 5
    body = f"""{cabecera(s, a)}
<main id="contenido">
  <section class="hero on-dark">
    <picture class="hero-bg">
      <source media="(min-width: 800px)" srcset="{a}assets/img/hero.webp" width="1024" height="576">
      <img src="{a}assets/img/hero-movil.webp" width="768" height="1024" alt="Taller de frenos Frenoteca en Medellín con carros listos para entregar" fetchpriority="high">
    </picture>
    <div class="wrap hero-in">
      <h1 class="hero-t"><span class="eyebrow hero-eyebrow">{ic("pin")} Taller de frenos en Medellín</span>Tu seguridad, en las mejores manos</h1>
      <p class="lead">Revisión, reparación y cambio de frenos en Medellín. Más de 40 años cuidando tu carro, sin cita y listo el mismo día.</p>
      <div class="btn-col hero-btns">
        <a class="btn btn-wa btn-xl" href="{wa()}">{ic("wa")} Escríbenos por WhatsApp</a>
      </div>
      <div class="hero-meta">
        <a class="hero-badge" href="{s}revision-de-frenos/">{ic("check")} Revisión de frenos sin costo</a>
        <a class="hero-rating" href="{RESENAS}" target="_blank" rel="noopener"><span class="stars">{estrellas}</span><span><strong>4,6</strong> · 360 opiniones en Google</span></a>
      </div>
    </div>
  </section>

  <section class="stats" aria-label="Frenoteca en cifras">
    <ul class="wrap stats-in">
      <li class="reveal">{ic("award")}<strong>+40</strong><span>años en el mercado</span></li>
      <li class="reveal">{ic("star")}<strong>4,6</strong><span>360 opiniones en Google</span></li>
      <li class="reveal">{ic("tag")}<strong>+7</strong><span>marcas de alto desempeño</span></li>
      <li class="reveal">{ic("wrench")}<strong>1</strong><span>lugar: repuesto y taller</span></li>
    </ul>
  </section>

  <section class="section" id="servicios" aria-labelledby="serv-t">
    <div class="wrap">
      {cabeza("Frenos en Medellín", "Frenos para carros: reparación y cambio", "serv-t", "Pastillas, discos, campanas, cilindros y mangueras: todos los frenos para tu carro en Medellín.")}
      <div class="tiles">{tiles}</div>
    </div>
  </section>

  <section class="section section-tight bg-gris" aria-labelledby="why-t">
    <div class="wrap">
      {cabeza("Por qué elegirnos", "¿Por qué Frenoteca?", "why-t")}
      <ul class="why reveal">
        <li>{ic("award")}<span><strong>Más de 40 años en el mercado</strong> Especialistas en sistemas de frenos</span></li>
        <li>{ic("tag")}<span><strong>Marcas de alto desempeño</strong> <a href="{s}marcas/">Brembo, Bosch, ATE, Fremax y más</a></span></li>
        <li>{ic("wrench")}<span><strong>Todo en un solo lugar</strong> El repuesto y el taller que lo instala</span></li>
      </ul>
    </div>
  </section>

  <section class="section pasos-sec" aria-labelledby="pasos-t">
    <div class="wrap">
      {cabeza("Así de fácil", "Frenos listos en 3 pasos", "pasos-t")}
      <ol class="pasos">
        <li class="reveal"><span class="paso-ico">{ic("chat")}</span><strong>Escríbenos</strong><span>Cuéntanos qué le pasa a tu carro por WhatsApp.</span></li>
        <li class="reveal"><span class="paso-ico">{ic("car")}</span><strong>Trae tu carro</strong><span>Sin cita y con revisión de frenos sin costo.</span></li>
        <li class="reveal"><span class="paso-ico">{ic("shield")}</span><strong>Frena seguro</strong><span>Repuesto de calidad, instalado por especialistas.</span></li>
      </ol>
    </div>
  </section>

  {cotizar()}

  <section class="section section-tight bg-gris seo-local" aria-labelledby="local-t">
    <div class="wrap seo-local-in reveal">
      <div>
        <p class="eyebrow">Taller de frenos en Medellín</p>
        <h2 class="title" id="local-t">Frenos en Medellín, cerca de ti</h2>
        <p>Frenoteca es una empresa de <strong>frenos en Medellín</strong> con más de 40 años. Repuesto y taller en un solo lugar, con <a href="{s}revision-de-frenos/"><strong>revisión de frenos sin costo</strong></a> y <a href="{s}reparacion-de-frenos/">reparación y cambio de frenos</a>: <a href="{s}pastillas/">pastillas de freno</a>, <a href="{s}discos/">frenos y discos</a>, <a href="{s}campanas-y-zapatas/">campanas y zapatas</a>, <a href="{s}cilindros/">cilindros de freno</a>, <a href="{s}mangueras/">mangueras de freno</a> y <a href="{s}blindados/">frenos para carros blindados</a>, con <a href="{s}marcas/">marcas</a> como Brembo, Bosch, ATE e Incolbestos.</p>
        <p>Trabajamos <strong>frenos para carros</strong> de todas las marcas: particulares, camionetas y <a href="{s}blindados/">blindados</a>. Muchos carros frenan con discos adelante y campanas atrás; otros llevan discos en las cuatro ruedas. Revisamos todo el sistema, de las pastillas al líquido y las mangueras, y te decimos qué necesita antes de cambiar cualquier pieza. ¿No sabes si ya toca? Lee <a href="{s}guias/senales-de-frenos-desgastados/">las 7 señales de que tus frenos necesitan revisión</a>.</p>
        <p>Si buscas <strong>talleres de frenos en Medellín</strong> o <strong>frenos premium en Medellín</strong>, trabajamos con marcas de alto desempeño instaladas por especialistas. Cotiza sin costo por WhatsApp.</p>
      </div>
      <ul class="chips">
        <li>{ic("pin")} Frenos en Medellín</li><li>{ic("wrench")} Taller de frenos</li>
        <li>{ic("disc")} Discos de freno</li><li>{ic("drum")} Campanas y zapatas</li><li>{ic("cylinder")} Cilindros</li>
        <li>{ic("hose")} Mangueras</li><li>{ic("shield")} Carros blindados</li><li>{ic("award")} Frenos premium</li>
        <li>{ic("pad")} Cambio de pastillas</li><li>{ic("check")} Revisión sin costo</li>
      </ul>
    </div>
  </section>

  <section class="section" id="taller" aria-labelledby="taller-t">
    <div class="wrap">
      {cabeza("Nuestra sede", "Nuestro taller", "taller-t", "Carrera 50 # 39-87, con patio para recibir tu carro.")}
      <div class="gallery reveal">{galeria}</div>
      <button class="btn btn-borde btn-lg gal-all" type="button" data-gal-open>{ic("image")} Ver las {len(GALERIA)} fotos</button>
    </div>
    <dialog class="lightbox" aria-label="Fotos del taller">
      <img alt="Foto del taller de frenos Frenoteca en Medellín">
      <button class="lb-btn lb-close" type="button" aria-label="Cerrar">{ic("close")}</button>
      <button class="lb-btn lb-prev" type="button" aria-label="Foto anterior">{ic("arrow-l")}</button>
      <button class="lb-btn lb-next" type="button" aria-label="Foto siguiente">{ic("arrow")}</button>
    </dialog>
  </section>

  <section class="section section-tight reviews bg-rojo on-red" aria-labelledby="rev-t">
    <div class="wrap reviews-in reveal">
      <p class="rev-num" id="rev-t">4,6 <span class="stars">{estrellas}</span></p>
      <p class="rev-txt">360 clientes opinan sobre Frenoteca en Google</p>
      <a class="btn btn-blanco btn-lg" href="{RESENAS}" target="_blank" rel="noopener">Leer opiniones {ic("arrow")}</a>
    </div>
  </section>

  <section class="section" aria-labelledby="guias-t">
    <div class="wrap">
      {cabeza("Guías de frenos", "Aprende a cuidar tus frenos", "guias-t", "Consejos claros de especialistas en frenos en Medellín.")}
      <div class="tiles tiles-3">{"".join(tile(guia_tile(g), s, a) for g in GUIAS[:3])}</div>
      <a class="btn btn-borde btn-lg gal-all" href="{s}guias/">{ic("text")} Ver todas las guías</a>
    </div>
  </section>

  {faq_html(FAQ, "Resolvemos tus dudas")}

  {visitenos(a)}
</main>
{pie(s, a)}"""
    return documento(
        title="Taller de Frenos en Medellín | Revisión Sin Costo · Frenoteca",
        desc="Frenos en Medellín con revisión sin costo y sin cita. Taller de frenos con más de 40 años: reparación y cambio de pastillas y discos, listo el mismo día.",
        css="sitio.css", body=body, a=a, og="og-sitio.jpg", body_class="sitio", extra_head=jsonld() + ld_faq(FAQ))


# ---------------------------------------------------------------- Sitio: páginas de servicio
def franja(x):
    """Franja de confianza bajo el texto principal. «Listo el mismo día» solo donde aplica (no en blindados)."""
    items = [f'{ic("star")} <strong>4,6</strong> · 360 opiniones en Google'] + ([f'{ic("clock")} Listo el mismo día'] if x.get("mismo_dia") else []) + [f'{ic("check")} Sin cita', f'{ic("award")} +40 años']
    return '<ul class="franja-svc">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def pasos_html(x):
    if not x.get("pasos"):
        return ""
    lis = "".join(f'<li class="reveal"><span class="paso-ico">{ic(i)}</span><strong>{t}</strong><span>{d}</span></li>' for i, t, d in x["pasos"])
    return f'''<section class="section pasos-sec" aria-labelledby="pasos-t">
    <div class="wrap">{cabeza("Paso a paso", x["pasos_t"], "pasos-t")}<ol class="pasos pasos-4">{lis}</ol></div>
  </section>'''


def carros_html(x):
    if not x.get("carros"):
        return ""
    chips = "".join(f'<li>{ic("car")} Frenos {c}</li>' for c in x["carros"])
    return f'''<section class="section section-tight bg-gris seo-local" aria-labelledby="carros-t">
    <div class="wrap reveal"><h2 class="title" id="carros-t">{x["carros_t"]}</h2>
    <p>Instalamos frenos Brembo y premium para estas marcas y muchas más:</p><ul class="chips">{chips}</ul></div>
  </section>'''


def resenas_html(x):
    if not x.get("resenas"):
        return ""
    cards = "".join(f'<figure class="resena reveal"><span class="stars" aria-label="5 estrellas">{ic("star") * 5}</span><blockquote>«{t}»</blockquote><figcaption>{n} · Google</figcaption></figure>' for n, t in x["resenas"])
    return f'''<section class="section section-tight" aria-labelledby="resenas-t">
    <div class="wrap">{cabeza("Opiniones reales", "Lo que dicen nuestros clientes", "resenas-t")}<div class="resenas">{cards}</div>
    <a class="btn btn-borde btn-lg gal-all" href="{RESENAS}" target="_blank" rel="noopener">Ver las 360 opiniones en Google {ic("arrow")}</a></div>
  </section>'''


def servicio(x):
    s, a = (BASE, ASSETS[:-7]) if WP else ("../", "../")
    senales = "".join(f"<li>{ic('check' if x.get('marcas') else 'alert')}<span>{i}</span></li>" for i in x["senales"])
    marcas = f'<ul class="brands reveal">{"".join(f"<li>{m}</li>" for m in MARCAS)}</ul>' if x.get("marcas") else ""
    # 6 tarjetas: llenan filas completas (2 columnas en celular, 3 en computador)
    otros = "".join(tile(o, s, a) for o in [t for t in TODOS if t["slug"] != x["slug"]][:6])
    body = f"""{cabecera(s, a, x["slug"])}
<main id="contenido">
  <section class="svc-hero">
    <div class="wrap">
      <a class="back" href="{s}">{ic("arrow-l")} Volver al inicio</a>
      <div class="svc-hero-grid">
        <div>
          <p class="eyebrow">{ic("pin")} Frenoteca · Medellín</p>
          <h1 class="svc-h1">{x.get("h1", x["nombre"])} <span class="svc-h1-city">en Medellín</span></h1>
          <p class="lead">{x["intro"]}</p>
          {franja(x)}
          <div class="btn-col">
            <a class="btn btn-wa btn-xl" href="{wa(x["msg"], x["code"])}">{ic("wa")} Escríbenos por WhatsApp</a>
          </div>
        </div>
        <figure class="svc-hero-img{"" if x["img"] else " svc-hero-ico"}">{f'<img src="{a}assets/img/{x.get("foto", "servicios/" + x["img"])}.webp" width="1200" height="675" alt="{x.get("alt", x["nombre"] + " en Medellín, Frenoteca")}" fetchpriority="high">' if x["img"] else ic(x["icon"])}</figure>
      </div>
    </div>
  </section>
  <section class="section section-tight bg-gris">
    <div class="wrap">
      {marcas}
      <div class="signs reveal">
        <h2 class="signs-t">{x["senales_t"]}</h2>
        <ul class="signs-list">{senales}</ul>
      </div>
    </div>
  </section>
  <section class="section section-tight seo-local" aria-label="{x["nombre"]} en Medellín">
    <div class="wrap reveal"><p>{x["parrafo"].format(s=s)}</p></div>
  </section>
  {pasos_html(x)}
  {carros_html(x)}
  {resenas_html(x)}
  {f'<section class="section section-tight"><div class="wrap guia-wrap"><div class="guia-body reveal">{cuerpo_html(x["texto"], s)}</div></div></section>' if x.get("texto") else ""}
  {faq_html(x["faq"])}
  {cotizar(x["slug"])}
  <section class="section" aria-labelledby="otros-t">
    <div class="wrap">
      {cabeza("Nuestros servicios", "Otros servicios", "otros-t")}
      <div class="tiles tiles-3">{otros}</div>
    </div>
  </section>
  {visitenos(a, compacto=True)}
</main>
{pie(s, a, x["code"], x["msg"])}"""
    migas = ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Frenos en Medellín", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": x["nombre"], "item": f'{BASE}{x["slug"]}/'}]})
    srv = ld({"@context": "https://schema.org", "@type": "Service", "name": f'{x["nombre"]} en Medellín', "serviceType": x["nombre"],
              "description": x["intro"], "url": f'{BASE}{x["slug"]}/', "areaServed": {"@type": "City", "name": "Medellín"},
              "provider": negocio_ref()})
    desc = x.get("desc") or (x["intro"] if len(x["intro"]) <= 158 else x["intro"][:155].rsplit(" ", 1)[0] + "…")
    return documento(title=x["title"] if "Frenoteca" in x["title"] else f'{x["title"]} | Frenoteca', desc=desc, ruta=f'{x["slug"]}/',
                     css="sitio.css", body=body, a=a, og="og-sitio.jpg", body_class="sitio", extra_head=migas + srv + ld_faq(x["faq"]))


SALIDA = os.path.join(RAIZ, "wordpress", "frenoteca-2026", "paginas") if WP else RAIZ


def guia_tile(g):
    return dict(slug=f'guias/{g["slug"]}', nombre=g["titulo"], img=None, icon=g["icon"])


def fecha_txt(iso):
    meses = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
    y, m, d = iso.split("-")
    return f"{int(d)} de {meses[int(m) - 1]} de {y}"


def guias_indice():
    s, a = (BASE, ASSETS[:-7]) if WP else ("../", "../")
    tarjetas = "".join(f"""<a class="guia-card reveal" href="{s}guias/{g["slug"]}/">
  <span class="guia-ico">{ic(g["icon"])}</span>
  <span class="guia-card-t">{g["titulo"]}</span>
  <span class="guia-card-r">{g["resumen"]}</span>
  <span class="guia-card-m">{g["lectura"]} min de lectura {ic("arrow")}</span>
</a>""" for g in GUIAS)
    body = f"""{cabecera(s, a)}
<main id="contenido">
  <section class="svc-hero">
    <div class="wrap">
      <a class="back" href="{s}">{ic("arrow-l")} Volver al inicio</a>
      <p class="eyebrow">{ic("pin")} Frenos en Medellín</p>
      <h1 class="svc-h1">Guías de frenos</h1>
      <p class="lead">Consejos de especialistas con más de 40 años en frenos: cuándo cambiar cada pieza, qué señales vigilar y cómo cuidar tu carro en las lomas de Medellín.</p>
    </div>
  </section>
  <section class="section section-tight bg-gris">
    <div class="wrap guias-grid">{tarjetas}</div>
  </section>
  {cotizar()}
</main>
{pie(s, a, "GUI")}"""
    migas = ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Frenos en Medellín", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": "Guías de frenos", "item": BASE + "guias/"}]})
    blog = ld({"@context": "https://schema.org", "@type": "Blog", "name": "Guías de frenos", "url": BASE + "guias/", "inLanguage": "es-CO",
               "datePublished": min(g["fecha"] for g in GUIAS), "dateModified": max(g.get("actualizado", g["fecha"]) for g in GUIAS),
               "publisher": negocio_ref(),
               "blogPost": [{"@type": "BlogPosting", "headline": g["titulo"], "description": g["desc"], "url": f'{BASE}guias/{g["slug"]}/',
                             "datePublished": g["fecha"], "dateModified": g.get("actualizado", g["fecha"])} for g in GUIAS]})
    return documento(title="Guías de frenos en Medellín | Frenoteca",
                     desc="Guías de frenos de Frenoteca: cuándo cambiar pastillas y discos, señales de desgaste y cómo cuidar los frenos en Medellín.",
                     ruta="guias/", css="sitio.css", body=body, a=a, og="og-sitio.jpg", body_class="sitio", extra_head=blog + migas)


def cuerpo_html(bloques, s):
    """Bloques de texto (guías y texto de categoría) → HTML; {s} en el texto = prefijo hasta la raíz del sitio."""
    html = []
    for tipo, val in bloques:
        if tipo == "h2": html.append(f"<h2>{val}</h2>")
        elif tipo == "p": html.append(f"<p>{val.format(s=s)}</p>")
        elif tipo == "ul": html.append("<ul>" + "".join(f"<li>{ic('check')}<span>{i.format(s=s)}</span></li>" for i in val) + "</ul>")
        elif tipo == "tabla":
            fila = lambda r, t: "<tr>" + "".join(f"<{t}>{c}</{t}>" for c in r) + "</tr>"
            html.append(f'<div class="tabla-wrap"><table><thead>{fila(val[0], "th")}</thead><tbody>{"".join(fila(r, "td") for r in val[1:])}</tbody></table></div>')
        elif tipo == "tip": html.append(f'<aside class="guia-tip">{ic("bolt")}<p>{val.format(s=s)}</p></aside>')
    return "".join(html)


def guia(g):
    s, a = (BASE, ASSETS[:-7]) if WP else ("../../", "../../")
    srv = next((x for x in TODOS if x["slug"] == g["servicio"]), None)
    relacionado = f'<div class="tiles tiles-3 guia-rel">{tile(srv, s, a)}</div>' if srv else ""
    otras = "".join(tile(guia_tile(o), s, a) for o in [o for o in GUIAS if o["slug"] != g["slug"]][:3])
    url = f'{BASE}guias/{g["slug"]}/'
    body = f"""{cabecera(s, a)}
<main id="contenido">
  <article class="section guia">
    <div class="wrap guia-wrap">
      <a class="back" href="{s}guias/">{ic("arrow-l")} Todas las guías</a>
      <p class="eyebrow">{ic(g["icon"])} Guía de frenos · Medellín</p>
      <h1 class="svc-h1 guia-h1">{g["titulo"]}</h1>
      <p class="guia-meta">{ic("calendar")} <time datetime="{g["fecha"]}">{fecha_txt(g["fecha"])}</time> · {ic("clock")} {g["lectura"]} min de lectura · Por especialistas de Frenoteca</p>
      <div class="guia-body">{cuerpo_html(g["cuerpo"], s)}</div>
      <div class="guia-cta">
        <p><strong>¿Dudas con tus frenos?</strong> Escríbenos y te asesoramos. Estamos en la Carrera 50 # 39-87, Medellín.</p>
        <a class="btn btn-wa btn-lg" href="{wa(None, "GUI")}">{ic("wa")} Escríbenos por WhatsApp</a>
      </div>
      {relacionado}
    </div>
  </article>
  {faq_html(g["faq"])}
  <section class="section section-tight bg-gris" aria-labelledby="otras-t">
    <div class="wrap">
      {cabeza("Sigue leyendo", "Más guías de frenos", "otras-t")}
      <div class="tiles tiles-3">{otras}</div>
    </div>
  </section>
</main>
{pie(s, a, "GUI")}"""
    art = ld({"@context": "https://schema.org", "@type": "BlogPosting", "headline": g["titulo"], "description": g["desc"],
              "datePublished": g["fecha"], "dateModified": g.get("actualizado", g["fecha"]), "inLanguage": "es-CO", "mainEntityOfPage": url,
              "image": (ASSETS or BASE + "assets/") + "img/og-sitio.jpg",
              "author": {"@type": "Organization", "name": "Frenoteca S.A.S.", "url": BASE},
              "publisher": negocio_ref()})
    migas = ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Frenos en Medellín", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": "Guías de frenos", "item": BASE + "guias/"},
        {"@type": "ListItem", "position": 3, "name": g["titulo"], "item": url}]})
    return documento(title=g["title"], desc=g["desc"], ruta=f'guias/{g["slug"]}/', css="sitio.css", body=body, a=a,
                     og="og-sitio.jpg", body_class="sitio", extra_head=art + migas + ld_faq(g["faq"]))


def escribir(ruta, html):
    ruta = os.path.join(SALIDA, ruta)
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(html)
    print("✓", os.path.relpath(ruta, RAIZ))


if __name__ == "__main__":
    escribir("index.html", inicio())
    for x in TODOS:
        escribir(f"{x['slug']}.html" if WP else f"{x['slug']}/index.html", servicio(x))
    escribir("guias.html" if WP else "guias/index.html", guias_indice())
    for g in GUIAS:
        escribir(f"guias--{g['slug']}.html" if WP else f"guias/{g['slug']}/index.html", guia(g))
    hoy = time.strftime("%Y-%m-%d")
    # lastmod = última vez que cambió el contenido: al editar una página, sube su «actualizado» (o BASE_LASTMOD si cambian todas)
    BASE_LASTMOD = "2026-11-18"
    fechas = [("", BASE_LASTMOD)] + [(f"{x['slug']}/", x.get("actualizado", BASE_LASTMOD)) for x in TODOS] + [("guias/", BASE_LASTMOD)] + [(f"guias/{g['slug']}/", max(g.get("actualizado", g["fecha"]), BASE_LASTMOD)) for g in GUIAS]
    urls = "".join(f"<url><loc>{BASE}{r}</loc><lastmod>{d}</lastmod></url>" for r, d in fechas)
    escribir("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    if WP:
        sys.exit()  # en WordPress, robots.txt lo maneja WordPress/Yoast
    escribir("robots.txt", f"User-agent: *\n{'Allow: /' if INDEXAR else 'Disallow: /'}\nSitemap: {BASE}sitemap.xml\n")

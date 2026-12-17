# Campaña 1 (15 días) · Trebelno · XV 2027 · genera los 4 documentos en HTML:
# C1-00 Estrategia y pauta · C1-01 Guiones y textos · C1-02 Plan de grabación · C1-03 Plan de edición
import re, pathlib, html
from c1_datos import OFERTA, INCLUYE, COMPARTEN, SEGURIDAD, ANUNCIOS, VARIABLES, VALIDAR

AQUI = pathlib.Path(__file__).parent
CSS = (AQUI / "estilo.css").read_text(encoding="utf-8")
PALETA = """
:root{ --bordo:#7a0f1c; --bordo-claro:#f8e6e8; --oro:#c4161c; --oro-claro:#fcecec; --papel-2:#f7eeef; --linea:#ead6d8; --tinta-3:#8c6f72; }
.cab.eco .num{ background:linear-gradient(160deg,#c4161c 0%,#7a0f1c 100%); }
.txt{ white-space:pre-line; font-size:8.6pt; line-height:1.38; }
.tabla td, .tabla th{ font-size:8.3pt; }
.kpi .big{ font-size:19pt; }
.hora{ font-family:'JetBrains Mono',monospace; font-weight:700; font-size:7.6pt; white-space:nowrap; }
.eco-sec .idea{ font-size:8.4pt; } .eco-sec .variantes li{ font-size:8pt; padding:2px 0; } .eco-sec .beat > div{ padding:3px 6px; font-size:8pt; }
.eco-sec .beat .dice{ font-size:9pt; } .eco-sec .ad .row > div{ padding:3px 8px; } .eco-sec .txt{ font-size:8pt; line-height:1.3; } .eco-sec .nota{ font-size:8pt; }
.wsp{ background:#eef7ee; border:1px solid #cfe5cf; border-radius:6px; padding:7px 10px; font-size:8.6pt; white-space:pre-line; }
"""
FECHA = "v1 · 3 de diciembre de 2026"
SRC = {"G": "GRABAR", "A": "ARCHIVO"}
DOCS = [("00", "Estrategia y pauta", "Jona · Sebastián"), ("01", "Guiones y textos", "Sebastián · Javi"),
        ("02", "Plan de grabación", "Javi · filmmaker"), ("03", "Plan de edición", "Javi · editor")]

def v(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\[\[([^\]]+)\]\]", r'<span class="var">\1</span>', t)
    return t.replace("[VALIDAR]", '<span class="validar">[VALIDAR]</span>')

def chips(f):
    return "".join(f'<span class="src {p}">{SRC[p]}</span>' for p in f.split("+"))

def cabecera(n, titulo, bajada):
    idx = "".join(f'<div class="{"on" if d == n else ""}"><span class="mini">C1 · {d}</span><b>{t}</b><span class="mini">{p}</span></div>' for d, t, p in DOCS)
    para = DOCS[int(n)][2]
    return f"""<div class="doc"><div class="num"><small>Trebelno · XV 2027</small><b>{n}</b><small>Campaña 1 · 15 días</small></div>
    <div class="tit"><span class="chip eco">Campaña 1 · ángulo ganador · Meta Ads</span><h1>{titulo}</h1><p>{bajada}</p>
    <div class="meta"><span>Para: <b>{para}</b></span><span>Versión: <b>{FECHA}</b></span><span>Dirección: <b>Jona</b></span><span>A cámara: <b>Sebastián</b></span><span>Rodaje y edición: <b>Javi</b></span></div></div></div>
    <div class="indice">{idx}</div>"""

def pagina(*partes):
    return '<section class="page">' + "".join(partes) + "</section>"

def documento(titulo, cuerpo):
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{titulo}</title><style>{CSS}{PALETA}</style></head><body>{cuerpo}</body></html>'

def tabla(head, filas, cols=None):
    cg = "<colgroup>" + "".join(f'<col style="width:{c}">' if c else "<col>" for c in cols) + "</colgroup>" if cols else ""
    return f'<table class="tabla" style="table-layout:fixed">{cg}<tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in filas) + "</table>"

OF = OFERTA
incluye_li = "".join(f"<li><b>{a}</b>{' · ' + b if b else ''}</li>" for a, b in INCLUYE)
validar_filas = [(f"<b>{v(q)}</b>", v(p), '<div class="escribir" style="min-width:0;height:18px"></div>') for q, p in VALIDAR]

# ======================================================================
# C1 · 00 · ESTRATEGIA Y PAUTA
# ======================================================================
def doc00():
    p1 = pagina(cabecera("00", "Seis anuncios sobre el ángulo ganador, 15 días, 10 km",
        "La primera de las dos campañas de 15 días. Todo sale de lo que ya funcionó: el anuncio «Congelá el precio de tus XV» y los números reales de la propuesta de Trebelno."),
    f"""<div class="sec"><span class="n">1</span><h2>De dónde partimos</h2><span class="r">Campaña Agenda 2027 · 20/11 al 03/12</span></div>
    <div class="grid g4">
      <div class="card kpi"><span class="lbl">14 días</span><span class="big">233</span><br><span class="mini">conversaciones con ARS 229.543</span></div>
      <div class="card kpi"><span class="lbl">Costo promedio</span><span class="big">$985</span><br><span class="mini">por conversación</span></div>
      <div class="card kpi"><span class="lbl">Últimos 3 días</span><span class="big">$665</span><br><span class="mini">59 conversaciones · el mejor tramo</span></div>
      <div class="card kpi oro"><span class="lbl">Ganador</span><span class="big">72%</span><br><span class="mini">de las conversaciones · $879 c/u</span></div>
    </div>
    <div class="grid g3" style="margin-top:6px">
      <div class="card"><span class="lbl">Lo que vende</span>«Congelá el precio de tus XV»: abre con <i>¿Cuánto va a salir el cumple de 15 en 2027?</i> y promete que lo que reservás hoy es lo que pagás.</div>
      <div class="card"><span class="lbl">Lo que retiene</span>«Todo incluido»: el mejor CTR de la campaña (3,74%). Ver el paquete hace que el precio se lea como razonable.</div>
      <div class="card"><span class="lbl">Lo que no</span>Visita, empatía y cuotas sin número: ganchos que prometen sin mostrar. En esta campaña, todos los anuncios dan un número concreto.</div>
    </div>
    <div class="sec" style="margin-top:12px"><span class="n">2</span><h2>La oferta</h2><span class="r">Propuesta de Trebelno · 24/11</span></div>
    <div class="grid g2">
      <div class="card oro"><span class="lbl">Los números</span>
        <p style="margin:2px 0"><span class="serif" style="font-size:14pt">{OF['invitados']} invitados · todo incluido · desde {OF['precio']}</span></p>
        <ul class="lim"><li><b>Precio final congelado</b> desde el día de la reserva.</li>
        <li><b>Seña de {OF['sena']}</b> para reservar la fecha.</li>
        <li>El resto, <b>en cuotas mensuales</b> hasta {OF['cierre']}.</li>
        <li>Valor con el menú tradicional; pastas y elaborado salen un poco más.</li>
        <li>Capacidad: hasta {OF['capacidad']} invitados.</li></ul></div>
      <div class="card"><span class="lbl">Qué incluye · servicio integral</span><ul class="lim">{incluye_li}</ul>
        <p class="mini" style="margin:3px 0 0">{COMPARTEN} {SEGURIDAD}</p></div>
    </div>
    <div class="nota roja" style="margin-top:8px"><b>Por qué no usamos «cuotas desde $400.000».</b> Con la seña paga quedan {OF['saldo']}. Para pagarlos con cuotas de $400.000 hacen falta unos 19 meses, o sea, fiestas de mediados de 2028. Para una fiesta en 2027 la cuota va de unos $680.000 (diciembre) a más de $2.000.000 (abril). Si el anuncio dice $400.000, llegan mensajes que después no cierran. Usamos el total, la seña y una cuenta real con un mes de ejemplo (anuncio 06).</div>""")

    estructura = [
        ("Campaña", "Trebelno · XV 2027 · C1 · WhatsApp"),
        ("Objetivo", "Interacción → conversaciones por WhatsApp (el mismo que viene funcionando)"),
        ("Presupuesto", "<b>ARS 36.000 por día</b> en el conjunto (≈ USD 20) · 15 días · <b>ARS 540.000</b> en total"),
        ("Conjunto", "Uno solo: con este presupuesto, dividirlo frena el aprendizaje de Meta"),
        ("Ubicación", "<b>Burzaco + 10 km</b> (antes 16 km) · personas que viven en la zona"),
        ("Público", "Advantage+ sin intereses. Meta ya encontró el núcleo: mujeres de 35 a 54 años (las mamás)"),
        ("Ubicaciones", "Facebook e Instagram: Feed, Reels e Historias. Sin Estados de WhatsApp ni Audience Network"),
        ("Anuncios", "Los 6 de esta campaña con su gancho A. Los ganchos B y C quedan editados para la renovación"),
        ("Bienvenida de WhatsApp", "«¡Hola! 👋 Gracias por escribir a Trebelno. Para pasarte el presupuesto, ¿nos contás la fecha (o el mes) de la fiesta y cuántos invitados serían?»"),
    ]
    calendario = [
        ("Vie 05 o sáb 06/12", "Jornada de grabación con Sebastián (mejor si el salón está armado para un evento)"),
        ("06 al 08/12", "Edición de los 6 anuncios con el gancho A + carga en Meta el 08/12 para la revisión"),
        ("Mié 09/12 · día 1", "Lanzamiento. Ese mismo día se pausa la campaña actual para no competir en la misma zona"),
        ("Día 1 a 3", "Sin cambios: Meta aprende. Única excepción: un anuncio con $2.700 gastados y sin conversaciones se pausa"),
        ("Día 4", "Primera poda: se pausa todo anuncio con más de $10.000 gastados y costo mayor a $1.400"),
        ("Día 8 · renovación", "Los 2 o 3 anuncios más caros vuelven con su gancho B, como anuncios nuevos. Los que ganan no se tocan"),
        ("Día 11", "Si la frecuencia pasa de 2,5 o el CTR del mejor anuncio cae un 30%, se suma su gancho C"),
        ("Mar 23/12 · día 15", "Cierre, informe para el cliente y pase a la Campaña 2 con lo que ganó"),
    ]
    p2 = pagina(f"""<div class="sec"><span class="n">3</span><h2>Estructura</h2><span class="r">Se arma en Meta, todavía no</span></div>
    {tabla(["", "Configuración"], [(f"<b>{a}</b>", b) for a, b in estructura], ["34mm", None])}
    <div class="sec" style="margin-top:12px"><span class="n">4</span><h2>Calendario y renovación</h2><span class="r">15 días</span></div>
    {tabla(["Cuándo", "Qué pasa"], [(f'<span class="hora">{a}</span>', b) for a, b in calendario], ["36mm", None])}
    <div class="grid g3" style="margin-top:10px">
      <div class="card oro kpi"><span class="lbl">Meta de la campaña</span><span class="big">≤ $900</span><br><span class="mini">por conversación · unas 600 en 15 días</span></div>
      <div class="card kpi"><span class="lbl">Rango esperable</span><span class="big">450–750</span><br><span class="mini">conversaciones. A 10 km el público es más chico y la impresión puede salir más cara</span></div>
      <div class="card kpi"><span class="lbl">Frecuencia</span><span class="big">≤ 2,5</span><br><span class="mini">si se pasa, entra la renovación de ganchos</span></div>
    </div>""")

    p3 = pagina(f"""<div class="sec"><span class="n">5</span><h2>Para responder en WhatsApp</h2><span class="r">Mismos números que el anuncio</span></div>
    <p class="lead">Si el WhatsApp dice algo distinto del anuncio, se pierde la venta. Esta es la respuesta base para Sebastián; se completa con la fecha y los invitados de cada consulta.</p>
    <div class="grid g2">
      <div class="wsp">¡Hola! Gracias por escribirnos 😊
Para {OF['invitados']} invitados con todo incluido, la fiesta sale desde {OF['precio']}, con el precio final congelado desde el día que reservás.

Se reserva con una seña de {OF['sena']} y el resto se paga en cuotas mensuales hasta {OF['cierre']}. Para tu fecha serían <span class="var">N</span> cuotas de <span class="var">$ CUOTA</span>.

Incluye catering (4 menús para elegir), barra de tragos, bebidas libres, DJ, luces, pantallas, ambientación, parque y fotografía.

¿Querés venir a conocer el salón esta semana?</div>
      <div class="card"><span class="lbl">Cómo medimos de verdad</span><ul class="check one">
        <li>Etiqueta «C1» en cada chat que llega de esta campaña</li>
        <li>Etiquetas: Calificado (dio fecha e invitados) · Visita · Presupuesto · Seña</li>
        <li>Cada lunes, Sebastián pasa a Jona cuántos chats hay en cada etiqueta</li>
        <li>Con eso calculamos cuánto cuesta cada visita y cada seña, que es lo que importa</li></ul></div>
    </div>
    <div class="sec" style="margin-top:12px"><span class="n">6</span><h2>Antes de grabar: validar con Sebastián</h2><span class="r">5 respuestas</span></div>
    {tabla(["Pregunta", "Por qué importa", "Respuesta"], validar_filas, ["52mm", None, "44mm"])}""")
    return documento("Trebelno · C1 · 00 Estrategia y pauta", p1 + p2 + p3)

# ======================================================================
# C1 · 01 · GUIONES Y TEXTOS
# ======================================================================
def ficha(a):
    g = "".join(f'<li class="{"rec" if l == "A" else ""}"><b class="l">{l}</b><span>{v(d)}<br><span class="mini">{v(se)}</span></span><span class="scr">{v(p)}</span></li>' for l, d, p, se in a["ganchos"])
    beats = '<div class="beat h"><div class="tc">Tiempo</div><div class="pl">Plano · fuente</div><div>Qué dice Sebastián</div><div>Texto en pantalla</div></div>'
    beats += "".join(f'<div class="beat avoid"><div class="tc">{t}</div><div class="pl">{chips(f)}<br>{v(p)}</div><div class="dice">{v(d)}</div><div class="lee">{v(l)}</div></div>' for t, p, f, d, l in a["beats"])
    ad = a["ad"]
    return f"""<section class="page eco-sec">
  <div class="cab eco">
    <div class="num"><small>Anuncio</small><b>{a['n']}</b><small>{a['angulo']}</small></div>
    <div class="tit"><span class="chip eco">Ángulo ganador</span><span class="chip neutro">Dónde: {a['donde']}</span>
      <h2>{v(a['titulo'])}</h2><div class="idea">{v(a['idea'])}</div></div>
    <div class="estado"><span><i class="box"></i>Validado</span><span><i class="box"></i>Grabado</span><span><i class="box"></i>Editado A</span><span><i class="box"></i>Editado B y C</span><span><i class="box"></i>En Meta</span></div>
  </div>
  <p class="mini" style="margin:0 0 4px"><b>Utilería:</b> {v(a['prop'])} · <b>Duración:</b> 25 a 30 s · <b>Formato:</b> 9:16</p>
  <span class="lbl">Tres ganchos · A sale el día 1 · B entra en la renovación del día 8 · C queda de reserva</span>
  <ul class="variantes">{g}</ul>
  <div class="riel">{beats}</div>
  <div class="ad avoid">
    <div class="row"><div>Texto principal</div><div class="txt">{v(ad['principal'])}</div></div>
    <div class="row"><div>Título</div><div><b>{v(ad['titulo'])}</b></div></div>
    <div class="row"><div>Descripción</div><div>{v(ad['desc'])}</div></div>
    <div class="row"><div>Primera línea B</div><div>{v(ad['primera_b'])} <span class="mini">(reemplaza la primera línea cuando sale el gancho B)</span></div></div>
    <div class="row"><div>Botón</div><div>Enviar mensaje de WhatsApp</div></div>
  </div>
  <div class="nota" style="margin-top:6px"><b>Nota.</b> {v(a['nota'])}</div>
</section>"""

def doc01():
    intro = pagina(cabecera("01", "Guiones y textos de los seis anuncios",
        "Una hoja por anuncio: los tres ganchos, el guion segundo a segundo y el texto para Meta. Todo lo que dice Sebastián sale de la propuesta real del salón."),
    f"""<div class="sec"><span class="n">★</span><h2>Lo que se repite en los seis</h2><span class="r">Leer antes de grabar</span></div>
    <div class="grid g3">
      <div class="card oro"><span class="lbl">La oferta, siempre igual</span><span class="serif" style="font-size:12.5pt">{OF['invitados']} invitados · todo incluido · desde {OF['precio']}</span><br>Precio final congelado · seña de {OF['sena']} · el resto mes a mes hasta {OF['cierre']}.</div>
      <div class="card"><span class="lbl">Cómo habla Sebastián</span>Le habla a una sola mamá. Frases cortas, con voseo, mirando a lente. Los números se dicen completos y despacio: «siete millones novecientos ochenta mil». Si se traba, repite la frase entera.</div>
      <div class="card"><span class="lbl">El cierre</span>Siempre a WhatsApp y pidiendo dos datos: la fecha y la cantidad de invitados. El 02 usa la palabra «CONGELAR». Ninguno promete algo que no esté en la propuesta.</div>
    </div>
    <div class="nota" style="margin-top:8px">Fuente de cada plano: <span class="src G">GRABAR</span> se graba en la jornada · <span class="src A">ARCHIVO</span> sale del material de fiestas reales y de los testimonios de madres. Lo amarillo se completa con el salón antes de grabar; <span class="validar">[VALIDAR]</span> es una frase que Sebastián tiene que aprobar.</div>
    <h3>Índice</h3>
    {tabla(["#", "Anuncio", "Ángulo", "Gancho A (pantalla)", "Título en Meta"], [(f"<b>{a['n']}</b>", f"<b>{v(a['titulo'])}</b>", a['angulo'], v(a['ganchos'][0][2]), v(a['ad']['titulo'])) for a in ANUNCIOS], ["8mm", "46mm", "30mm", None, "44mm"])}
    <div class="grid g2" style="margin-top:10px">
      <div class="card"><span class="lbl">Por qué seis y no más</span>Con ARS 36.000 por día, Meta puede darle a cada anuncio unos $6.000 diarios: alcanza para que en 3 o 4 días se vea cuál gana. Con más anuncios, ninguno llega a juntar datos.</div>
      <div class="card"><span class="lbl">Por qué tres ganchos por anuncio</span>La renovación no necesita otra jornada: se cambian los primeros 3 segundos y la primera línea del texto. Los 18 ganchos se graban el mismo día.</div>
    </div>""")
    filas = [(f'<span class="var" style="white-space:normal">{k}</span>', d, n, '<div class="escribir" style="min-width:0;height:18px"></div>') for k, d, n in VARIABLES]
    cierre = pagina(f"""<div class="sec"><span class="n">D</span><h2>Datos a completar y validar</h2><span class="r">Antes de la jornada</span></div>
    <p class="lead">Se completa una sola vez y el mismo valor va en el guion, el texto del anuncio y la respuesta de WhatsApp.</p>
    {tabla(["Dato", "Qué es", "Anuncio", "Valor real"], filas, ["52mm", None, "16mm", "50mm"])}
    <div style="height:8px"></div>
    {tabla(["Pregunta", "Por qué importa", "Respuesta"], validar_filas, ["52mm", None, "44mm"])}
    <div class="sep"></div>
    <div class="card" style="width:50%"><span class="lbl">Guiones aprobados por Trebelno</span><div style="height:14mm"></div><div class="escribir"></div><span class="mini">Nombre y fecha</span></div>""")
    return documento("Trebelno · C1 · 01 Guiones y textos", intro + "".join(ficha(a) for a in ANUNCIOS) + cierre)

# ======================================================================
# C1 · 02 · PLAN DE GRABACIÓN
# ======================================================================
BLOQUES = [
    ("30 min", "Llegada", "Luz, sonido y prueba de cámara. Teleprompter cargado con los 6 guiones. Sebastián ya vestido", "—"),
    ("45 min", "Barra", "02 completo: frapera con la etiqueta (5 tomas, el hielo nunca cae igual), ganchos A, B y C, cuerpo y cierre", "02"),
    ("60 min", "Mesa armada", "03 con el almanaque y 06 con el block: ganchos, cuerpo, cierre y planos cenitales de la escritura", "03 · 06"),
    ("60 min", "Recorrido", "04 walk & talk con gimbal por los 8 servicios (3 pasadas completas) + un plano de 3 s por servicio para la ráfaga del gancho C", "04"),
    ("45 min", "Pista con luces", "01 completo con la hoja · cierres de 05 (2 versiones) · ganchos de 04 en la pista", "01 · 05"),
    ("30 min", "Reserva", "Tomas que hayan salido mal · 3 ganchos extra para la Campaña 2 · fotos fijas de cada sector", "Todos"),
]

def doc02():
    filas = [(f'<span class="hora">{t}</span>', f"<b>{d}</b>", q, c, '<span class="box"></span>') for t, d, q, c in BLOQUES]
    p1 = pagina(cabecera("02", "Plan de grabación: una jornada, unas 4 horas y media",
        "Ordenada por lugar del salón, no por número de anuncio: se arma la luz una vez por lugar y se graba todo lo que va ahí."),
    f"""<div class="sec"><span class="n">1</span><h2>La jornada, en bloques</h2><span class="r">Sebastián a cámara · Javi</span></div>
    {tabla(["Tiempo", "Dónde", "Qué se graba", "Anuncios", "Listo"], filas, ["16mm", "26mm", None, "18mm", "11mm"])}
    <div class="grid g3" style="margin-top:10px">
      <div class="card oro"><span class="lbl">El mejor día</span>El de un evento, de tarde, con el salón armado, las luces encendidas y antes de que lleguen los invitados. Así todo se ve como en una fiesta real sin armar nada extra.</div>
      <div class="card"><span class="lbl">Vestuario de Sebastián</span>Camisa lisa de color sólido (blanco, celeste o bordó oscuro) que contraste con el salón. Sin logos ni rayas finas, que vibran en cámara. Llevar una segunda camisa para el 06.</div>
      <div class="card"><span class="lbl">Teleprompter</span>Una app en el celular, debajo de la lente. Una frase por línea, letra grande y velocidad lenta. Se graba frase por frase: Javi corta en la edición.</div>
    </div>
    <div class="sec" style="margin-top:12px"><span class="n">2</span><h2>Utilería</h2><span class="r">Preparar el día anterior</span></div>
    <ul class="check">
      <li>Hoja A4 con «$7.980.000» en fibrón negro grueso (01)</li>
      <li>Etiqueta de precio plastificada «$7.980.000» (02)</li>
      <li>Frapera de la barra y hielo en cantidad (02)</li>
      <li>Almanaque 2027 impreso en A2, con fechas tomadas reales tachadas (03)</li>
      <li>Fibrón rojo grueso (03)</li>
      <li>Block blanco grande y fibrón negro, con la cuenta ensayada (06)</li>
      <li>Salón armado: mesas vestidas, mesa dulce y luces de pista</li>
      <li>Técnico de luces presente para la pista y la cabina</li>
    </ul>""")
    p1b = pagina(f"""<div class="sec"><span class="n">3</span><h2>Del archivo</h2><span class="r">Javi lo separa antes de la jornada</span></div>
    {tabla(["Material", "Para", "Archivo · minuto", "OK"], [
        ("Pista llena, carioca, luces y humo", "01 · 02 · 03", '<div class="escribir" style="min-width:0"></div>', '<span class="box"></span>'),
        ("Entradas de quinceañeras", "03 · 05", '<div class="escribir" style="min-width:0"></div>', '<span class="box"></span>'),
        ("Catering: platos que salen y se sirven", "01 · 04", '<div class="escribir" style="min-width:0"></div>', '<span class="box"></span>'),
        ("Barra en acción, mesa dulce, salón armado", "01 · 02 · 04", '<div class="escribir" style="min-width:0"></div>', '<span class="box"></span>'),
        ("Fotógrafo trabajando en una fiesta", "04", '<div class="escribir" style="min-width:0"></div>', '<span class="box"></span>'),
        ("Testimonios de madres: las 3 mejores frases, transcriptas", "05", '<div class="escribir" style="min-width:0"></div>', '<span class="box"></span>'),
        ("Vals, velas, mamás emocionadas", "05", '<div class="escribir" style="min-width:0"></div>', '<span class="box"></span>'),
    ], [None, "26mm", "46mm", "10mm"])}
    <div class="sec" style="margin-top:12px"><span class="n">4</span><h2>Técnica y equipo</h2><span class="r">Igual que en Menutti</span></div>
    <div class="grid g3">
      <div class="card"><span class="lbl">Técnica</span><ul class="lim"><li>Vertical 9:16 nativo, 4K a 30 cuadros por segundo.</li><li>Corbatero en todas las tomas habladas y 30 s de ambiente en cada lugar.</li><li>2 s quieto antes y después de cada frase.</li><li>Los números en pantalla (hoja, etiqueta, block) siempre en foco y sin reflejos.</li></ul></div>
      <div class="card"><span class="lbl">Equipo</span><ul class="check one"><li>Cámara 4K + celular de respaldo</li><li>Gimbal</li><li>Trípode y cenital para el block</li><li>2 corbateros</li><li>LED con difusor</li><li>Celular con teleprompter</li></ul></div>
      <div class="card"><span class="lbl">Antes de arrancar</span><ul class="check one"><li>Las 5 preguntas de C1 · 00 respondidas</li><li>Cuenta del 06 confirmada por el salón</li><li>Frases de madres elegidas</li><li>Autorizaciones de las familias para publicidad paga</li><li>Celulares en modo avión durante las tomas</li></ul></div>
    </div>""")
    tomas = []
    for a in ANUNCIOS:
        g = [b for b in a["beats"] if "G" in b[2]]
        items = [f"Gancho {l}: 3 tomas" for l, *_ in a["ganchos"] if not (a["n"] == "05" and l in "AB")]
        items += [f"{t} · {p}" for t, p, *_ in g[1:]]
        items.append("2 tomas completas de corrido, para tener continuidad")
        tomas.append(f'<div class="card avoid"><span class="lbl">Anuncio {a["n"]} · {v(a["titulo"])}</span><ul class="check one">' + "".join(f"<li>{v(i)}</li>" for i in items) + "</ul></div>")
    p2 = pagina(f"""<div class="sec"><span class="n">5</span><h2>Lista de tomas por anuncio</h2><span class="r">Tildar en el set</span></div>
    <div class="grid g3">{''.join(tomas)}</div>
    """)
    return documento("Trebelno · C1 · 02 Plan de grabación", p1 + p1b + p2)

# ======================================================================
# C1 · 03 · PLAN DE EDICIÓN
# ======================================================================
def doc03():
    exp = []
    for a in ANUNCIOS:
        for l, prio, cuando in [("A", "1", "08/12 · antes del lanzamiento"), ("B", "2", "15/12 · día 7"), ("C", "3", "18/12 · día 10")]:
            exp.append((f'<span class="hora">C1_{a["n"]}_{a["corto"]}_{l}.mp4</span>', f"<b>{a['n']}</b> · {v(a['titulo'])}", f"Gancho {l}", cuando, '<span class="box"></span>'))
    p1 = pagina(cabecera("03", "Plan de edición: 18 videos en tres entregas",
        "Cada anuncio se edita una vez con su cuerpo y su cierre; después se le cambian los primeros 3 segundos para las versiones B y C."),
    f"""<div class="sec"><span class="n">1</span><h2>Cómo se arma cada video</h2><span class="r">25 a 30 s · 9:16</span></div>
    <div class="grid g4">
      <div class="card"><span class="lbl">0 a 3 s · gancho</span>Arranca en movimiento, sin logo ni presentación. El texto del gancho aparece en el cuadro 1.</div>
      <div class="card"><span class="lbl">Ritmo</span>Un corte cada 1,5 a 2 s. Las tomas de archivo, en su mejor segundo: entrada, carioca, platos saliendo.</div>
      <div class="card"><span class="lbl">Los números</span>Cada vez que Sebastián dice un número, aparece en pantalla grande: $7.980.000, $500.000, 80 invitados.</div>
      <div class="card"><span class="lbl">Cierre</span>Tarjeta fija de 2 s: «DESDE $7.980.000 · PRECIO CONGELADO · ESCRIBINOS» + logo de Trebelno.</div>
    </div>
    <div class="sec" style="margin-top:12px"><span class="n">2</span><h2>Subtítulos</h2><span class="r">Estilo Menutti (avatar de Diego)</span></div>
    <div class="grid g2">
      <div class="card"><ul class="lim">
        <li>Montserrat Bold, en mayúsculas, de 2 a 4 palabras por pantalla.</li>
        <li>Blanco con sombra suave; la palabra clave en <b style="color:#c4161c">rojo Trebelno</b> (#C4161C).</li>
        <li>Dentro de la zona segura: entre 270 y 1250 px desde arriba, para que no los tapen los botones de Reels ni el recorte 4:5 del Feed.</li>
        <li>Sin animaciones de motion graphics: aparecen y desaparecen al corte, como en Menutti.</li></ul></div>
      <div class="card"><span class="lbl">Palabras en rojo</span><p style="margin:2px 0">CONGELADO · TODO INCLUIDO · $7.980.000 · $500.000 · 80 INVITADOS · MES A MES · el número de cuotas del 06</p>
        <span class="lbl" style="margin-top:6px">Música</span><p style="margin:2px 0">Fiesta actual, de la biblioteca de Meta o libre de derechos, bajo la voz (−18 dB). La voz se tiene que entender en el parlante del celular.</p></div>
    </div>
    """)
    p1b = pagina(f"""<div class="sec"><span class="n">3</span><h2>Entregas y nombres de archivo</h2><span class="r">A → B → C</span></div>
    {tabla(["Archivo", "Anuncio", "Versión", "Entrega", "OK"], exp, ["58mm", None, "18mm", "42mm", "10mm"])}""")
    p2 = pagina("""<div class="sec"><span class="n">4</span><h2>Antes de entregar</h2><span class="r">Revisar en cada video</span></div>
    <ul class="check one" style="font-size:9pt">
      <li>9:16, 1080 × 1920, de 25 a 30 s</li>
      <li>El gancho se entiende en los primeros 3 s sin sonido</li>
      <li>Los números son los de la propuesta: $7.980.000 · 80 invitados · seña de $500.000 · precio congelado</li>
      <li>Nunca aparece «cuotas desde $400.000» ni «24 cuotas»</li>
      <li>Ningún dato amarillo sin completar</li>
      <li>Subtítulos estilo Menutti, dentro de la zona segura, con palabras clave en rojo</li>
      <li>La frase de la mamá (05) es textual</li>
      <li>Tarjeta de cierre con logo de Trebelno</li>
      <li>Sin marcas ajenas a la vista (botellas, logos de proveedores)</li>
      <li>Exportado con el nombre de esta guía</li>
    </ul>
    <div class="nota" style="margin-top:8px">Cada entrega se la pasás a Jona por Drive. Se revisa cuadro por cuadro (números, subtítulos y tiempos) antes de subirla a Meta.</div>
    <div class="sec" style="margin-top:14px"><span class="n">5</span><h2>Cómo se renueva sin volver a grabar</h2><span class="r">Día 8 y día 11</span></div>
    <div class="grid g2">
      <div class="card"><span class="lbl">En la edición</span>La versión B y la C usan el mismo proyecto que la A: solo cambian los primeros 3 segundos y el subtítulo del gancho. Javi deja una secuencia por anuncio con los tres ganchos en pistas separadas.</div>
      <div class="card"><span class="lbl">En Meta</span>Cada versión nueva se sube como anuncio nuevo en el mismo conjunto, con la «primera línea B» del texto. El anuncio viejo se pausa recién cuando el nuevo ya está publicado.</div>
    </div>""")
    return documento("Trebelno · C1 · 03 Plan de edición", p1 + p1b + p2)

if __name__ == "__main__":
    for nombre, fn in [("c1_00", doc00), ("c1_01", doc01), ("c1_02", doc02), ("c1_03", doc03)]:
        (AQUI / f"{nombre}.html").write_text(fn(), encoding="utf-8")
        print("ok", nombre)

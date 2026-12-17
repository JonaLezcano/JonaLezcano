# Renovación R1 · Trebelno · XV 2027 · «Guiones y textos» de los dos anuncios nuevos del ángulo ganador.
# Mismo formato que C1 · 01: intro, una hoja por anuncio y datos a validar. Reusa estilos y helpers de c1.py.
import pathlib
from c1 import CSS, PALETA, v, chips, tabla, pagina, documento
from r1_datos import ANUNCIOS, VARIABLES, VALIDAR

AQUI = pathlib.Path(__file__).parent
FECHA = "R1 · 17 de diciembre de 2026"

def cabecera(titulo, bajada):
    return f"""<div class="doc"><div class="num"><small>Trebelno · XV 2027</small><b>R1</b><small>Renovación</small></div>
    <div class="tit"><span class="chip eco">Renovación · ángulo ganador: la seña · Meta Ads</span><h1>{titulo}</h1><p>{bajada}</p>
    <div class="meta"><span>Para: <b>Sebastián · Javi</b></span><span>Versión: <b>{FECHA}</b></span><span>Dirección: <b>Jona</b></span><span>A cámara: <b>Sebastián</b></span><span>Rodaje y edición: <b>Javi</b></span></div></div></div>"""

def ficha(a):
    g = "".join(f'<li class="{"rec" if l == "A" else ""}"><b class="l">{l}</b><span>{v(d)}<br><span class="mini">{v(se)}</span></span><span class="scr">{v(p)}</span></li>' for l, d, p, se in a["ganchos"])
    beats = '<div class="beat h"><div class="tc">Tiempo</div><div class="pl">Plano · fuente</div><div>Qué dice Sebastián</div><div>Texto en pantalla</div></div>'
    beats += "".join(f'<div class="beat avoid"><div class="tc">{t}</div><div class="pl">{chips(f)}<br>{v(p)}</div><div class="dice">{v(d)}</div><div class="lee">{v(l)}</div></div>' for t, p, f, d, l in a["beats"])
    ad = a["ad"]
    return f"""<section class="page eco-sec">
  <div class="cab eco">
    <div class="num"><small>Anuncio</small><b>{a['n']}</b><small>{a['angulo']}</small></div>
    <div class="tit"><span class="chip eco">Ángulo ganador · la seña</span><span class="chip neutro">Dónde: {a['donde']}</span>
      <h2>{v(a['titulo'])}</h2><div class="idea">{v(a['idea'])}</div></div>
    <div class="estado"><span><i class="box"></i>Validado</span><span><i class="box"></i>Grabado</span><span><i class="box"></i>Editado A</span><span><i class="box"></i>Editado B y C</span><span><i class="box"></i>En Meta</span></div>
  </div>
  <p class="mini" style="margin:0 0 4px"><b>Utilería:</b> {v(a['prop'])} · <b>Duración:</b> 25 a 30 s · <b>Formato:</b> 9:16</p>
  <span class="lbl">Tres ganchos · A sale primero · B entra a los 7 días o si el costo sube un 30% · C queda de reserva</span>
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

intro = pagina(cabecera("Dos guiones nuevos sobre la seña de $500.000",
    "Renovación de creativos con el ángulo ganador. Una hoja por anuncio: los tres ganchos, el guion segundo a segundo y el texto para Meta."),
f"""<div class="sec"><span class="n">1</span><h2>Por qué la seña</h2><span class="r">Datos de Meta · 14 al 17/12</span></div>
<div class="grid g4">
  <div class="card kpi oro"><span class="lbl">Ganador por costo</span><span class="big">$1.109</span><br><span class="mini">por conversación · «Con $500.000 reservás tu fecha»</span></div>
  <div class="card kpi"><span class="lbl">Contra «Precio congelado»</span><span class="big">−27%</span><br><span class="mini">$1.524 por conversación</span></div>
  <div class="card kpi"><span class="lbl">Conversaciones</span><span class="big">18</span><br><span class="mini">con menos de la mitad de la inversión</span></div>
  <div class="card kpi"><span class="lbl">CTR</span><span class="big">2,65%</span><br><span class="mini">«Precio congelado»: 1,64%</span></div>
</div>
<div class="grid g3" style="margin-top:6px">
  <div class="card"><span class="lbl">Qué funciona</span>Un número bajo para empezar. La familia no tiene que juntar $7.980.000: con $500.000 la fecha ya es suya y el precio queda congelado.</div>
  <div class="card"><span class="lbl">Qué le falta</span>El video actual lo dice una vez y sigue. Los dos nuevos le dan a la seña una razón: el 13 despeja la duda «¿dónde está la trampa?» y el 14 explica por qué conviene reservar ya.</div>
  <div class="card"><span class="lbl">Qué no cambia</span>La oferta, los números y el cierre a WhatsApp pidiendo la fecha. Son ejecuciones nuevas del mismo mensaje, no un ángulo nuevo.</div>
</div>
<div class="sec" style="margin-top:12px"><span class="n">★</span><h2>Lo que se repite en los dos</h2><span class="r">Leer antes de grabar</span></div>
<div class="grid g3">
  <div class="card oro"><span class="lbl">La oferta, siempre igual</span><span class="serif" style="font-size:12.5pt"><span class="var">INVITADOS</span> invitados · todo incluido · desde $7.980.000</span><br>Seña de $500.000 · precio final congelado · el resto mes a mes hasta 10 días antes del evento.</div>
  <div class="card"><span class="lbl">Cómo habla Sebastián</span>Le habla a una sola mamá. Frases cortas, con voseo, mirando a lente. Los números se dicen completos y despacio: «quinientos mil», «siete millones novecientos ochenta mil».</div>
  <div class="card"><span class="lbl">Cómo entran en Meta</span>Como anuncios 13 y 14 en el conjunto A, sin apagar los 3 que están activos. A los 4 días se deja el que tenga menor costo por conversación.</div>
</div>
<div class="nota" style="margin-top:8px">Fuente de cada plano: <span class="src G">GRABAR</span> se graba en la jornada · <span class="src A">ARCHIVO</span> sale del material de fiestas reales. Lo amarillo se completa con el salón antes de grabar; <span class="validar">[VALIDAR]</span> es una frase que Sebastián tiene que aprobar.</div>
<h3>Índice</h3>
{tabla(["#", "Anuncio", "Ángulo", "Gancho A (pantalla)", "Título en Meta"], [(f"<b>{a['n']}</b>", f"<b>{v(a['titulo'])}</b>", a['angulo'], v(a['ganchos'][0][2]), v(a['ad']['titulo'])) for a in ANUNCIOS], ["10mm", "46mm", "30mm", None, "44mm"])}""")

validar_filas = [(f"<b>{v(q)}</b>", v(p), '<div class="escribir" style="min-width:0;height:18px"></div>') for q, p in VALIDAR]
filas = [(f'<span class="var" style="white-space:normal">{k}</span>', d, n, '<div class="escribir" style="min-width:0;height:18px"></div>') for k, d, n in VARIABLES]
archivos = [(f'<span class="hora">R1_{a["n"]}_{a["corto"]}_A / _B / _C.mp4</span>', f"<b>{a['n']}</b> · {v(a['titulo'])}", "A primero; B y C después", '<span class="box"></span>') for a in ANUNCIOS]
cierre = pagina(f"""<div class="sec"><span class="n">D</span><h2>Datos a completar y validar</h2><span class="r">Antes de grabar</span></div>
<p class="lead">Se completa una sola vez y el mismo valor va en el guion, el texto del anuncio y la respuesta de WhatsApp.</p>
{tabla(["Dato", "Qué es", "Anuncio", "Valor real"], filas, ["40mm", None, "16mm", "46mm"])}
<div style="height:8px"></div>
{tabla(["Pregunta", "Por qué importa", "Respuesta"], validar_filas, ["50mm", None, "44mm"])}
<div class="sec" style="margin-top:12px"><span class="n">G</span><h2>Grabación y edición</h2><span class="r">Media jornada · se puede sumar a otra grabación</span></div>
<div class="grid g2">
  <div class="card"><span class="lbl">Para grabar</span><ul class="check one">
    <li>Celular con el chat real abierto, nombre y foto tapados (13)</li>
    <li>Dos hojas A3 «RESERVÁS HOY» y «RESERVÁS EN MAYO», con la cuenta ensayada (14)</li>
    <li>Fibrón rojo grueso y cenital para las hojas (14)</li>
    <li>Cada gancho: 3 tomas. Cuerpo y cierre: 2 tomas de corrido</li>
    <li>Del archivo: entrada y pista, catering, barra, DJ y fotógrafo</li></ul></div>
  <div class="card"><span class="lbl">Para editar</span><ul class="check one">
    <li>Subtítulos estilo Menutti, en la zona segura; en rojo: $500.000, CONGELADO, TODO INCLUIDO</li>
    <li>13: sticker de comentario de Instagram con la pregunta real, del cuadro 1 al 3</li>
    <li>14: los montos de cuota grandes en pantalla, cuando Sebastián los dice</li>
    <li>Tarjeta de cierre de 2 s: «SEÑA $500.000 · PRECIO CONGELADO · ESCRIBINOS» + logo</li></ul></div>
</div>
<div style="height:8px"></div>
{tabla(["Archivo", "Anuncio", "Versión", "OK"], archivos, ["62mm", None, "40mm", "10mm"])}
<div class="card" style="width:50%;margin-top:8px"><span class="lbl">Guiones aprobados por Trebelno</span><div style="height:8mm"></div><div class="escribir"></div><span class="mini">Nombre y fecha</span></div>""")

(AQUI / "r1_01.html").write_text(documento("Trebelno · R1 · Guiones de renovación", intro + "".join(ficha(a) for a in ANUNCIOS) + cierre), encoding="utf-8")
print("ok r1_01")

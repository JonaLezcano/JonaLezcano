# Informe final de la campaña Agenda 2027 (20/11 al 03/12/2026) + carátulas del PDF combinado
# (informe final + Campaña 1). Datos de Meta al 03/12/2026 a la noche (el 03/12 es parcial).
import re, pathlib
AQUI = pathlib.Path(__file__).parent
CSS = re.search(r'CSS = """(.*?)"""', (AQUI / "informe_pdf.py").read_text(encoding="utf-8"), re.S).group(1)
CSS += """
.cover-full { height: 262mm; display:flex; flex-direction:column; justify-content:space-between; border-top: 10px solid var(--bordo); padding-top: 14mm; }
.cover-full h1 { font-size: 40pt; margin: 6mm 0 4mm; }
.cover-full .big-lead { font-size: 14pt; color: var(--ink2); max-width: 150mm; }
.cover-full .facts { display:grid; grid-template-columns: repeat(4,1fr); gap: 4mm; border-top: 1.5px solid var(--bordo); padding-top: 5mm; }
.cover-full .facts b { display:block; font-size: 7pt; letter-spacing:.14em; text-transform: uppercase; color: var(--muted); margin-bottom: 1mm; }
.cover-full .facts span { font-family: Fraunces, Georgia, serif; font-size: 13pt; }
.cover-full .parte { font-family: Fraunces, Georgia, serif; font-size: 90pt; color: var(--rosa); line-height: .9; margin: 0; }
.indice2 { list-style:none; padding:0; margin: 0; } .indice2 li { display:grid; grid-template-columns: 22mm 1fr; padding: 2.4mm 0; border-top: 1px solid var(--line); font-size: 10.5pt; }
.indice2 li b { color: var(--bordo); font-variant-numeric: tabular-nums; }
.charts.one { grid-template-columns: 1fr; }
"""

def money(v): return "—" if v is None else "$" + f"{round(v):,}".replace(",", ".")
def num(v): return "—" if v is None else f"{round(v):,}".replace(",", ".")
def pct(v, d=2): return "—" if v is None else f"{v:.{d}f}".replace(".", ",") + "%"

# ---------- datos (Meta, campaña 120254011209730418) ----------
D = [  # fecha, gasto, conversaciones, impresiones, clics, reproducciones de 3 s
 ("20/11", 12162.06, 13, 3308, 76, 524), ("21/11", 18648.18, 9, 5679, 116, 824), ("22/11", 20170.88, 19, 5261, 130, 821),
 ("23/11", 22559.01, 25, 3508, 138, 669), ("24/11", 22406.47, 21, 4913, 172, 1007), ("25/11", 16869.29, 23, 4127, 129, 799),
 ("26/11", 7607.35, 11, 1900, 45, 354), ("27/11", 14729.29, 12, 3601, 98, 656), ("28/11", 15692.89, 11, 4042, 78, 750),
 ("29/11", 22088.70, 15, 5489, 150, 1088), ("30/11", 17394.63, 15, 3964, 111, 729), ("01/12", 10677.10, 17, 2321, 82, 527),
 ("02/12", 19646.52, 22, 5937, 149, 1196), ("03/12", 9410.56, 20, 3850, 119, 784),
]
T = dict(gasto=230062.93, conv=233, imp=57900, alcance=26115, frec=2.22, ctr=2.75, cpm=3973, clics=1593, v3=10728)
T["costo"] = T["gasto"] / T["conv"]
ANT = dict(nombre="XV WhatsApp · Mensajes · Oct 22", gasto=272679.79, conv=341, imp=94450, alcance=40282, clics=2518, ctr=2.67, cpm=2887, v3=17097)
ANT["costo"] = ANT["gasto"] / ANT["conv"]
ANT_TOTAL = dict(gasto=276563, conv=343, costo=806)

ETAPAS = [("Lanzamiento con 6 anuncios", "20 al 23/11", 0, 4), ("Después del ajuste", "24 al 26/11", 4, 7),
          ("Fin de semana largo", "27 al 30/11", 7, 11), ("Cierre", "01 al 03/12", 11, 14)]
et = []
for nom, rango, a, b in ETAPAS:
    rs = D[a:b]; g = sum(r[1] for r in rs); c = sum(r[2] for r in rs); i = sum(r[3] for r in rs)
    et.append((nom, rango, g, c, g / c, 100 * sum(r[4] for r in rs) / i, 100 * sum(r[5] for r in rs) / i))

ANUNCIOS = [  # nombre, estado, gasto total, conv total, gasto desde 24/11, conv desde 24/11, ctr total
 ("Precio congelado (ganador de la campaña anterior)", "Activo", 147243.77, 167, 114710.05, 131, 2.65),
 ("Todo incluido", "Activo", 33807.19, 35, 20766.27, 22, 3.74),
 ("Cuotas fijas", "Activo", 22717.25, 16, 20158.15, 13, 3.23),
 ("Visita al salón", "Pausado el 23/11", 11674.69, 7, 0, 0, 2.54),
 ("Empatía", "Pausado el 23/11", 11204.05, 6, 0, 0, 1.51),
 ("Testimonios", "Activo, casi sin entrega", 3415.98, 2, 888.33, 1, 2.45),
]
UBIC = [  # ubicación, gasto, conversaciones
 ("Reels de Facebook", 75431.82, 91), ("Feed de Facebook", 49543.44, 51), ("Feed de Instagram", 43911.91, 44),
 ("Reels de Instagram", 21636.64, 20), ("Estados de WhatsApp (hasta el 23/11)", 18145.17, 11), ("Historias de Instagram", 15638.01, 9),
 ("Historias de Facebook", 4816.82, 6), ("Otras ubicaciones", 20.1 + 78.55 + 596.85 + 43.94 + 195.26 + 3.98 + 0.44, 1),
]
PUB = [("Mujeres 18–24", 9940.69, 8), ("Mujeres 25–34", 34537.70, 33), ("Mujeres 35–44", 67254.00, 71), ("Mujeres 45–54", 57124.48, 50),
       ("Mujeres 55–64", 14399.24, 15), ("Mujeres 65+", 6368.10, 7),
       ("Hombres (todas las edades)", 1328.7 + 5756.7 + 16899.07 + 11493.8 + 2948.89 + 1120.74, 49)]

def table(head, rows, nums):
    h = "".join(f'<th class="{"n" if i in nums else ""}">{x}</th>' for i, x in enumerate(head))
    b = "".join("<tr>" + "".join(f'<td class="{"n" if i in nums else ""}">{x}</td>' for i, x in enumerate(r)) + "</tr>" for r in rows)
    return f"<table><tr>{h}</tr>{b}</table>"

# ---------- gráficos ----------
W, H = 520, 210
def chart_bars():
    m = dict(t=18, r=10, b=26, l=30); n = len(D); step = (W - m["l"] - m["r"]) / n; bw = step * 0.66
    ymax = 30; y = lambda v: H - m["b"] - (H - m["t"] - m["b"]) * v / ymax
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Conversaciones por día">']
    for t in range(0, ymax + 1, 10):
        s.append(f'<line x1="{m["l"]}" x2="{W-m["r"]}" y1="{y(t):.1f}" y2="{y(t):.1f}" class="grid"/><text x="{m["l"]-6}" y="{y(t)+4:.1f}" class="ax" text-anchor="end">{t}</text>')
    for k, r in enumerate(D):
        x = m["l"] + k * step + (step - bw) / 2; cls = "bar-a" if k < 4 else "bar-b"
        s.append(f'<rect x="{x:.1f}" y="{y(r[2]):.1f}" width="{bw:.1f}" height="{y(0)-y(r[2]):.1f}" rx="2" class="{cls}"/>')
        s.append(f'<text x="{x+bw/2:.1f}" y="{y(r[2])-4:.1f}" class="lbl" text-anchor="middle">{r[2]}</text>')
        s.append(f'<text x="{x+bw/2:.1f}" y="{H-8}" class="ax" text-anchor="middle">{r[0][:5]}</text>')
    cx = m["l"] + 4 * step
    s.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{m["t"]-6}" y2="{H-m["b"]}" class="ref" stroke-dasharray="4 3"/><text x="{cx+4:.1f}" y="{m["t"]}" class="ax">Ajuste 23/11</text>')
    return "".join(s) + "</svg>"

def chart_line():
    m = dict(t=18, r=10, b=26, l=52); n = len(D); step = (W - m["l"] - m["r"]) / n
    ymax = 2500; y = lambda v: H - m["b"] - (H - m["t"] - m["b"]) * v / ymax
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Costo por conversación por día">']
    for t in range(0, ymax + 1, 500):
        s.append(f'<line x1="{m["l"]}" x2="{W-m["r"]}" y1="{y(t):.1f}" y2="{y(t):.1f}" class="grid"/><text x="{m["l"]-6}" y="{y(t)+4:.1f}" class="ax" text-anchor="end">{money(t)}</text>')
    rv = ANT["costo"]
    s.append(f'<line x1="{m["l"]}" x2="{W-m["r"]}" y1="{y(rv):.1f}" y2="{y(rv):.1f}" class="refline"/><text x="{W-m["r"]}" y="{y(rv)+14:.1f}" class="ax" text-anchor="end">Campaña anterior {money(rv)}</text>')
    pts = [(m["l"] + k * step + step / 2, y(r[1] / r[2]), r) for k, r in enumerate(D)]
    s.append('<polyline fill="none" class="line" points="' + " ".join(f"{x:.1f},{yy:.1f}" for x, yy, _ in pts) + '"/>')
    for x, yy, r in pts:
        s.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="4" class="{"dot-bad" if r[1]/r[2] > rv else "dot"}"/><text x="{x:.1f}" y="{H-8}" class="ax" text-anchor="middle">{r[0][:5]}</text>')
    cx = m["l"] + 4 * step
    s.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{m["t"]-6}" y2="{H-m["b"]}" class="ref" stroke-dasharray="4 3"/><text x="{cx+4:.1f}" y="{m["t"]}" class="ax">Ajuste 23/11</text>')
    return "".join(s) + "</svg>"

# ---------- tablas ----------
t_et = table(["Etapa", "Fechas", "Inversión", "Conversaciones", "Costo por conv.", "CTR", "Gancho"],
             [(a, b, money(g), num(c), money(cc), pct(ct), pct(h, 1)) for a, b, g, c, cc, ct, h in et], {2, 3, 4, 5, 6})
def var(a, b, kind="pct"):
    if kind == "pts":
        d = b - a; return "≈ igual" if abs(d) < 0.2 else f"{d:+.1f} pts".replace(".", ",")
    return f"{round((b / a - 1) * 100):+d}%"
cr = lambda x: 100 * x["conv"] / x["clics"]; hk = lambda x: 100 * x["v3"] / x["imp"]
t_cmp = table(["Métrica", "Campaña anterior · 22/10 al 04/11", "Agenda 2027 · 20/11 al 03/12", "Variación"], [
    ("Inversión", money(ANT["gasto"]), money(T["gasto"]), var(ANT["gasto"], T["gasto"])),
    ("Conversaciones", num(ANT["conv"]), num(T["conv"]), var(ANT["conv"], T["conv"])),
    ("Costo por conversación", money(ANT["costo"]), money(T["costo"]), var(ANT["costo"], T["costo"])),
    ("CPM (costo por mil impresiones)", money(ANT["cpm"]), money(T["cpm"]), var(ANT["cpm"], T["cpm"])),
    ("CTR", pct(ANT["ctr"]), pct(T["ctr"]), var(ANT["ctr"], T["ctr"], "pts")),
    ("Clics que terminan en conversación", pct(cr(ANT), 1), pct(cr(T), 1), var(cr(ANT), cr(T), "pts")),
    ("Gancho (3 s)", pct(hk(ANT), 1), pct(hk(T), 1), var(hk(ANT), hk(T), "pts")),
    ("Personas alcanzadas", num(ANT["alcance"]), num(T["alcance"]), var(ANT["alcance"], T["alcance"])),
], {1, 2, 3})
t_an = table(["Anuncio", "Estado", "Inversión", "Conv.", "Costo por conv.", "CTR", "Conv. desde 24/11", "Costo desde 24/11"],
             [(n, e, money(g), num(c), money(g / c), pct(ct), num(c2) if g2 else "—", money(g2 / c2) if c2 else "—") for n, e, g, c, g2, c2, ct in ANUNCIOS], {2, 3, 4, 5, 6, 7})
t_ub = table(["Ubicación", "Inversión", "Conversaciones", "Costo por conversación"],
             [(u, money(g), num(c), money(g / c) if c else "—") for u, g, c in UBIC], {1, 2, 3})
t_pu = table(["Público", "Inversión", "Conversaciones", "Costo por conversación"],
             [(p, money(g), num(c), money(g / c)) for p, g, c in PUB], {1, 2, 3})

gan = ANUNCIOS[0]; dif = round((T["costo"] / ANT["costo"] - 1) * 100); cierre = et[3]

cover = f"""<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><title>Trebelno · Informe final</title><style>{CSS}</style></head><body>
<div class="cover-full">
  <div><p class="eyebrow">Trebelno Recepciones · Meta Ads · Parte 1</p>
  <p class="parte">01</p>
  <h1>Informe final<br>Agenda 2027</h1>
  <p class="big-lead">Resultados de la campaña de mensajes a WhatsApp del 20 de noviembre al 3 de diciembre de 2026: qué se invirtió, qué se logró, cómo se compara con la campaña anterior y qué aprendimos para la próxima.</p></div>
  <ul class="indice2"><li><b>Hoja 1</b>Resultados y evolución día a día</li><li><b>Hoja 2</b>Comparación con la campaña anterior</li><li><b>Hoja 3</b>Qué hicimos y lo que aprendimos</li><li><b>Hoja 4</b>Anuncios y ubicaciones</li><li><b>Hoja 5</b>Público, lo que sigue y lo que necesitamos del salón</li></ul>
  <div class="facts"><div><b>Período</b><span>20/11 al 03/12</span></div><div><b>Días</b><span>14</span></div><div><b>Zona</b><span>Burzaco · 16 km</span></div><div><b>Preparado por</b><span>JFL IT</span></div></div>
</div></body></html>"""

body = f"""<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><title>Trebelno · Informe final Agenda 2027</title><style>{CSS}</style></head><body>
<div class="page cover">
  <p class="eyebrow">Trebelno Recepciones · Meta Ads · Informe final</p>
  <h1>Agenda 2027: 14 días de campaña</h1>
  <p class="period">Del 20/11 al 03/12/2026 · Campaña de mensajes a WhatsApp · Zona Burzaco (16 km) · Datos del 03/12 a la noche</p>
  <p class="lead">En 14 días la campaña generó <b>{num(T['conv'])}</b> conversaciones por WhatsApp a <b>{money(T['costo'])}</b> cada una, con {money(T['gasto'])} invertidos. Cerró con su mejor tramo: del 01 al 03/12, <b>{num(cierre[3])} conversaciones a {money(cierre[4])}</b>, por debajo de la campaña anterior. El anuncio de precio congelado trajo <b>{round(100*gan[3]/T['conv'])}%</b> de las conversaciones.</p>
  <div class="kpis">
    <div class="kpi"><h3>Conversaciones</h3><div class="v">{num(T['conv'])}</div><p>Escribieron al WhatsApp desde un anuncio</p></div>
    <div class="kpi"><h3>Costo por conversación</h3><div class="v">{money(T['costo'])}</div><p>Últimos 3 días: {money(cierre[4])}</p></div>
    <div class="kpi"><h3>Inversión</h3><div class="v">{money(T['gasto'])}</div><p>Pesos argentinos</p></div>
    <div class="kpi"><h3>Personas alcanzadas</h3><div class="v">{num(T['alcance'])}</div><p>{pct(T['frec'], 1).replace('%','')} vistas por persona</p></div>
    <div class="kpi"><h3>CTR</h3><div class="v">{pct(T['ctr'])}</div><p>Clics sobre impresiones</p></div>
  </div>
  <section>
    <h2>Cómo evolucionó día a día</h2>
    <p class="sub">La línea punteada marca el ajuste del 23/11. El 03/12 incluye los datos hasta la noche.</p>
    <div class="charts">
      <div class="card"><h3>Conversaciones por día</h3>{chart_bars()}<div class="legend"><span><i class="sw" style="background:#d9c3c6"></i>Lanzamiento con 6 anuncios</span><span><i class="sw" style="background:#7a0f1c"></i>Después del ajuste</span></div></div>
      <div class="card"><h3>Costo por conversación por día</h3>{chart_line()}<div class="legend"><span><i class="sw" style="background:#c4161c"></i>Por encima de la campaña anterior</span></div></div>
    </div>
  </section>
  <section>
    <h2>Resultado de cada etapa</h2>
    <p class="sub">Gancho: porcentaje de personas que vieron al menos 3 segundos del video.</p>
    {t_et}
  </section>
</div>

<div class="page">
  <section>
    <h2>Comparación con la campaña anterior</h2>
    <p class="sub">Campaña anterior: "{ANT['nombre']}". Comparamos el mismo tramo: los primeros 14 días de cada una (la anterior invirtió el 99% de su presupuesto en esos días).</p>
    {t_cmp}
    <div class="findings" style="margin-top:4mm;grid-template-columns:repeat(3,1fr)">
      <div class="find"><h3>Los anuncios convierten igual o mejor</h3><p>De cada 100 clics, <b>{round(cr(T))}</b> terminan en una conversación (antes, {round(cr(ANT))}). El gancho y el CTR también quedaron parejos. La gente responde a la oferta igual que en octubre.</p></div>
      <div class="find"><h3>Lo que cambió es el precio de mostrar</h3><p>Meta cobró <b>{var(ANT['cpm'], T['cpm'])}</b> más por cada mil impresiones que en octubre. Esa es la razón principal de que la conversación saliera {dif}% más cara: diciembre es temporada alta de anunciantes.</p></div>
      <div class="find"><h3>Menos inversión, menos alcance</h3><p>Esta campaña invirtió {abs(round((T['gasto']/ANT['gasto']-1)*100))}% menos y llegó a {num(T['alcance'])} personas. Con el CPM más alto, la misma plata compra menos impresiones: por eso la próxima campaña sube el presupuesto y achica la zona.</p></div>
    </div>
  </section>
</div>

<div class="page">
  <section>
    <h2>Qué hicimos</h2>
    <p class="sub">Los cambios en la campaña, en orden.</p>
    <ul class="timeline">
      <li><span class="date">19/11</span><div><h3>Preparación</h3><p>Subimos los 5 videos nuevos, armamos los textos de cada anuncio y un mensaje automático de WhatsApp que pide fecha y cantidad de invitados.</p></div></li>
      <li><span class="date">20/11</span><div><h3>Lanzamiento</h3><p>Dos grupos para el mismo público: uno con la oferta económica (cuotas, precio congelado, todo incluido y testimonios) con ARS 13.000 por día, y otro con dos ideas nuevas (visita al salón y empatía) con ARS 7.000 por día. Sumamos como control el anuncio ganador de la campaña anterior.</p></div></li>
      <li><span class="date">23/11</span><div><h3>Ajuste <span class="tag">Optimización</span></h3><p>Pausamos las dos ideas nuevas porque cada conversación costaba cerca del doble. Pasamos ese presupuesto a la oferta económica (de ARS 13.000 a 16.000 por día) y sacamos los Estados de WhatsApp, Threads y Audience Network.</p></div></li>
      <li><span class="date">24/11 al 03/12</span><div><h3>Sin cambios</h3><p>Dejamos que Meta aprenda con la nueva configuración. Del 01 al 03/12 llegó el mejor tramo de la campaña.</p></div></li>
      <li><span class="date">04 al 08/12</span><div><h3>Mantenimiento</h3><p>El presupuesto baja a ARS 3.000 por día para que la campaña siga activa mientras grabamos el contenido de la próxima.</p></div></li>
    </ul>
  </section>
  <section>
    <h2>Lo que aprendimos</h2>
    <div class="findings">
      <div class="find"><h3>Vende la oferta, no la emoción</h3><p>«Precio congelado» trajo <b>{gan[3]}</b> de las {T['conv']} conversaciones a {money(gan[2]/gan[3])}. «Todo incluido» fue el de mejor CTR (<b>3,74%</b>). Visita y empatía costaron cerca del doble y se pausaron.</p></div>
      <div class="find"><h3>Prometer sin mostrar sale caro</h3><p>«Cuotas fijas» tuvo buen CTR (3,23%) pero cada conversación costó {money(ANUNCIOS[2][2]/ANUNCIOS[2][3])}: invitaba a hacer la cuenta sin dar un número. En la próxima campaña cada anuncio dice un número concreto.</p></div>
      <div class="find"><h3>Las mamás son el público</h3><p>Las mujeres de 35 a 54 años trajeron <b>{71+50}</b> conversaciones, más de la mitad. Los hombres escriben menos, pero a {money(PUB[6][1]/PUB[6][2])}: los padres también deciden.</p></div>
      <div class="find"><h3>Reels de Facebook, la mejor vidriera</h3><p>Se llevó un tercio de la inversión y trajo <b>91</b> conversaciones a {money(75431.82/91)}. Los Estados de WhatsApp costaron {money(18145.17/11)} por conversación y se sacaron.</p></div>
    </div>
  </section>
</div>

<div class="page">
  <section>
    <h2>Resultados por anuncio</h2>
    <p class="sub">Las dos últimas columnas muestran solo el período después del ajuste (24/11 al 03/12).</p>
    {t_an}
  </section>
  <section>
    <h2>Dónde se mostraron los anuncios</h2>
    <p class="sub">Los 14 días completos. Los Estados de WhatsApp se sacaron el 23/11.</p>
    {t_ub}
  </section>
</div>

<div class="page">
  <section>
    <h2>Quién escribe</h2>
    <p class="sub">Edad y género de quienes iniciaron una conversación.</p>
    {t_pu}
  </section>
  <section>
    <h2>Lo que sigue: Campaña 1</h2>
    <ol class="steps">
      <li><strong>Seis anuncios nuevos sobre el ángulo ganador</strong>, con Sebastián a cámara y los números reales de la propuesta: 80 invitados, todo incluido, desde $7.980.000, precio congelado y seña de $500.000.</li>
      <li><strong>Más presupuesto en menos zona:</strong> hasta ARS 36.000 por día (≈ USD 20) y Burzaco a 10 km, durante 15 días.</li>
      <li><strong>Renovación sin volver a grabar:</strong> cada anuncio tiene tres ganchos; el día 8 se reemplazan los más caros.</li>
      <li><strong>Medir ventas, no solo mensajes:</strong> etiquetas en WhatsApp para saber cuánto cuesta cada visita y cada seña.</li>
    </ol>
    <p class="sub" style="margin-top:2mm">El detalle completo está en la Parte 2 de este documento.</p>
  </section>
  <section>
    <h2>Lo que necesitamos del salón</h2>
    <div class="ask"><ul>
      <li>Cuántas de las {T['conv']} conversaciones dieron fecha y cantidad de invitados.</li>
      <li>Cuántas visitas al salón se agendaron y cuántas señas o reservas se cerraron desde el 20/11.</li>
      <li>Las 5 respuestas de la hoja «Antes de grabar: validar con Sebastián» (Parte 2).</li>
    </ul></div>
  </section>
  <section>
    <h2>Definiciones</h2>
    <dl>
      <dt>Conversación iniciada</dt><dd>Una persona que tocó el anuncio y le escribió al WhatsApp del salón. Meta la cuenta dentro de los 7 días posteriores al clic.</dd>
      <dt>Costo por conversación</dt><dd>Inversión dividida por conversaciones iniciadas.</dd>
      <dt>CTR</dt><dd>Porcentaje de clics sobre las veces que se mostró el anuncio.</dd>
      <dt>CPM</dt><dd>Lo que cobra Meta por cada mil veces que muestra un anuncio.</dd>
      <dt>Gancho</dt><dd>Reproducciones de al menos 3 segundos sobre impresiones.</dd>
      <dt>Fuente</dt><dd>Administrador de anuncios de Meta, datos del 03/12/2026 a la noche. Meta puede ajustar levemente las cifras de los últimos días.</dd>
    </dl>
  </section>
</div>
</body></html>"""

cover_c1 = f"""<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><title>Trebelno · Campaña 1</title><style>{CSS}</style></head><body>
<div class="cover-full">
  <div><p class="eyebrow">Trebelno Recepciones · Meta Ads · Parte 2</p>
  <p class="parte">02</p>
  <h1>Campaña 1<br>XV 2027</h1>
  <p class="big-lead">Seis anuncios sobre el ángulo ganador, con Sebastián a cámara y los números reales de la propuesta. 15 días, hasta ARS 36.000 por día, Burzaco a 10 km. Todo se graba en una sola jornada.</p></div>
  <ul class="indice2"><li><b>C1 · 00</b>Estrategia y pauta · para Jona y Sebastián</li><li><b>C1 · 01</b>Guiones y textos · para Sebastián y Javi</li><li><b>C1 · 02</b>Plan de grabación · para Javi</li><li><b>C1 · 03</b>Plan de edición · para Javi</li></ul>
  <div class="facts"><div><b>Duración</b><span>15 días</span></div><div><b>Presupuesto</b><span>ARS 36.000/día</span></div><div><b>Zona</b><span>Burzaco · 10 km</span></div><div><b>Anuncios</b><span>6 · 18 ganchos</span></div></div>
</div></body></html>"""

for n, h in [("caratula_informe", cover), ("informe_final", body), ("caratula_c1", cover_c1)]:
    (AQUI / f"{n}.html").write_text(h, encoding="utf-8"); print("ok", n)

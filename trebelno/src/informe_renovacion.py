# Informe de la renovación de creativos (10 al 17/12/2026) para Sebastián, en PDF A4.
# Datos de Meta leídos el 17/12/2026 (el 17/12 es parcial). Conjunto A 120254011213130418.
import re, pathlib
AQUI = pathlib.Path(__file__).parent
CSS = re.search(r'CSS = """(.*?)"""', (AQUI / "informe_pdf.py").read_text(encoding="utf-8"), re.S).group(1)
CSS += """
.win { display:grid; grid-template-columns: 1.15fr 1fr; gap: 5mm; align-items: stretch; margin-bottom: 5mm; }
.win .hero { background: var(--bordo); color: #fff; border-radius: 4px; padding: 5mm 5.5mm; }
.win .hero .eyebrow { color: #f1c9ce; }
.win .hero h2 { color: #fff; font-size: 19pt; line-height: 1.1; margin: 2mm 0 3mm; }
.win .hero p { margin: 0 0 2mm; color: #fbe9eb; font-size: 9.4pt; }
.win .hero b { color: #fff; }
.win .side { display:grid; grid-template-rows: 1fr 1fr; gap: 3mm; }
.win .side .kpi .v { font-size: 16pt; }
.ok { color: var(--ok); font-weight: 600; }
.pill { display:inline-block; font-size: 7pt; font-weight: 600; border-radius: 99px; padding: 0 2mm; }
.pill.on { background: #e3f0e8; color: var(--ok); } .pill.off { background: #f1e7e8; color: var(--muted); }
tr.hl td { background: var(--rosa); font-weight: 600; }
.note { font-size: 7.4pt; color: var(--muted); margin: 1.5mm 0 0; }
td .note { display:block; margin:0.5mm 0 0; white-space: nowrap; }
.page .kpis { margin-bottom: 5mm; } .page section { margin-bottom: 5mm; }
td.nm { white-space: nowrap; }
.findings .find p { font-size: 8.4pt; }
"""

def money(v): return "—" if v is None else "$" + f"{round(v):,}".replace(",", ".")
def num(v, d=0): return "—" if v is None else (f"{v:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", "."))
def pct(v, d=2): return "—" if v is None else f"{v:.{d}f}".replace(".", ",") + "%"

HOY = "17/12/2026"
REF = 987          # costo por conversación de Agenda 2027, 20/11 al 03/12 (informe final)
# ---------- conjunto A, por día ----------
DIA = [("10/12", 12907.91, 4), ("11/12", 23953.61, 17), ("12/12", 21856.48, 7), ("13/12", 29792.59, 9),
       ("14/12", 16861.12, 16), ("15/12", 17981.84, 15), ("16/12", 20570.81, 13), ("17/12", 13960.15, 6)]
CORTE = 4  # índice del 14/12
# ---------- etapas ----------
ET = [
 dict(n="Antes de la renovación", r="04 al 09/12", d="$3.000/día · «Precio congelado»", dias=6, g=18885.86, c=32, ctr=4.02, cpm=3628, alc=3861),
 dict(n="Prueba de los videos nuevos", r="10 al 13/12", d="$25.000/día · 7 anuncios", dias=4, g=88510.59, c=37, ctr=2.15, cpm=3397, alc=14975),
 dict(n="Después del corte", r="14 al 17/12*", d="$20.000/día · 3 anuncios", dias=4, g=69373.92, c=50, ctr=2.00, cpm=3931, alc=10679),
]
for e in ET: e["costo"] = e["g"] / e["c"]; e["xdia"] = e["c"] / e["dias"]
POST = ET[2]; PRUEBA = ET[1]; ANTES = ET[0]
# ---------- anuncios, 10 al 17/12 (y desde el corte) ----------
AN = [  # nombre, ángulo, conv, gasto, ctr, estado, conv_post, gasto_post
 ("Con $500.000 reservás tu fecha", "Seña baja", 31, 46814.00, 2.52, True, 18, 19962.40),
 ("Precio congelado", "Precio congelado", 41, 82567.56, 1.75, True, 27, 41157.26),
 ("Todo incluido", "Qué incluye", 11, 20238.67, 2.79, True, 5, 8157.60),
 ("Mamá + Sebastián", "Testimonio", 2, 3709.02, 3.14, False, None, None),
 ("Todo aumenta, tu fiesta no", "Inflación", 1, 2915.10, 0.91, False, None, None),
 ("Lo que dicen las madres", "Testimonio", 0, 1034.51, 4.89, False, None, None),
 ("¿Cuánto sale un 15 en 2027?", "Precio de entrada", 0, 605.65, 1.38, False, None, None),
]
TOT_G = sum(a[3] for a in AN); TOT_C = sum(a[2] for a in AN)
seña, ctrl = AN[0], AN[1]
seña_cp, ctrl_cp = seña[7] / seña[6], ctrl[7] / ctrl[6]
ahorro = round((1 - seña_cp / ctrl_cp) * 100)
baja = round((1 - POST["costo"] / PRUEBA["costo"]) * 100)
xvol = POST["xdia"] / ANTES["xdia"]

# ---------- gráficos ----------
W, H = 520, 175
def chart_bars():
    m = dict(t=22, r=10, b=26, l=28); n = len(DIA); step = (W - m["l"] - m["r"]) / n; bw = step * 0.62
    ymax = 20; y = lambda v: H - m["b"] - (H - m["t"] - m["b"]) * v / ymax
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Conversaciones por día">']
    for t in range(0, ymax + 1, 5):
        s.append(f'<line x1="{m["l"]}" x2="{W-m["r"]}" y1="{y(t):.1f}" y2="{y(t):.1f}" class="grid"/><text x="{m["l"]-6}" y="{y(t)+4:.1f}" class="ax" text-anchor="end">{t}</text>')
    for k, (f, g, c) in enumerate(DIA):
        x = m["l"] + k * step + (step - bw) / 2; cls = "bar-a" if k < CORTE else "bar-b"
        s.append(f'<rect x="{x:.1f}" y="{y(c):.1f}" width="{bw:.1f}" height="{y(0)-y(c):.1f}" rx="2" class="{cls}"/>')
        s.append(f'<text x="{x+bw/2:.1f}" y="{y(c)-4:.1f}" class="lbl" text-anchor="middle">{c}</text>')
        s.append(f'<text x="{x+bw/2:.1f}" y="{H-8}" class="ax" text-anchor="middle">{f}{"*" if k == len(DIA)-1 else ""}</text>')
    cx = m["l"] + CORTE * step
    s.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{m["t"]-8}" y2="{H-m["b"]}" class="ref" stroke-dasharray="4 3"/><text x="{cx+4:.1f}" y="{m["t"]-2}" class="ax">Corte 14/12</text>')
    return "".join(s) + "</svg>"

def chart_line():
    m = dict(t=22, r=10, b=26, l=50); n = len(DIA); step = (W - m["l"] - m["r"]) / n
    ymax = 3500; y = lambda v: H - m["b"] - (H - m["t"] - m["b"]) * v / ymax
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Costo por conversación por día">']
    for t in range(0, ymax + 1, 1000):
        s.append(f'<line x1="{m["l"]}" x2="{W-m["r"]}" y1="{y(t):.1f}" y2="{y(t):.1f}" class="grid"/><text x="{m["l"]-6}" y="{y(t)+4:.1f}" class="ax" text-anchor="end">{money(t)}</text>')
    s.append(f'<line x1="{m["l"]}" x2="{W-m["r"]}" y1="{y(REF):.1f}" y2="{y(REF):.1f}" class="refline"/><text x="{m["l"]+4}" y="{y(REF)+13:.1f}" class="ax">Agenda 2027 (20/11 al 03/12): {money(REF)}</text>')
    pts = [(m["l"] + k * step + step / 2, y(g / c), f, g / c) for k, (f, g, c) in enumerate(DIA)]
    s.append('<polyline fill="none" class="line" points="' + " ".join(f"{x:.1f},{yy:.1f}" for x, yy, _, _ in pts) + '"/>')
    for k, (x, yy, f, v) in enumerate(pts):
        s.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="4" class="{"dot" if k >= CORTE else "dot-bad"}"/><text x="{x:.1f}" y="{yy-8:.1f}" class="ax" text-anchor="middle">{money(v)}</text>')
        s.append(f'<text x="{x:.1f}" y="{H-8}" class="ax" text-anchor="middle">{f}{"*" if k == len(DIA)-1 else ""}</text>')
    cx = m["l"] + CORTE * step
    s.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{m["t"]-8}" y2="{H-m["b"]}" class="ref" stroke-dasharray="4 3"/><text x="{cx+4:.1f}" y="{m["t"]-2}" class="ax">Corte 14/12</text>')
    return "".join(s) + "</svg>"

def table(head, rows, nums, hl=()):
    th = "".join(f'<th class="{"n" if i in nums else ""}">{h}</th>' for i, h in enumerate(head))
    tr = "".join(f'<tr class="{"hl" if k in hl else ""}">' + "".join(f'<td class="{"n" if i in nums else ""}">{c}</td>' for i, c in enumerate(r)) + "</tr>" for k, r in enumerate(rows))
    return f'<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'

t_et = table(["Etapa", "Inversión", "Conv.", "Por día", "Costo por conv.", "CTR", "Alcance"],
             [(f'<b>{e["n"]}</b><span class="note">{e["r"]} · {e["d"]}</span>', money(e["g"]), num(e["c"]), num(e["xdia"], 1),
               money(e["costo"]), pct(e["ctr"]), num(e["alc"])) for e in ET], {1, 2, 3, 4, 5, 6}, hl=(2,))

def estado(on): return '<span class="pill on">Activo</span>' if on else '<span class="pill off">Pausado 14/12</span>'
t_an = table(["Anuncio · ángulo", "Conv.", "Inversión", "Costo por conv.", "Desde el corte", "CTR", "Estado"],
             [(f'<b>{a[0]}</b><span class="note">{a[1]}</span>', num(a[2]), money(a[3]), money(a[3] / a[2]) if a[2] else "—",
               (f'{money(a[7] / a[6])} <span class="note">({a[6]})</span>' if a[6] else "—"), pct(a[4]), estado(a[5])) for a in AN],
             {1, 2, 3, 4, 5}, hl=(0,))

HTML = f"""<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><title>Trebelno · Informe renovación de creativos</title><style>{CSS}</style></head><body>

<div class="page cover">
  <p class="eyebrow">Trebelno Recepciones · Meta Ads · Informe al {HOY}</p>
  <h1>Videos nuevos: cómo vamos<br>y cuál es el ángulo ganador</h1>
  <p class="period">Del 10 al 17 de diciembre de 2026 · Mensajes a WhatsApp · XV 2027 · Burzaco (9 km)</p>
  <p class="lead">Desde el corte del 14/12, con los 3 mejores anuncios y $20.000 por día, la campaña trae <b>{num(POST["xdia"], 1)} conversaciones por día</b> a <b>{money(POST["costo"])}</b> cada una: <span class="ok">{baja}% más barato</span> que en la prueba de los videos nuevos. El ángulo que mejor funciona es <b>la seña: «Con $500.000 reservás tu fecha»</b>.</p>
  <div class="kpis">
    <div class="kpi"><h3>Conversaciones</h3><div class="v">{POST["c"]}</div><p>Del 14 al 17/12 por WhatsApp</p></div>
    <div class="kpi"><h3>Costo por conversación</h3><div class="v">{money(POST["costo"])}</div><p>En la prueba: {money(PRUEBA["costo"])}</p></div>
    <div class="kpi"><h3>Por día</h3><div class="v">{num(POST["xdia"], 1)}</div><p>Con $3.000/día eran {num(ANTES["xdia"], 1)}</p></div>
    <div class="kpi"><h3>Inversión</h3><div class="v">{money(POST["g"])}</div><p>Del 14 al 17/12</p></div>
    <div class="kpi"><h3>Personas alcanzadas</h3><div class="v">{num(POST["alc"])}</div><p>Cada una lo vio 1,65 veces</p></div>
  </div>
  <section>
    <h2>Día a día desde que subimos los videos</h2>
    <p class="sub">En gris, la prueba con los 7 anuncios; en bordó, después del corte. * El 17/12 es parcial: los datos son de hoy.</p>
    <div class="charts">
      <div class="card"><h3>Conversaciones por día</h3>{chart_bars()}</div>
      <div class="card"><h3>Costo por conversación</h3>{chart_line()}</div>
    </div>
  </section>
  <section>
    <h2>Las tres etapas de diciembre</h2>
    <p class="sub">Mismo conjunto de anuncios y misma zona. Lo que cambió fue el presupuesto y la cantidad de videos.</p>
    {t_et}
    <p class="note">* El 17/12 está incompleto. Las conversaciones son las que Meta registra como «conversación iniciada» en WhatsApp.</p>
  </section>
</div>

<div class="page">
  <div class="win">
    <div class="hero">
      <p class="eyebrow">Ángulo ganador</p>
      <h2>«Con $500.000 reservás tu fecha»</h2>
      <p>Desde el corte, cada conversación de este video sale <b>{money(seña_cp)}</b>: <b>{ahorro}% menos</b> que «Precio congelado» ({money(ctrl_cp)}).</p>
      <p>Trajo {seña[6]} conversaciones con menos de la mitad de la inversión del anterior ganador. La seña baja le muestra a la familia que puede empezar hoy sin juntar toda la plata.</p>
    </div>
    <div class="side">
      <div class="kpi"><h3>«Precio congelado» sigue siendo el que más trae</h3><div class="v">{ctrl[2]} conversaciones</div><p>Meta le da la mayor parte de la inversión porque tiene más historia. Es caro pero constante.</p></div>
      <div class="kpi"><h3>El mensaje que funciona es la oferta</h3><div class="v">Precio + seña</div><p>Los 3 que quedaron hablan de plata: seña, precio congelado y qué incluye.</p></div>
    </div>
  </div>
  <section>
    <h2>Los 7 anuncios, del 10 al 17/12</h2>
    <p class="sub">«Desde el corte» es el costo por conversación del 14 al 17/12, con la cantidad de conversaciones entre paréntesis.</p>
    {t_an}
    <p class="note">El 14/12 dejamos prendidos los 3 anuncios con más conversaciones y pausamos el resto. El total del período es {money(TOT_G)} invertidos y {TOT_C} conversaciones.</p>
  </section>
  <section>
    <h2>Lo que aprendimos</h2>
    <div class="findings">
      <div class="find"><h3>Cortar funcionó</h3><p>Con 7 anuncios la conversación costaba {money(PRUEBA["costo"])}. Con los 3 mejores bajó a <b>{money(POST["costo"])}</b>, con menos presupuesto por día.</p></div>
      <div class="find"><h3>Más presupuesto, más conversaciones, pero más caras</h3><p>Con $3.000 por día salían a {money(ANTES["costo"])}, pero eran {num(ANTES["xdia"], 1)} por día. Hoy son <b>{num(POST["xdia"], 1)} por día</b> ({num(xvol, 1)} veces más). Meta primero llega a la gente más fácil; cada conversación extra cuesta más.</p></div>
      <div class="find"><h3>Los testimonios no se llegaron a probar</h3><p>«Lo que dicen las madres» y «Mamá + Sebastián» tuvieron buen CTR (4,89% y 3,14%), pero Meta casi no les dio circulación: menos de $4.000 cada uno. No perdieron: no tuvieron chance.</p></div>
      <div class="find"><h3>La gente todavía no se cansó</h3><p>Cada persona vio los anuncios <b>1,65 veces</b> en promedio desde el corte. Recién por encima de 3 empieza a cansarse y el costo sube, así que hay margen para seguir con estos videos.</p></div>
    </div>
  </section>
</div>

<div class="page">
  <section>
    <h2>Lo que sigue</h2>
    <ol class="steps">
      <li><strong>Darle más lugar a la seña.</strong> Sumar la segunda versión del video «Con $500.000 reservás tu fecha», que ya está editada y subida, para que ese ángulo reciba más inversión sin apagar «Precio congelado».</li>
      <li><strong>Sostener $20.000 por día hasta el 22/12</strong> y volver a mirar. Para el 24 y 25/12 y el 31/12 y 1/1 conviene bajar: la gente no consulta salones en esos días y Meta cobra más caro.</li>
      <li><strong>En enero, probar los testimonios por separado,</strong> con un presupuesto chico propio (alrededor de $4.000 por día), para que Meta tenga que mostrarlos.</li>
      <li><strong>Medir lo que importa:</strong> cuántas de estas conversaciones terminan en visita al salón y en seña. Eso nos dice si el costo por conversación de hoy conviene.</li>
    </ol>
  </section>
  <section>
    <div class="ask">
      <h2>Lo que necesitamos del salón</h2>
      <ul>
        <li><b>Cuántas de las {TOT_C} conversaciones del 10 al 17/12</b> se convirtieron en visita o en seña, aunque sea aproximado.</li>
        <li><b>Confirmar la oferta:</b> los videos dicen «a partir de 70 invitados» por $7.980.000. Si es desde 80, hay que corregirlo.</li>
        <li><b>Fechas de 2027 ya tomadas,</b> para no ofrecer en los anuncios fechas que no están disponibles.</li>
        <li><b>Si la seña de $500.000 y las cuotas mensuales</b> siguen así después de las fiestas, para planificar enero.</li>
      </ul>
    </div>
  </section>
  <section>
    <h2>Cómo leer este informe</h2>
    <dl>
      <dt>Conversación</dt><dd>Una persona que tocó el anuncio y le escribió al WhatsApp del salón.</dd>
      <dt>Costo por conversación</dt><dd>Lo invertido dividido por la cantidad de conversaciones.</dd>
      <dt>CTR</dt><dd>De cada 100 personas que ven el anuncio, cuántas lo tocan.</dd>
      <dt>Personas alcanzadas</dt><dd>Personas distintas que vieron al menos un anuncio. La frecuencia es cuántas veces, en promedio, lo vio cada una.</dd>
      <dt>Ángulo</dt><dd>La idea principal con la que el video convence: el precio, la seña, lo que incluye o lo que dicen otras familias.</dd>
      <dt>Fuente</dt><dd>Administrador de anuncios de Meta, cuenta de Trebelno, datos leídos el {HOY}. Preparado por JFL IT.</dd>
    </dl>
  </section>
</div>
</body></html>"""

(AQUI / "informe_renovacion.html").write_text(HTML, encoding="utf-8")
print("html ok")

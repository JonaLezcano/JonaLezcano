# Informe al 22/12/2026 para Sebastián: cómo viene la campaña desde el corte del 14/12 (datos hasta el 21/12, días completos).
# Datos de Meta leídos el 22/12/2026. Conjunto A 120254011213130418.
import re, pathlib
AQUI = pathlib.Path(__file__).parent
CSS = re.search(r'CSS = """(.*?)"""', (AQUI / "informe_pdf.py").read_text(encoding="utf-8"), re.S).group(1)
CSS += """
.win { display:grid; grid-template-columns: 1.15fr 1fr; gap: 5mm; align-items: stretch; margin-bottom: 5mm; }
.win .hero { background: var(--bordo); color: #fff; border-radius: 4px; padding: 5mm 5.5mm; }
.win .hero .eyebrow { color: #f1c9ce; }
.win .hero h2 { color: #fff; font-size: 17pt; line-height: 1.1; margin: 2mm 0 3mm; }
.win .hero p { margin: 0 0 2mm; color: #fbe9eb; font-size: 9.2pt; }
.win .hero b { color: #fff; }
.win .side { display:grid; grid-template-rows: 1fr 1fr; gap: 3mm; }
.win .side .kpi .v { font-size: 15pt; }
.ok { color: var(--ok); font-weight: 600; } .bad { color: #a3343f; font-weight: 600; }
.pill { display:inline-block; font-size: 7pt; font-weight: 600; border-radius: 99px; padding: 0 2mm; }
.pill.on { background: #e3f0e8; color: var(--ok); } .pill.off { background: #f1e7e8; color: var(--muted); }
tr.hl td { background: var(--rosa); font-weight: 600; }
.note { font-size: 7.4pt; color: var(--muted); margin: 1.5mm 0 0; }
td .note { display:block; margin:0.5mm 0 0; white-space: nowrap; }
.page .kpis { margin-bottom: 5mm; } .page section { margin-bottom: 5mm; }
.findings .find p { font-size: 8.4pt; }
"""

def money(v): return "—" if v is None else "$" + f"{round(v):,}".replace(",", ".")
def num(v, d=0): return "—" if v is None else (f"{v:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", "."))
def pct(v, d=2): return "—" if v is None else f"{v:.{d}f}".replace(".", ",") + "%"

HOY = "22/12/2026"
# ---------- conjunto A, por día (días completos) ----------
DIA = [("10/12", 12907.91, 4), ("11/12", 23953.61, 17), ("12/12", 21856.48, 7), ("13/12", 29792.59, 9),
       ("14/12", 16861.12, 16), ("15/12", 17981.84, 15), ("16/12", 20580.68, 13), ("17/12", 20088.67, 8),
       ("18/12", 19167.13, 14), ("19/12", 21173.17, 7), ("20/12", 20385.14, 15), ("21/12", 17468.99, 9)]
CORTE = 4
# ---------- etapas ----------
ET = [
 dict(n="Prueba de los videos nuevos", r="10 al 13/12", d="$25.000/día · 7 anuncios", dias=4, g=88510.59, c=37, ctr=2.15),
 dict(n="Primera semana del corte", r="14 al 17/12", d="$20.000/día · 3 anuncios", dias=4, g=75512.31, c=52, ctr=2.01),
 dict(n="Segunda semana del corte", r="18 al 21/12", d="$20.000/día · 3 anuncios", dias=4, g=78194.43, c=45, ctr=1.81),
]
for e in ET: e["costo"] = e["g"] / e["c"]; e["xdia"] = e["c"] / e["dias"]
PRUEBA, S1, S2 = ET
POST = dict(g=153706.74, c=97, dias=8, alc=21762, frec=1.86, ctr=1.89, cpm=3800)
POST["costo"] = POST["g"] / POST["c"]; POST["xdia"] = POST["c"] / POST["dias"]
TOT_G = sum(g for _, g, _ in DIA); TOT_C = sum(c for _, _, c in DIA)
sube = round((S2["costo"] / S1["costo"] - 1) * 100)
# ---------- anuncios: (nombre, ángulo, conv 14-17, gasto 14-17, conv 18-21, gasto 18-21, ctr 18-21, estado) ----------
AN = [
 ("Precio congelado", "Precio congelado", 29, 45007.63, 37, 60257.85, 1.67, "Sigue"),
 ("Con $500.000 reservás tu fecha", "Seña baja", 18, 21203.84, 3, 8550.60, 2.28, "Sigue (se renueva con videos nuevos)"),
 ("Todo incluido", "Qué incluye", 5, 9204.18, 5, 9385.98, 2.80, "Se pausa el 22/12"),
]

# ---------- gráficos ----------
W, H = 520, 175
def axis_x(s, m, step, k, f):
    s.append(f'<text x="{m["l"] + k * step + step / 2:.1f}" y="{H-8}" class="ax" text-anchor="middle">{f[:2]}</text>')
def corte(s, m, step):
    cx = m["l"] + CORTE * step
    s.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{m["t"]-8}" y2="{H-m["b"]}" class="ref" stroke-dasharray="4 3"/><text x="{cx+4:.1f}" y="{m["t"]-2}" class="ax">Corte 14/12</text>')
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
        axis_x(s, m, step, k, f)
    corte(s, m, step)
    return "".join(s) + "</svg>"
def chart_line():
    m = dict(t=22, r=10, b=26, l=50); n = len(DIA); step = (W - m["l"] - m["r"]) / n
    ymax = 3500; y = lambda v: H - m["b"] - (H - m["t"] - m["b"]) * v / ymax
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Costo por conversación por día">']
    for t in range(0, ymax + 1, 1000):
        s.append(f'<line x1="{m["l"]}" x2="{W-m["r"]}" y1="{y(t):.1f}" y2="{y(t):.1f}" class="grid"/><text x="{m["l"]-6}" y="{y(t)+4:.1f}" class="ax" text-anchor="end">{money(t)}</text>')
    pts = [(m["l"] + k * step + step / 2, y(g / c), g / c) for k, (f, g, c) in enumerate(DIA)]
    s.append('<polyline fill="none" class="line" points="' + " ".join(f"{x:.1f},{yy:.1f}" for x, yy, _ in pts) + '"/>')
    for k, (x, yy, v) in enumerate(pts):
        s.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="3.5" class="{"dot" if k >= CORTE else "dot-bad"}"/>')
        s.append(f'<text x="{x:.1f}" y="{yy-7:.1f}" class="ax" text-anchor="middle" style="font-size:7px">{num(v/1000,1)}k</text>')
        axis_x(s, m, step, k, DIA[k][0])
    corte(s, m, step)
    return "".join(s) + "</svg>"

def table(head, rows, nums, hl=()):
    th = "".join(f'<th class="{"n" if i in nums else ""}">{h}</th>' for i, h in enumerate(head))
    tr = "".join(f'<tr class="{"hl" if k in hl else ""}">' + "".join(f'<td class="{"n" if i in nums else ""}">{c}</td>' for i, c in enumerate(r)) + "</tr>" for k, r in enumerate(rows))
    return f'<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'

t_et = table(["Etapa", "Inversión", "Conv.", "Por día", "Costo por conv.", "CTR"],
             [(f'<b>{e["n"]}</b><span class="note">{e["r"]} · {e["d"]}</span>', money(e["g"]), num(e["c"]), num(e["xdia"], 1),
               money(e["costo"]), pct(e["ctr"])) for e in ET], {1, 2, 3, 4, 5}, hl=(2,))
t_an = table(["Anuncio · ángulo", "Conv. 14–17", "Costo 14–17", "Conv. 18–21", "Costo 18–21", "Inversión 18–21", "Qué hacemos"],
             [(f'<b>{a[0]}</b><span class="note">{a[1]}</span>', num(a[2]), money(a[3] / a[2]), num(a[4]), money(a[5] / a[4]), money(a[5]),
               f'<span class="note" style="white-space:normal">{a[7]}</span>') for a in AN], {1, 2, 3, 4, 5}, hl=(0,))
ctrl, sena, todo = AN

HTML = f"""<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><title>Trebelno · Informe al {HOY}</title><style>{CSS}</style></head><body>

<div class="page cover">
  <p class="eyebrow">Trebelno Recepciones · Meta Ads · Informe al {HOY}</p>
  <h1>Cómo viene la campaña<br>y qué cambia desde el 23/12</h1>
  <p class="period">Del 14 al 21 de diciembre de 2026 (días completos) · Mensajes a WhatsApp · XV 2027 · Burzaco (9 km)</p>
  <p class="lead">En los 8 días desde el corte, la campaña trajo <b>{POST["c"]} conversaciones</b> por WhatsApp, <b>{num(POST["xdia"], 1)} por día</b>, a <b>{money(POST["costo"])}</b> cada una. El volumen se sostiene, pero el costo empezó a subir: <span class="bad">{money(S1["costo"])} la primera semana y {money(S2["costo"])} la segunda (+{sube}%)</span>. Es la señal de que los videos se están gastando, y por eso mañana entran los nuevos videos de la seña.</p>
  <div class="kpis">
    <div class="kpi"><h3>Conversaciones</h3><div class="v">{POST["c"]}</div><p>Del 14 al 21/12</p></div>
    <div class="kpi"><h3>Costo por conversación</h3><div class="v">{money(POST["costo"])}</div><p>En la prueba: {money(PRUEBA["costo"])}</p></div>
    <div class="kpi"><h3>Por día</h3><div class="v">{num(POST["xdia"], 1)}</div><p>En la prueba: {num(PRUEBA["xdia"], 1)}</p></div>
    <div class="kpi"><h3>Inversión</h3><div class="v">{money(POST["g"])}</div><p>$20.000 por día</p></div>
    <div class="kpi"><h3>Personas alcanzadas</h3><div class="v">{num(POST["alc"])}</div><p>Cada una lo vio {num(POST["frec"], 2)} veces</p></div>
  </div>
  <section>
    <h2>Día a día desde que subimos los videos de diciembre</h2>
    <p class="sub">En gris, la prueba con los 7 anuncios (10 al 13/12); en bordó, desde el corte. Costo por conversación en miles de pesos.</p>
    <div class="charts">
      <div class="card"><h3>Conversaciones por día</h3>{chart_bars()}</div>
      <div class="card"><h3>Costo por conversación</h3>{chart_line()}</div>
    </div>
  </section>
  <section>
    <h2>Semana a semana</h2>
    <p class="sub">Mismo conjunto, mismo presupuesto y mismos 3 anuncios en las dos semanas del corte.</p>
    {t_et}
    <p class="note">Desde que subimos los videos (10 al 21/12): {money(TOT_G)} invertidos y {TOT_C} conversaciones, a {money(TOT_G / TOT_C)} cada una. Conversación = una persona que tocó el anuncio y escribió al WhatsApp del salón.</p>
  </section>
</div>

<div class="page">
  <div class="win">
    <div class="hero">
      <p class="eyebrow">Lo más importante de la semana</p>
      <h2>La seña sigue siendo el mensaje, pero su video se cansó</h2>
      <p>«Con $500.000 reservás tu fecha» fue el más barato la primera semana: <b>{money(sena[3] / sena[2])}</b> por conversación. La segunda, Meta le bajó la circulación y trajo solo {sena[4]} conversaciones a <b>{money(sena[5] / sena[4])}</b>.</p>
      <p>El ángulo funciona; lo que se gastó es ese video. Por eso grabamos dos nuevos con la seña, que salen mañana.</p>
    </div>
    <div class="side">
      <div class="kpi"><h3>«Precio congelado» sostiene la campaña</h3><div class="v">{ctrl[2] + ctrl[4]} conversaciones</div><p>Dos de cada tres conversaciones vienen de este video, a {money(ctrl[5] / ctrl[4])} en la última semana. Es caro pero muy estable.</p></div>
      <div class="kpi"><h3>«Todo incluido» queda afuera</h3><div class="v">{money((todo[3] + todo[5]) / (todo[2] + todo[4]))} por conv.</div><p>Es el más caro de los tres desde el corte. Su lugar lo toman los videos nuevos.</p></div>
    </div>
  </div>
  <section>
    <h2>Los 3 anuncios activos, semana a semana</h2>
    {t_an}
  </section>
  <section>
    <h2>Cómo queda la campaña desde el 23/12</h2>
    <ol class="steps">
      <li><strong>Ganadores ($12.000 por día):</strong> «Precio congelado» y «Con $500.000 reservás tu fecha». Se pausa «Todo incluido».</li>
      <li><strong>Videos nuevos de la seña ($8.000 por día, aparte):</strong> los dos que se grabaron esta semana y una segunda versión del video de la seña («¿Cuánto necesitás para reservar?»). Tienen presupuesto propio para que Meta los muestre sí o sí.</li>
      <li><strong>Fiestas:</strong> los ganadores bajan a $4.000 el 24 y 25/12 y el 31/12 y 1/1, días en que casi nadie consulta. Los videos nuevos siguen igual.</li>
      <li><strong>30/12, decisión:</strong> el video nuevo que traiga 5 conversaciones o más y salga más barato que «Precio congelado» pasa a los ganadores; el que gaste $6.000 sin traer ninguna se apaga antes.</li>
    </ol>
  </section>
  <section>
    <div class="ask">
      <h2>Lo que necesitamos del salón</h2>
      <ul>
        <li><b>De las {POST["c"]} conversaciones del 14 al 21/12,</b> cuántas pidieron visita o dejaron seña, aunque sea aproximado.</li>
        <li><b>Confirmar «a partir de 70 invitados» por $7.980.000.</b> Si es desde 80, lo corregimos en todos los anuncios.</li>
        <li><b>Fechas de 2027 ya tomadas,</b> para no ofrecer fechas que no están.</li>
      </ul>
    </div>
    <p class="note">Fuente: Administrador de anuncios de Meta, cuenta de Trebelno, datos leídos el {HOY}. Preparado por JFL IT.</p>
  </section>
</div>
</body></html>"""

(AQUI / "informe_22.html").write_text(HTML, encoding="utf-8")
print("html ok")

# Informe de campaña Agenda 2027 (20 al 30/11/2026) para el cliente, en PDF A4.
import json, pathlib
AQUI = pathlib.Path(__file__).parent
D = pathlib.Path("/tmp/claude-0/-home-user-JonaLezcano/d047b468-349e-5dcf-8771-432261b56e8a/scratchpad/informe")
load = lambda n: json.load(open(D / n, encoding="utf-8"))
diario, total, anuncios, ubic, publico, ref = (load("diario.json"), load("total.json")[0], load("anuncios.json"),
                                               load("ubicaciones.json"), load("publico.json"), load("referencia.json")[0])

def money(v): return "—" if v is None else "$" + f"{round(v):,}".replace(",", ".")
def num(v): return "—" if v is None else f"{round(v):,}".replace(",", ".")
def pct(v, d=2): return "—" if v is None else f"{v:.{d}f}".replace(".", ",") + "%"
def day(f): return f[8:10] + "/" + f[5:7]

# Etapas
etapas = [("Lanzamiento con 6 anuncios (20 al 23/11)", "2026-11-20", "2026-11-23"),
          ("Después del ajuste (24 al 26/11)", "2026-11-24", "2026-11-26"),
          ("Viernes a lunes (27 al 30/11)", "2026-11-27", "2026-11-30")]
per = []
for nom, a, b in etapas:
    rs = [r for r in diario if a <= r["fecha"] <= b]
    g = sum(r["gasto"] for r in rs); c = sum(r["conversaciones"] for r in rs); i = sum(r["impresiones"] for r in rs)
    per.append(dict(etapa=nom, gasto=g, conv=c, costo=round(g / c), ctr=100 * sum(r["clics"] for r in rs) / i,
                    gancho=100 * sum(r["reproducciones_3s"] for r in rs) / i))
dif = round((total["costo_conv"] / ref["costo_conv"] - 1) * 100)

# ---------- gráficos SVG ----------
W, H, CAMBIO = 520, 220, "2026-11-24"
def chart_bars():
    m = dict(t=20, r=10, b=26, l=30); n = len(diario); step = (W - m["l"] - m["r"]) / n; bw = step * 0.66
    ymax = 30; y = lambda v: H - m["b"] - (H - m["t"] - m["b"]) * v / ymax
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Conversaciones por día">']
    for t in range(0, ymax + 1, 10):
        s.append(f'<line x1="{m["l"]}" x2="{W-m["r"]}" y1="{y(t):.1f}" y2="{y(t):.1f}" class="grid"/><text x="{m["l"]-6}" y="{y(t)+4:.1f}" class="ax" text-anchor="end">{t}</text>')
    for k, r in enumerate(diario):
        x = m["l"] + k * step + (step - bw) / 2; cls = "bar-a" if r["fecha"] < CAMBIO else "bar-b"
        s.append(f'<rect x="{x:.1f}" y="{y(r["conversaciones"]):.1f}" width="{bw:.1f}" height="{y(0)-y(r["conversaciones"]):.1f}" rx="2" class="{cls}"/>')
        s.append(f'<text x="{x+bw/2:.1f}" y="{y(r["conversaciones"])-4:.1f}" class="lbl" text-anchor="middle">{r["conversaciones"]}</text>')
        s.append(f'<text x="{x+bw/2:.1f}" y="{H-8}" class="ax" text-anchor="middle">{day(r["fecha"])}</text>')
    cx = m["l"] + 4 * step
    s.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{m["t"]-6}" y2="{H-m["b"]}" class="ref" stroke-dasharray="4 3"/><text x="{cx+4:.1f}" y="{m["t"]}" class="ax">Ajuste 23/11</text>')
    return "".join(s) + "</svg>"

def chart_line():
    m = dict(t=20, r=10, b=26, l=52); n = len(diario); step = (W - m["l"] - m["r"]) / n
    ymax = 2500; y = lambda v: H - m["b"] - (H - m["t"] - m["b"]) * v / ymax
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Costo por conversación por día">']
    for t in range(0, ymax + 1, 500):
        s.append(f'<line x1="{m["l"]}" x2="{W-m["r"]}" y1="{y(t):.1f}" y2="{y(t):.1f}" class="grid"/><text x="{m["l"]-6}" y="{y(t)+4:.1f}" class="ax" text-anchor="end">{money(t)}</text>')
    rv = ref["costo_conv"]
    s.append(f'<line x1="{m["l"]}" x2="{W-m["r"]}" y1="{y(rv):.1f}" y2="{y(rv):.1f}" class="refline"/><text x="{W-m["r"]}" y="{y(rv)+14:.1f}" class="ax" text-anchor="end">Campaña anterior {money(rv)}</text>')
    pts = [(m["l"] + k * step + step / 2, y(r["costo_conv"]), r) for k, r in enumerate(diario)]
    s.append('<polyline fill="none" class="line" points="' + " ".join(f"{x:.1f},{yy:.1f}" for x, yy, _ in pts) + '"/>')
    for x, yy, r in pts:
        cls = "dot-bad" if r["costo_conv"] > rv else "dot"
        s.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="4" class="{cls}"/><text x="{x:.1f}" y="{H-8}" class="ax" text-anchor="middle">{day(r["fecha"])}</text>')
    cx = m["l"] + 4 * step
    s.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{m["t"]-6}" y2="{H-m["b"]}" class="ref" stroke-dasharray="4 3"/><text x="{cx+4:.1f}" y="{m["t"]}" class="ax">Ajuste 23/11</text>')
    return "".join(s) + "</svg>"

def table(head, rows, nums):
    th = "".join(f'<th class="{"n" if i in nums else ""}">{h}</th>' for i, h in enumerate(head))
    tr = "".join("<tr>" + "".join(f'<td class="{"n" if i in nums else ""}">{c}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'

t_per = table(["Etapa", "Inversión", "Conversaciones", "Costo por conversación", "CTR", "Gancho"],
              [(p["etapa"], money(p["gasto"]), num(p["conv"]), money(p["costo"]), pct(p["ctr"]), pct(p["gancho"], 1)) for p in per], {1, 2, 3, 4, 5})
ANT10 = dict(gasto=187339, conv=269, costo=696, cpm=2925, ctr=2.98, clics=1907, imp=64042, v3=12107, alcance=27536)
ANTT = dict(gasto=276563, conv=343, costo=806)
ANTNOV = dict(gasto=89224, conv=74, costo=1206)
NOW = dict(gasto=total["gasto"], conv=total["conversaciones"], costo=total["costo_conv"], cpm=4131, ctr=total["ctr"], clics=total["clics"], imp=total["impresiones"], v3=total["reproducciones_3s"], alcance=total["alcance"])
def var(a, b, kind="pct"):
    if kind == "pts":
        d = b - a; return ("≈ igual" if abs(d) < 0.2 else f"{d:+.1f} pts".replace(".", ","))
    d = round((b / a - 1) * 100); return f"{d:+d}%"
conv_rate = lambda x: 100 * x["conv"] / x["clics"]; hook = lambda x: 100 * x["v3"] / x["imp"]
cmp_rows = [
  ("Inversión", money(ANT10["gasto"]), money(NOW["gasto"]), var(ANT10["gasto"], NOW["gasto"])),
  ("Conversaciones", num(ANT10["conv"]), num(NOW["conv"]), var(ANT10["conv"], NOW["conv"])),
  ("Costo por conversación", money(ANT10["costo"]), money(NOW["costo"]), var(ANT10["costo"], NOW["costo"])),
  ("CPM (costo por mil impresiones)", money(ANT10["cpm"]), money(NOW["cpm"]), var(ANT10["cpm"], NOW["cpm"])),
  ("CTR", pct(ANT10["ctr"]), pct(NOW["ctr"]), var(ANT10["ctr"], NOW["ctr"], "pts")),
  ("Clics que terminan en conversación", pct(conv_rate(ANT10), 1), pct(conv_rate(NOW), 1), var(conv_rate(ANT10), conv_rate(NOW), "pts")),
  ("Gancho (3 s)", pct(hook(ANT10), 1), pct(hook(NOW), 1), var(hook(ANT10), hook(NOW), "pts")),
  ("Personas alcanzadas", num(ANT10["alcance"]), num(NOW["alcance"]), var(ANT10["alcance"], NOW["alcance"])),
]
t_cmp = table(["Métrica", "Campaña anterior · 22 al 31/10", "Agenda 2027 · 20 al 30/11", "Variación"], cmp_rows, {1, 2, 3})
vs_nov = round((NOW["costo"] / ANTNOV["costo"] - 1) * 100)
t_an = table(["Anuncio", "Estado", "Inversión total", "Conv.", "Costo por conv.", "Conv. desde 24/11", "Costo desde 24/11"],
             [(a["anuncio"], a["estado"], money(a["gasto"]), num(a["conversaciones"]), money(a["costo_conv"]), num(a["conversaciones_24_30"]), money(a["costo_24_30"])) for a in anuncios], {2, 3, 4, 5, 6})
t_ub = table(["Ubicación", "Inversión 20–23/11", "Costo por conv. 20–23/11", "Inversión 24–30/11", "Costo por conv. 24–30/11"],
             [(u["ubicacion"], money(u["gasto_20_23"]), money(u["costo_20_23"]), money(u["gasto_24_30"]), money(u["costo_24_30"])) for u in ubic], {1, 2, 3, 4})
t_pu = table(["Público", "Inversión", "Conversaciones", "Costo por conversación"],
             [(p["segmento"], money(p["gasto"]), num(p["conversaciones"]), money(p["costo_conv"])) for p in publico], {1, 2, 3})

gan = next(a for a in anuncios if a["anuncio"].startswith("Precio congelado"))
wa = next(u for u in ubic if u["ubicacion"] == "Estados de WhatsApp")
m3544 = next(p for p in publico if p["segmento"] == "Mujeres 35–44"); hom = next(p for p in publico if p["segmento"].startswith("Hombres"))

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600&display=swap');
@page { size: A4; margin: 14mm 14mm 16mm 14mm; }
:root { --ink:#231518; --ink2:#5b4a4d; --muted:#8c6f72; --line:#ead6d8; --bordo:#7a0f1c; --rojo:#c4161c; --rosa:#f8e6e8; --panel:#fdf8f8; --ok:#2f6b4f; }
* { box-sizing: border-box; }
body { margin:0; font-family: Inter, sans-serif; color: var(--ink); font-size: 9.3pt; line-height: 1.45; -webkit-print-color-adjust: exact; print-color-adjust: exact; background:#fff; }
.page { page-break-after: always; } .page:last-child { page-break-after: auto; }
.cover { border-top: 6px solid var(--bordo); padding-top: 8mm; }
.eyebrow { font-size: 7.4pt; letter-spacing: .16em; text-transform: uppercase; color: var(--muted); font-weight: 600; margin: 0; }
h1 { font-family: Fraunces, Georgia, serif; font-weight: 600; font-size: 28pt; line-height: 1.05; margin: 3mm 0 2mm; color: var(--bordo); }
.period { color: var(--ink2); margin: 0 0 5mm; }
.lead { font-size: 12pt; line-height: 1.45; max-width: 160mm; margin: 0 0 6mm; }
.lead b { color: var(--bordo); }
.bad { color: var(--rojo); font-weight: 600; }
.kpis { display: grid; grid-template-columns: repeat(5, 1fr); gap: 3mm; margin-bottom: 7mm; }
.kpi { background: var(--panel); border: 1px solid var(--line); border-radius: 4px; padding: 3.5mm; }
.kpi h3 { font-size: 7.2pt; font-weight: 600; color: var(--muted); margin: 0; letter-spacing: .04em; text-transform: uppercase; }
.kpi .v { font-family: Fraunces, Georgia, serif; font-size: 18pt; margin: 2mm 0 1mm; color: var(--ink); font-variant-numeric: tabular-nums; }
.kpi p { margin: 0; font-size: 7.6pt; color: var(--ink2); }
h2 { font-family: Fraunces, Georgia, serif; font-weight: 600; font-size: 14pt; color: var(--bordo); margin: 0 0 1mm; }
.sub { color: var(--ink2); margin: 0 0 3mm; font-size: 8.6pt; }
section { margin-bottom: 7mm; break-inside: avoid; }
.charts { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; }
.card { background: #fff; border: 1px solid var(--line); border-radius: 4px; padding: 3.5mm; }
.card h3 { font-size: 8.4pt; font-weight: 600; margin: 0 0 1.5mm; }
.legend { font-size: 7.4pt; color: var(--ink2); margin-top: 1mm; display: flex; gap: 4mm; }
.sw { display: inline-block; width: 8px; height: 8px; border-radius: 2px; margin-right: 4px; vertical-align: -1px; }
svg .grid { stroke: #f0e4e5; stroke-width: 1; } svg .ax { fill: #7d6a6d; font-size: 9px; font-family: Inter, sans-serif; }
svg .lbl { fill: var(--ink); font-size: 9px; font-family: Inter, sans-serif; font-weight: 600; }
svg .bar-a { fill: #d9c3c6; } svg .bar-b { fill: var(--bordo); } svg .ref { stroke: #b09a9d; stroke-width: 1; }
svg .refline { stroke: #cdb7ba; stroke-width: 2; } svg .line { stroke: var(--bordo); stroke-width: 2; }
svg .dot { fill: var(--bordo); stroke: #fff; stroke-width: 1.5; } svg .dot-bad { fill: var(--rojo); stroke: #fff; stroke-width: 1.5; }
table { width: 100%; border-collapse: collapse; font-size: 8.4pt; }
th { text-align: left; font-size: 7.2pt; font-weight: 600; color: var(--muted); text-transform: uppercase; letter-spacing: .04em; border-bottom: 1.5px solid var(--bordo); padding: 1.6mm 2mm; vertical-align: bottom; }
td { padding: 1.6mm 2mm; border-bottom: 1px solid var(--line); vertical-align: top; }
.n { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
.timeline { list-style: none; margin: 0; padding: 0; }
.timeline li { display: grid; grid-template-columns: 24mm 1fr; gap: 4mm; padding: 2.5mm 0; border-top: 1px solid var(--line); break-inside: avoid; }
.timeline li:first-child { border-top: 0; }
.date { font-weight: 600; color: var(--bordo); font-variant-numeric: tabular-nums; }
.timeline h3 { font-size: 9.4pt; margin: 0 0 1mm; } .timeline p { margin: 0; color: var(--ink2); }
.tag { font-size: 7pt; border: 1px solid var(--rojo); color: var(--rojo); border-radius: 99px; padding: 0 2mm; margin-left: 2mm; font-weight: 600; }
.findings { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm; }
.find { background: var(--panel); border-left: 3px solid var(--bordo); padding: 3mm 3.5mm; border-radius: 0 4px 4px 0; }
.find h3 { font-size: 9pt; margin: 0 0 1mm; } .find p { margin: 0; color: var(--ink2); } .find b { color: var(--ink); }
ol.steps { margin: 0; padding-left: 5mm; } ol.steps li { margin-bottom: 2.5mm; } ol.steps strong { color: var(--bordo); }
.cmpnote { display:grid; grid-template-columns: repeat(3,1fr); gap:3mm; margin-top:4mm; }
.cmpnote .kpi .v { font-size: 15pt; }
.ask { background: var(--rosa); border-radius: 4px; padding: 3.5mm 4mm; } .ask ul { margin: 0; padding-left: 5mm; } .ask li { margin-bottom: 1mm; }
dl { display: grid; grid-template-columns: 38mm 1fr; gap: 1.5mm 4mm; margin: 0; font-size: 8.2pt; } dt { font-weight: 600; } dd { margin: 0; color: var(--ink2); }
"""

html = f"""<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><title>Trebelno · Informe Agenda 2027</title><style>{CSS}</style></head><body>
<div class="page cover">
  <p class="eyebrow">Trebelno Recepciones · Meta Ads · Informe de campaña</p>
  <h1>Agenda 2027: primeros 10 días</h1>
  <p class="period">Del 20 al 30 de noviembre de 2026 · Campaña de mensajes a WhatsApp · Zona Burzaco (16 km)</p>
  <p class="lead">En 10 días la campaña generó <b>{num(total['conversaciones'])}</b> conversaciones por WhatsApp a <b>{money(total['costo_conv'])}</b> cada una, <span class="bad">{abs(dif)}% {'más caro' if dif > 0 else 'más barato'}</span> que el promedio de la campaña anterior ({money(ref['costo_conv'])} por conversación). La gente responde igual que en octubre; lo que subió es lo que cobra Meta por mostrar los anuncios. Los anuncios con la oferta económica siguen siendo los que mejor funcionan.</p>
  <div class="kpis">
    <div class="kpi"><h3>Conversaciones</h3><div class="v">{num(total['conversaciones'])}</div><p>Escribieron al WhatsApp desde un anuncio</p></div>
    <div class="kpi"><h3>Costo por conversación</h3><div class="v">{money(total['costo_conv'])}</div><p>Campaña anterior: {money(ref['costo_conv'])}</p></div>
    <div class="kpi"><h3>Inversión</h3><div class="v">{money(total['gasto'])}</div><p>Pesos argentinos</p></div>
    <div class="kpi"><h3>Personas alcanzadas</h3><div class="v">{num(total['alcance'])}</div><p>{str(round(total['frecuencia'],1)).replace('.',',')} vistas por persona</p></div>
    <div class="kpi"><h3>CTR</h3><div class="v">{pct(total['ctr'])}</div><p>Clics sobre impresiones</p></div>
  </div>
  <section>
    <h2>Cómo evolucionó día a día</h2>
    <p class="sub">La línea punteada marca el ajuste del 23/11. El 30/11 es un día parcial: incluye solo la mañana.</p>
    <div class="charts">
      <div class="card"><h3>Conversaciones por día</h3>{chart_bars()}
        <div class="legend"><span><i class="sw" style="background:#d9c3c6"></i>Lanzamiento con 6 anuncios</span><span><i class="sw" style="background:#7a0f1c"></i>Después del ajuste</span></div></div>
      <div class="card"><h3>Costo por conversación por día</h3>{chart_line()}
        <div class="legend"><span><i class="sw" style="background:#c4161c"></i>Por encima de la campaña anterior</span></div></div>
    </div>
  </section>
  <section>
    <h2>Resultado de cada etapa</h2>
    <p class="sub">Gancho: porcentaje de personas que vieron al menos 3 segundos del video.</p>
    {t_per}
  </section>
</div>

<div class="page">
  <section>
    <h2>Comparación con la campaña anterior</h2>
    <p class="sub">Campaña anterior: "XV WhatsApp · Mensajes · Oct 22". Comparamos el mismo tramo, los primeros 10 días de cada una.</p>
    {t_cmp}
    <div class="findings" style="margin-top:4mm;grid-template-columns:repeat(3,1fr)">
      <div class="find"><h3>Los anuncios convierten igual</h3><p>En las dos campañas, de cada 100 clics alrededor de <b>{round(conv_rate(NOW))}</b> terminan en una conversación, y el CTR es parecido. La gente responde a la oferta igual que en octubre.</p></div>
      <div class="find"><h3>Lo que cambió es el precio de mostrar los anuncios</h3><p>Meta cobra <b>{var(ANT10['cpm'], NOW['cpm'])}</b> más por cada mil impresiones que en octubre. Es la razón principal de la suba del costo por conversación; suele pasar a fin de año, cuando compiten más anunciantes.</p></div>
      <div class="find"><h3>La anterior también se encareció</h3><p>En su tramo final (noviembre) la campaña anterior pagó <b>{money(ANTNOV['costo'])}</b> por conversación. Hoy estamos en <b>{money(NOW['costo'])}</b>, un {abs(vs_nov)}% {'menos' if vs_nov < 0 else 'más'}. En total hizo {num(ANTT['conv'])} conversaciones a {money(ANTT['costo'])}.</p></div>
    </div>
  </section>
  <section>
    <h2>Qué hicimos</h2>
    <p class="sub">Los cambios en la campaña, en orden.</p>
    <ol class="timeline">
      <li><span class="date">19/11</span><div><h3>Preparación</h3><p>Subimos los 5 videos nuevos a la cuenta, armamos los textos de cada anuncio y un mensaje automático de WhatsApp que pide fecha y cantidad de invitados.</p></div></li>
      <li><span class="date">20/11</span><div><h3>Lanzamiento</h3><p>Dos grupos de anuncios para el mismo público. Uno con la oferta económica (cuotas, precio congelado, todo incluido y testimonios), con ARS 13.000 por día. El otro con dos ideas nuevas (visita al salón y empatía), con ARS 7.000 por día. Sumamos como control el anuncio que ganó la prueba de octubre.</p></div></li>
      <li><span class="date">23/11</span><div><h3>Ajuste <span class="tag">Optimización</span></h3><p>Pausamos las dos ideas nuevas porque cada conversación costaba cerca del doble. Pasamos ese presupuesto al grupo de la oferta económica (de ARS 13.000 a 16.000 por día). Sacamos los Estados de WhatsApp, Threads y Audience Network, que Meta había sumado solo y rendían poco, y dejamos los anuncios en Facebook e Instagram.</p></div></li>
      <li><span class="date">24 al 30/11</span><div><h3>Sin cambios</h3><p>Dejamos la campaña quieta para que Meta termine de aprender con la nueva configuración. Cada cambio grande reinicia ese aprendizaje.</p></div></li>
    </ol>
  </section>
</div>

<div class="page">
  <section>
    <h2>Lo que aprendimos</h2>
    <div class="findings">
      <div class="find"><h3>La oferta económica vende</h3><p>El anuncio de precio congelado y 24 cuotas fijas, ganador de la campaña anterior, generó <b>{num(gan['conversaciones'])}</b> de las {num(total['conversaciones'])} conversaciones. Sigue siendo la base de la campaña.</p></div>
      <div class="find"><h3>Los Estados de WhatsApp no rendían</h3><p>Entre el 20 y el 23/11 se llevaron <b>{money(wa['gasto_20_23'])}</b> a <b>{money(wa['costo_20_23'])}</b> por conversación. Desde el ajuste ese presupuesto va a Facebook e Instagram.</p></div>
      <div class="find"><h3>El ajuste bajó el costo, y el fin de semana lo subió</h3><p>Del 24 al 26/11 cada conversación costó <b>{money(per[1]['costo'])}</b>. Del 27 al 30/11 subió a <b>{money(per[2]['costo'])}</b>, con los mismos anuncios.</p></div>
      <div class="find"><h3>Escriben sobre todo mamás de 35 a 44 años</h3><p>Es el grupo que más conversaciones trajo: <b>{num(m3544['conversaciones'])}</b>. Los hombres escriben menos, pero a un costo menor: <b>{money(hom['costo_conv'])}</b> por conversación.</p></div>
    </div>
  </section>
  <section>
    <h2>Resultados por anuncio</h2>
    <p class="sub">Las dos últimas columnas muestran solo el período después del ajuste (24 al 30/11).</p>
    {t_an}
  </section>
  <section>
    <h2>Dónde se mostraron los anuncios</h2>
    <p class="sub">Antes y después de sacar los Estados de WhatsApp. "Otras" agrupa buscador, marketplace y video in-stream.</p>
    {t_ub}
  </section>
</div>

<div class="page">
  <section>
    <h2>Quién escribe</h2>
    <p class="sub">Edad y género de quienes iniciaron una conversación, del 20 al 30/11.</p>
    {t_pu}
  </section>
  <section>
    <h2>Próximos pasos</h2>
    <ol class="steps">
      <li><strong>Renovar los primeros segundos de los videos.</strong> Con el material que ya tenemos: la cara de una quinceañera o la oferta escrita ("hasta 24 cuotas fijas") desde el primer segundo. Es lo que más influye en que la gente se quede a ver el anuncio.</li>
      <li><strong>Concentrar el presupuesto en los anuncios que mejor funcionan</strong>: precio congelado, todo incluido y cuotas fijas. El de testimonios casi no recibe entrega y sale de la campaña.</li>
      <li><strong>Medir ventas, no solo mensajes.</strong> Con los datos del salón calculamos cuánto cuesta cada visita y cada seña, que es lo que de verdad importa.</li>
    </ol>
  </section>
  <section>
    <h2>Lo que necesitamos del salón</h2>
    <div class="ask"><ul>
      <li>Cuántas de estas conversaciones dieron fecha y cantidad de invitados.</li>
      <li>Cuántas visitas al salón se agendaron.</li>
      <li>Cuántas señas o reservas se cerraron desde el 20/11.</li>
      <li>Si es posible, marcar cada chat con una etiqueta en WhatsApp Business: Calificado, Visita, Presupuesto, Seña.</li>
    </ul></div>
  </section>
  <section>
    <h2>Definiciones</h2>
    <dl>
      <dt>Conversación iniciada</dt><dd>Una persona que tocó el anuncio y le escribió al WhatsApp del salón. Meta la cuenta dentro de los 7 días posteriores al clic.</dd>
      <dt>Costo por conversación</dt><dd>Inversión dividida por conversaciones iniciadas.</dd>
      <dt>CTR</dt><dd>Porcentaje de clics sobre las veces que se mostró el anuncio.</dd>
      <dt>Gancho</dt><dd>Reproducciones de al menos 3 segundos sobre impresiones. Mide si el inicio del video frena el scroll.</dd>
      <dt>Campaña anterior</dt><dd>"XV WhatsApp · Mensajes · Oct 22", la campaña del salón que empezó el 22/10 con el mismo objetivo y la misma zona.</dd>
      <dt>CPM</dt><dd>Lo que cobra Meta por cada mil veces que muestra un anuncio.</dd>
      <dt>Fuente</dt><dd>Administrador de anuncios de Meta, datos del 30/11 a la mañana. Meta puede ajustar levemente las cifras de los últimos días.</dd>
    </dl>
  </section>
</div>
</body></html>"""
(AQUI / "informe_10dias.html").write_text(html, encoding="utf-8")
print("ok")

# Informe completo de la renovación de creativos: del 10/12 (día 1 de los videos nuevos) al 19/12/2026.
# Datos de Meta leídos el 19/12/2026 (el 19/12 es parcial). Conjunto A 120254011213130418.
import re, pathlib
AQUI = pathlib.Path(__file__).parent
CSS = re.search(r'CSS = """(.*?)"""', (AQUI / "informe_pdf.py").read_text(encoding="utf-8"), re.S).group(1)
CSS += """
.page .kpis { margin-bottom: 5mm; } .page section { margin-bottom: 5mm; }
.kpis.k4 { grid-template-columns: repeat(4, 1fr); }
.ok { color: var(--ok); font-weight: 600; }
.note { font-size: 7.4pt; color: var(--muted); margin: 1.5mm 0 0; }
td .note { display:block; margin:0.5mm 0 0; white-space: nowrap; }
tr.hl td { background: var(--rosa); font-weight: 600; }
tr.part td { color: var(--muted); font-style: italic; }
.pill { display:inline-block; font-size: 7pt; font-weight: 600; border-radius: 99px; padding: 0 2mm; }
.pill.on { background: #e3f0e8; color: var(--ok); } .pill.off { background: #f1e7e8; color: var(--muted); }
.win { display:grid; grid-template-columns: 1.15fr 1fr; gap: 4mm; margin-bottom: 5mm; }
.win .hero { background: var(--bordo); color: #fff; border-radius: 4px; padding: 4.5mm 5mm; }
.win .hero .eyebrow { color: #f1c9ce; } .win .hero h2 { color:#fff; font-size: 17pt; line-height: 1.1; margin: 2mm 0 2.5mm; }
.win .hero p { margin: 0 0 2mm; color: #fbe9eb; font-size: 9pt; } .win .hero b { color: #fff; }
.findings .find p { font-size: 8.4pt; }
.barcell { display:flex; align-items:center; gap:2mm; } .barcell i { display:block; height: 7px; background: var(--bordo); border-radius: 2px; }
.two { display:grid; grid-template-columns: 1fr 1fr; gap: 4mm; }
"""

def money(v): return "—" if v is None else "$" + f"{round(v):,}".replace(",", ".")
def num(v, d=0): return "—" if v is None else f"{v:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def pct(v, d=2): return "—" if v is None else f"{v:.{d}f}".replace(".", ",") + "%"

HOY = "19/12/2026"
# ---------- conjunto A por día: fecha, presupuesto, gasto, impresiones, alcance, clics, conversaciones ----------
DIA = [
 ("10/12", 25000, 12907.91, 3044, 2371, 81, 4), ("11/12", 25000, 23953.61, 6700, 4971, 157, 17),
 ("12/12", 25000, 21856.48, 7289, 5582, 144, 7), ("13/12", 25000, 29792.59, 9020, 7393, 177, 9),
 ("14/12", 20000, 16861.12, 3992, 3078, 95, 16), ("15/12", 20000, 17981.84, 5117, 4199, 93, 15),
 ("16/12", 20000, 20580.68, 5205, 3880, 99, 13), ("17/12", 20000, 20088.67, 4934, 3851, 96, 8),
 ("18/12", 20000, 19125.19, 6072, 5135, 102, 14), ("19/12", 20000, 6595.74, 1011, 881, 12, 2),
]
CORTE = 4
T = dict(g=189743.83, c=105, imp=52384, alc=25276, frec=2.07, clics=1056, ctr=2.02, cpm=3622)
T["costo"] = T["g"] / T["c"]
def etapa(a, b):
    rs = DIA[a:b]; g = sum(r[2] for r in rs); c = sum(r[6] for r in rs); i = sum(r[3] for r in rs); k = sum(r[5] for r in rs)
    return dict(g=g, c=c, imp=i, clics=k, costo=g / c, ctr=100 * k / i, cpm=1000 * g / i, dias=b - a, xdia=c / (b - a))
PRUEBA, POST, POSTC = etapa(0, 4), etapa(4, 10), etapa(4, 9)   # POSTC = días completos 14 al 18/12
ANTES = dict(g=18885.86, c=32, costo=590.18, xdia=32 / 6, ctr=4.02, cpm=3628)
# ---------- referencias ----------
REF = [("XV WhatsApp · octubre", "Campaña anterior del salón", 272679.79, 341, 2.67, 2887, 2518),
       ("Agenda 2027 · 20/11 al 03/12", "14 días · 16 km · 6 anuncios", 230062.93, 233, 2.75, 3973, 1593),
       ("Renovación · 10 al 19/12", "10 días · 9 km · este informe", T["g"], T["c"], T["ctr"], T["cpm"], T["clics"])]
# ---------- anuncios: nombre, ángulo, estado, conv, gasto, ctr, impresiones, thruplay | desde el corte: conv, gasto, ctr ----------
AN = [
 ("Precio congelado", "Anuncio ganador de noviembre", True, 56, 106937.65, 1.71, 33183, 2023, 42, 65527.35, 1.60),
 ("Con $500.000 reservás tu fecha", "La seña", True, 32, 51174.25, 2.49, 12606, 870, 19, 24322.65, 2.56),
 ("Todo incluido", "Qué incluye", True, 13, 23367.65, 2.75, 4506, 354, 7, 11286.58, 3.08),
 ("Mamá + Sebastián", "Testimonio", False, 2, 3709.02, 3.14, 829, 71, None, None, None),
 ("Todo aumenta, tu fiesta no", "Inflación", False, 1, 2915.10, 0.91, 767, 30, None, None, None),
 ("Lo que dicen las madres", "Testimonio", False, 0, 1034.51, 4.89, 348, 22, None, None, None),
 ("¿Cuánto sale un 15 en 2027?", "Precio de entrada", False, 0, 605.65, 1.38, 145, 6, None, None, None),
]
ctrl, sena, inc = AN[0], AN[1], AN[2]
# ---------- ubicaciones ----------
UB = [("Reels de Facebook", 57015.64, 37, 17411), ("Reels de Instagram", 25973.96, 20, 6491),
      ("Feed de Instagram", 42684.78, 21, 9623), ("Feed de Facebook", 45627.95, 19, 15415),
      ("Historias de Instagram", 12711.93, 5, 2664), ("Historias de Facebook", 4895.81, 2, 622),
      ("Otras (video, búsqueda, Marketplace)", 833.76, 1, 158)]
GR = {"Reels": (UB[0], UB[1]), "Feed": (UB[2], UB[3]), "Historias": (UB[4], UB[5])}
gr = {k: (sum(x[1] for x in v), sum(x[2] for x in v)) for k, v in GR.items()}
# ---------- edad y género: (gasto, conv) mujeres / hombres ----------
ED = [("18 a 24", (7892.89, 4), (2196.33, 1)), ("25 a 34", (26887.73, 28), (5582.63, 6)), ("35 a 44", (47414.42, 16), (19096.40, 16)),
      ("45 a 54", (44565.60, 18), (14150.75, 10)), ("55 a 64", (10370.57, 3), (5387.48, 1)), ("65 o más", (4622.24, 1), (1101.32, 1))]
M = (sum(e[1][0] for e in ED), sum(e[1][1] for e in ED)); H = (sum(e[2][0] for e in ED), sum(e[2][1] for e in ED))

# ---------- gráficos ----------
W, Hh = 520, 175
def chart_bars():
    m = dict(t=22, r=10, b=26, l=28); n = len(DIA); step = (W - m["l"] - m["r"]) / n; bw = step * 0.62
    ymax = 20; y = lambda v: Hh - m["b"] - (Hh - m["t"] - m["b"]) * v / ymax
    s = [f'<svg viewBox="0 0 {W} {Hh}" width="100%" role="img" aria-label="Conversaciones por día">']
    for t in range(0, ymax + 1, 5):
        s.append(f'<line x1="{m["l"]}" x2="{W-m["r"]}" y1="{y(t):.1f}" y2="{y(t):.1f}" class="grid"/><text x="{m["l"]-6}" y="{y(t)+4:.1f}" class="ax" text-anchor="end">{t}</text>')
    for k, r in enumerate(DIA):
        c = r[6]; x = m["l"] + k * step + (step - bw) / 2; cls = "bar-a" if k < CORTE else "bar-b"
        s.append(f'<rect x="{x:.1f}" y="{y(c):.1f}" width="{bw:.1f}" height="{y(0)-y(c):.1f}" rx="2" class="{cls}" {"opacity=.45" if k == len(DIA)-1 else ""}/>')
        s.append(f'<text x="{x+bw/2:.1f}" y="{y(c)-4:.1f}" class="lbl" text-anchor="middle">{c}</text>')
        s.append(f'<text x="{x+bw/2:.1f}" y="{Hh-8}" class="ax" text-anchor="middle">{r[0]}{"*" if k == len(DIA)-1 else ""}</text>')
    cx = m["l"] + CORTE * step
    s.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{m["t"]-8}" y2="{Hh-m["b"]}" class="ref" stroke-dasharray="4 3"/><text x="{cx+4:.1f}" y="{m["t"]-2}" class="ax">Corte 14/12</text>')
    return "".join(s) + "</svg>"

def chart_line():
    m = dict(t=22, r=10, b=26, l=50); dd = DIA[:-1]; n = len(DIA); step = (W - m["l"] - m["r"]) / n
    ymax = 3500; y = lambda v: Hh - m["b"] - (Hh - m["t"] - m["b"]) * v / ymax
    s = [f'<svg viewBox="0 0 {W} {Hh}" width="100%" role="img" aria-label="Costo por conversación por día">']
    for t in range(0, ymax + 1, 1000):
        s.append(f'<line x1="{m["l"]}" x2="{W-m["r"]}" y1="{y(t):.1f}" y2="{y(t):.1f}" class="grid"/><text x="{m["l"]-6}" y="{y(t)+4:.1f}" class="ax" text-anchor="end">{money(t)}</text>')
    s.append(f'<line x1="{m["l"]}" x2="{W-m["r"]}" y1="{y(987):.1f}" y2="{y(987):.1f}" class="refline"/><text x="{m["l"]+4}" y="{y(987)+13:.1f}" class="ax">Agenda 2027: $987</text>')
    pts = [(m["l"] + k * step + step / 2, y(r[2] / r[6]), r) for k, r in enumerate(dd)]
    s.append('<polyline fill="none" class="line" points="' + " ".join(f"{x:.1f},{yy:.1f}" for x, yy, _ in pts) + '"/>')
    for k, (x, yy, r) in enumerate(pts):
        s.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="4" class="{"dot" if k >= CORTE else "dot-bad"}"/><text x="{x:.1f}" y="{yy-8:.1f}" class="ax" text-anchor="middle">{money(r[2]/r[6])}</text>')
    for k, r in enumerate(DIA):
        s.append(f'<text x="{m["l"] + k * step + step / 2:.1f}" y="{Hh-8}" class="ax" text-anchor="middle">{r[0]}{"*" if k == len(DIA)-1 else ""}</text>')
    cx = m["l"] + CORTE * step
    s.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{m["t"]-8}" y2="{Hh-m["b"]}" class="ref" stroke-dasharray="4 3"/><text x="{cx+4:.1f}" y="{m["t"]-2}" class="ax">Corte 14/12</text>')
    return "".join(s) + "</svg>"

def table(head, rows, nums, hl=(), part=()):
    th = "".join(f'<th class="{"n" if i in nums else ""}">{h}</th>' for i, h in enumerate(head))
    tr = "".join(f'<tr class="{"hl" if k in hl else ""} {"part" if k in part else ""}">' + "".join(f'<td class="{"n" if i in nums else ""}">{c}</td>' for i, c in enumerate(r)) + "</tr>" for k, r in enumerate(rows))
    return f'<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'

def bar(v, vmax, w=22):
    return f'<span class="barcell"><i style="width:{w * v / vmax:.1f}mm"></i></span>'

# ---------- tablas ----------
t_dia = table(["Día", "Presupuesto", "Inversión", "Impresiones", "Alcance", "Clics", "CTR", "CPM", "Conv.", "Costo por conv."],
    [(r[0] + ("*" if k == len(DIA) - 1 else ""), money(r[1]), money(r[2]), num(r[3]), num(r[4]), num(r[5]), pct(100 * r[5] / r[3]), money(1000 * r[2] / r[3]), num(r[6]), money(r[2] / r[6]))
     for k, r in enumerate(DIA)] + [("<b>Total</b>", "", f"<b>{money(T['g'])}</b>", f"<b>{num(T['imp'])}</b>", f"<b>{num(T['alc'])}</b>", f"<b>{num(T['clics'])}</b>", f"<b>{pct(T['ctr'])}</b>", f"<b>{money(T['cpm'])}</b>", f"<b>{T['c']}</b>", f"<b>{money(T['costo'])}</b>")],
    set(range(1, 10)), hl=(len(DIA),), part=(len(DIA) - 1,))

t_et = table(["Etapa", "Inversión", "Conv.", "Por día", "Costo por conv.", "CTR", "CPM"], [
    ("<b>Antes de la renovación</b><span class='note'>04 al 09/12 · $3.000/día · «Precio congelado»</span>", money(ANTES["g"]), ANTES["c"], num(ANTES["xdia"], 1), money(ANTES["costo"]), pct(ANTES["ctr"]), money(ANTES["cpm"])),
    ("<b>Prueba de los videos nuevos</b><span class='note'>10 al 13/12 · $25.000/día · 7 anuncios</span>", money(PRUEBA["g"]), PRUEBA["c"], num(PRUEBA["xdia"], 1), money(PRUEBA["costo"]), pct(PRUEBA["ctr"]), money(PRUEBA["cpm"])),
    ("<b>Después del corte</b><span class='note'>14 al 18/12 · $20.000/día · 3 anuncios · días completos</span>", money(POSTC["g"]), POSTC["c"], num(POSTC["xdia"], 1), money(POSTC["costo"]), pct(POSTC["ctr"]), money(POSTC["cpm"])),
], {1, 2, 3, 4, 5, 6}, hl=(2,))

def estado(on): return '<span class="pill on">Activo</span>' if on else '<span class="pill off">Pausado 14/12</span>'
t_an = table(["Anuncio · ángulo", "Conv.", "Inversión", "Costo por conv.", "Desde el corte", "CTR", "Vistos completos", "Estado"],
    [(f"<b>{a[0]}</b><span class='note'>{a[1]}</span>", a[3], money(a[4]), money(a[4] / a[3]) if a[3] else "—",
      (f"{money(a[9] / a[8])}<span class='note'>{a[8]} conv.</span>" if a[8] else "—"), pct(a[5]), pct(100 * a[7] / a[6], 1), estado(a[2])) for a in AN],
    {1, 2, 3, 4, 5, 6}, hl=(1,))

umax = max(u[1] for u in UB)
t_ub = table(["Ubicación", "Inversión", "", "Conv.", "Costo por conv."],
    [(u[0], money(u[1]), bar(u[1], umax), u[2], money(u[1] / u[2])) for u in UB], {1, 3, 4}, hl=(1,))
edmax = max(e[1][0] + e[2][0] for e in ED)
t_ed = table(["Edad", "Inversión", "", "Conv.", "Costo por conv.", "Mujeres", "Hombres"],
    [(e[0], money(e[1][0] + e[2][0]), bar(e[1][0] + e[2][0], edmax, 16), e[1][1] + e[2][1], money((e[1][0] + e[2][0]) / (e[1][1] + e[2][1])),
      f"{money(e[1][0] / e[1][1])}<span class='note'>{e[1][1]} conv.</span>", f"{money(e[2][0] / e[2][1])}<span class='note'>{e[2][1]} conv.</span>") for e in ED],
    {1, 3, 4, 5, 6}, hl=(1,))

cr = lambda r: 100 * r[3] / r[6]
t_ref = table(["Campaña", "Inversión", "Conv.", "Costo por conv.", "CPM", "CTR", "Clics que terminan en conversación"],
    [(f"<b>{r[0]}</b><span class='note'>{r[1]}</span>", money(r[2]), num(r[3]), money(r[2] / r[3]), money(r[5]), pct(r[4]), pct(cr(r), 1)) for r in REF],
    {1, 2, 3, 4, 5, 6}, hl=(2,))

baja = round((1 - POSTC["costo"] / PRUEBA["costo"]) * 100)
sena_post, ctrl_post = sena[9] / sena[8], ctrl[9] / ctrl[8]

HTML = f"""<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><title>Trebelno · Informe completo de la renovación</title><style>{CSS}</style></head><body>

<div class="page cover">
  <p class="eyebrow">Trebelno Recepciones · Meta Ads · Informe completo al {HOY}</p>
  <h1>Renovación de creativos:<br>del día 1 a hoy</h1>
  <p class="period">Del 10 al 19 de diciembre de 2026 · Mensajes a WhatsApp · XV 2027 · Burzaco (9 km) · 10 días (el 19/12 es parcial)</p>
  <p class="lead">En 10 días los videos nuevos trajeron <b>{T["c"]} conversaciones por WhatsApp</b> con {money(T["g"])} invertidos ({money(T["costo"])} cada una). La prueba con 7 anuncios salió cara; desde el corte del 14/12, con los 3 mejores, la conversación baja a <b>{money(POSTC["costo"])}</b> (<span class="ok">{baja}% menos</span>) y llegan <b>{num(POSTC["xdia"], 1)} por día</b>. El ángulo que mejor rinde es <b>la seña de $500.000</b>, aunque en los últimos dos días se frenó.</p>
  <div class="kpis">
    <div class="kpi"><h3>Conversaciones</h3><div class="v">{T["c"]}</div><p>10 al 19/12 por WhatsApp</p></div>
    <div class="kpi"><h3>Costo por conversación</h3><div class="v">{money(T["costo"])}</div><p>Desde el corte: {money(POSTC["costo"])}</p></div>
    <div class="kpi"><h3>Inversión</h3><div class="v">{money(T["g"])}</div><p>Pesos argentinos</p></div>
    <div class="kpi"><h3>Personas alcanzadas</h3><div class="v">{num(T["alc"])}</div><p>Cada una lo vio {num(T["frec"], 2)} veces</p></div>
    <div class="kpi"><h3>Por día desde el corte</h3><div class="v">{num(POSTC["xdia"], 1)}</div><p>Con $3.000/día eran {num(ANTES["xdia"], 1)}</p></div>
  </div>
  <section>
    <h2>Día a día</h2>
    <p class="sub">En gris, la prueba con los 7 anuncios; en bordó, después del corte. * El 19/12 es parcial (datos de hoy a la mañana) y no se dibuja en el costo.</p>
    <div class="charts">
      <div class="card"><h3>Conversaciones por día</h3>{chart_bars()}</div>
      <div class="card"><h3>Costo por conversación</h3>{chart_line()}</div>
    </div>
  </section>
  <section>
    <h2>Qué hicimos</h2>
    <ul class="timeline">
      <li><span class="date">04/12</span><div><h3>Presupuesto mínimo mientras se editaban los videos</h3><p>$3.000 por día con el anuncio «Precio congelado». Trajo 32 conversaciones a $590, pocas por día.</p></div></li>
      <li><span class="date">10/12</span><div><h3>Día 1: suben los 6 videos nuevos</h3><p>La versión A de cada carpeta del Drive, junto al anuncio ganador. Presupuesto a $25.000 por día para salir rápido del aprendizaje y zona de 10 a 9 km.</p></div></li>
      <li><span class="date">14/12</span><div><h3>Corte: quedan los 3 con más conversaciones</h3><p>Siguen «Precio congelado», «Con $500.000 reservás tu fecha» y «Todo incluido». Se pausan los otros 4 y el presupuesto baja a $20.000 por día.</p></div></li>
      <li><span class="date">17/12</span><div><h3>Informe parcial y guiones nuevos</h3><p>Se definió la seña como ángulo ganador y se escribieron dos guiones nuevos sobre ella, para grabar.</p></div></li>
    </ul>
  </section>
</div>

<div class="page">
  <section>
    <h2>Las tres etapas de diciembre</h2>
    <p class="sub">Mismo conjunto de anuncios y misma zona. Cambiaron el presupuesto y la cantidad de videos.</p>
    {t_et}
    <p class="note">El 19/12 queda afuera de esta comparación porque está incompleto. Con el 19/12, desde el corte van {POST["c"]} conversaciones a {money(POST["costo"])}.</p>
  </section>
  <section>
    <h2>Todos los días</h2>
    <p class="sub">CPM: lo que cobra Meta por mil impresiones. CTR: de cada 100 personas que ven el anuncio, cuántas lo tocan.</p>
    {t_dia}
    <p class="note">* El 19/12 es parcial. El presupuesto puede pasarse un poco algún día (el 13/12 se invirtieron $29.793): Meta compensa en la semana.</p>
  </section>
  <section>
    <div class="findings">
      <div class="find"><h3>El corte funcionó</h3><p>Con 7 anuncios la conversación costaba {money(PRUEBA["costo"])}. Con los 3 mejores bajó a <b>{money(POSTC["costo"])}</b> y llegan más por día ({num(POSTC["xdia"], 1)} contra {num(PRUEBA["xdia"], 1)}), con menos presupuesto.</p></div>
      <div class="find"><h3>Más presupuesto, conversaciones más caras</h3><p>Con $3.000 por día salían a {money(ANTES["costo"])}, pero eran {num(ANTES["xdia"], 1)} por día. Meta primero llega a la gente más fácil; cada conversación extra cuesta más. Hoy son {num(POSTC["xdia"] / ANTES["xdia"], 1)} veces más por día.</p></div>
    </div>
  </section>
</div>

<div class="page">
  <div class="win">
    <div class="hero">
      <p class="eyebrow">Ángulo ganador</p>
      <h2>La seña: «Con $500.000 reservás tu fecha»</h2>
      <p>Desde el corte, cada conversación de este video sale <b>{money(sena_post)}</b>, contra {money(ctrl_post)} de «Precio congelado» y {money(inc[9] / inc[8])} de «Todo incluido». En todo el período es el más barato de los que tuvieron inversión real.</p>
      <p>La gente lo toca más (CTR {pct(sena[10])}, contra {pct(ctrl[10])}) y lo mira un poco más (6,9% lo ve completo, contra 6,1%).</p>
    </div>
    <div class="find" style="border-radius:4px"><h3>Pero se está frenando</h3><p>Hasta el 17/12 llevaba 18 conversaciones a $1.109. El 18 y el 19/12 sumó una sola con $4.361 invertidos, mientras «Precio congelado» sumó 15. Meta le da solo el {round(100 * sena[9] / (ctrl[9] + sena[9] + inc[9]))}% del presupuesto.</p><p style="margin-top:2mm">Es la señal para sumar videos nuevos del mismo ángulo (la versión B ya editada y los dos guiones nuevos), no para cambiar de ángulo.</p></div>
  </div>
  <section>
    <h2>Los 7 anuncios, del 10 al 19/12</h2>
    <p class="sub">«Desde el corte» es del 14 al 19/12. «Vistos completos»: de cada 100 impresiones, cuántas vieron el video entero o 15 segundos.</p>
    {t_an}
    <p class="note">Los 4 pausados tuvieron muy poca inversión: Meta casi no los mostró y no se llegaron a probar del todo. Los testimonios tuvieron el mejor CTR (4,89% y 3,14%).</p>
  </section>
  <section>
    <h2>Lo que dicen los anuncios</h2>
    <div class="findings">
      <div class="find"><h3>Gana la oferta</h3><p>Los 3 que quedaron hablan de plata: el precio congelado, la seña y lo que incluye. Los videos de testimonio y de inflación no pudieron competir con el anuncio que ya tenía historia.</p></div>
      <div class="find"><h3>«Precio congelado» trae volumen</h3><p>Es el que más conversaciones junta ({ctrl[3]}) porque Meta le da la mayor parte del presupuesto. Es caro pero constante: hay que mantenerlo mientras los nuevos maduran.</p></div>
    </div>
  </section>
</div>

<div class="page">
  <h2 style="margin-bottom:3mm">Dónde y a quién</h2>
  <section>
    <h3 style="margin:0 0 1.5mm">Ubicaciones</h3>
    {t_ub}
    <p class="note">Por formato: Reels {money(gr["Reels"][0] / gr["Reels"][1])} por conversación ({gr["Reels"][1]} conv.) · Feed {money(gr["Feed"][0] / gr["Feed"][1])} ({gr["Feed"][1]}) · Historias {money(gr["Historias"][0] / gr["Historias"][1])} ({gr["Historias"][1]}).</p>
  </section>
  <section>
    <h3 style="margin:0 0 1.5mm">Edad y género</h3>
    {t_ed}
    <p class="note">Mujeres: {M[1]} conversaciones a {money(M[0] / M[1])}. Hombres: {H[1]} a {money(H[0] / H[1])}. Las personas sin género informado suman $475 y ninguna conversación.</p>
  </section>
  <section>
    <div class="findings">
      <div class="find"><h3>Los Reels rinden más</h3><p>Reels trae más de la mitad de las conversaciones a {money(gr["Reels"][0] / gr["Reels"][1])}; las Historias salen {money(gr["Historias"][0] / gr["Historias"][1])}. No conviene sacar ubicaciones: los próximos videos se piensan para Reels (vertical, gancho en el primer segundo, subtítulos).</p></div>
      <div class="find"><h3>La sorpresa: 25 a 34 años</h3><p>Es el grupo más barato: <b>34 conversaciones a {money((ED[1][1][0] + ED[1][2][0]) / 34)}</b>. Pueden ser mamás jóvenes, hermanas mayores o parejas. Las mamás de 35 a 54 escriben, pero salen caras. Conviene ver en el WhatsApp si esos chats de 25 a 34 son de XV.</p></div>
      <div class="find"><h3>Los papás también escriben</h3><p>Los hombres traen un tercio de las conversaciones y más baratas ({money(H[0] / H[1])} contra {money(M[0] / M[1])}). El mensaje de precio y seña también le habla al que paga.</p></div>
      <div class="find"><h3>Todavía no hay cansancio</h3><p>En 10 días, {num(T["alc"])} personas vieron los anuncios {num(T["frec"], 2)} veces en promedio. Recién por encima de 3 la gente se cansa y el costo sube.</p></div>
    </div>
  </section>
</div>

<div class="page">
  <section>
    <h2>Contra las campañas anteriores</h2>
    <p class="sub">Cada campaña completa con sus números finales. La renovación tiene 10 días y el 19/12 es parcial.</p>
    {t_ref}
    <div class="findings" style="margin-top:3mm">
      <div class="find"><h3>Lo que cambió: menos clics terminan en mensaje</h3><p>En octubre y noviembre, de cada 100 clics unas 14 personas escribían. Ahora escriben unas 10. Los videos nuevos dicen el precio ($7.980.000): mucha gente lo ve y no escribe. Puede que lleguen menos chats pero más decididos; eso solo lo puede confirmar el WhatsApp del salón.</p></div>
      <div class="find"><h3>Lo que no cambió: el precio de mostrar</h3><p>Meta cobra {money(T["cpm"])} por mil impresiones, parecido a noviembre ({money(3973)}). La diferencia de costo no viene de Meta: viene de cuánta gente escribe después de ver el anuncio.</p></div>
    </div>
  </section>
  <section>
    <h2>Lo que sigue</h2>
    <ol class="steps">
      <li><strong>Sumar la seña en videos nuevos.</strong> Subir ya la versión B de «Con $500.000 reservás tu fecha», que está editada en el Drive, y grabar los dos guiones nuevos (13 · respuesta a la pregunta y 14 · reservá hoy, pagala en más meses).</li>
      <li><strong>Fiestas: bajar el presupuesto el 24 y 25/12 y el 31/12 y 1/1.</strong> En esos días casi nadie consulta por salones. Proponemos $8.000 por día en esas fechas y volver a $20.000 el 26/12 y el 2/1.</li>
      <li><strong>Mantener «Precio congelado» y «Todo incluido»</strong> mientras los videos nuevos de la seña juntan historia.</li>
      <li><strong>Medir con el salón cuántos chats terminan en visita y en seña,</strong> y si los de 25 a 34 años son de XV. Con eso se decide si el costo de hoy conviene.</li>
    </ol>
  </section>
  <section>
    <div class="ask">
      <h2>Lo que necesitamos del salón</h2>
      <ul>
        <li><b>De las {T["c"]} conversaciones del 10 al 19/12:</b> cuántas dieron fecha e invitados, cuántas visitaron el salón y cuántas dejaron seña.</li>
        <li><b>Confirmar la oferta:</b> los videos dicen «a partir de 70 invitados» por $7.980.000. Si es desde 80, hay que corregirlo.</li>
        <li><b>Si las cuotas son fijas</b> y cuántas tiene una fiesta en noviembre de 2027 (para el guion 14).</li>
        <li><b>Fechas de 2027 ya tomadas</b> y si la seña de $500.000 sigue igual en enero.</li>
      </ul>
    </div>
  </section>
  <p class="note">Fuente: administrador de anuncios de Meta, cuenta de Trebelno, conjunto «A · Ángulo ganador (oferta) · Burzaco 9km · WhatsApp». Datos leídos el {HOY} a la mañana. Conversación = persona que tocó el anuncio y escribió al WhatsApp del salón. Preparado por JFL IT.</p>
</div>
</body></html>"""

(AQUI / "informe_completo.html").write_text(HTML, encoding="utf-8")
print("html ok", round(T["costo"]), round(POSTC["costo"]), POSTC["c"], round(POSTC["xdia"], 1), POST["c"], round(POST["costo"]))

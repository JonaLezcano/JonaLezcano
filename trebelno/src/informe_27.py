# Informe adelantado de mitad de tanda (el del 30/12), datos de Meta leídos el 27/12/2026 a las 22:43 ART.
# Conjuntos A 120254011213130418 y B 120254549767200418. El 27/12 es parcial.
import re, pathlib
AQUI = pathlib.Path(__file__).parent
prev = (AQUI / "informe_22.py").read_text(encoding="utf-8")
CSS = re.search(r'CSS = """(.*?)"""', (AQUI / "informe_pdf.py").read_text(encoding="utf-8"), re.S).group(1)
CSS += re.search(r'CSS \+= """(.*?)"""', prev, re.S).group(1)
exec(re.search(r'(def money.*?)\nHOY =', prev, re.S).group(1))
exec(re.search(r'(def table\(.*?)\nt_et', prev, re.S).group(1))

HOY = "27/12/2026"
DIA = [("14/12", 16861.12, 16), ("15/12", 17981.84, 15), ("16/12", 20580.68, 13), ("17/12", 20088.67, 8), ("18/12", 19167.13, 14),
       ("19/12", 21173.17, 7), ("20/12", 20385.14, 15), ("21/12", 17468.99, 9), ("22/12", 21929.80, 8),
       ("23/12", 9721.39 + 10417.22, 7), ("24/12", 4720.75 + 3733.81, 8), ("25/12", 6472.79 + 3537.08, 5),
       ("26/12", 11085.07 + 8846.44, 9), ("27/12", 9825.57 + 13151.20, 13)]
CORTE = 9
T = dict(g=81511.32, c=42, alc=9444, frec=2.02)
assert abs(sum(g for _, g, _ in DIA[CORTE:]) - T["g"]) < 1 and sum(c for *_, c in DIA[CORTE:]) == T["c"]
T["costo"] = T["g"] / T["c"]
ANT = 153706.74 / 97
A, B = dict(g=39685.75, c=20), dict(g=41825.57, c=22)
fies = DIA[10:12]; norm = [DIA[9]] + DIA[12:]
cf = sum(g for _, g, _ in fies) / sum(c for *_, c in fies); cn = sum(g for _, g, _ in norm) / sum(c for *_, c in norm)
sube = round((T["costo"] / ANT - 1) * 100)
# nombre, grupo, gasto, conv, ctr, estado
AN = [("¿De verdad con $500.000 reservo?", "Video nuevo", 5619.37, 6, 1.45, "Candidato a pasar a los ganadores"),
      ("Con $500.000 reservás tu fecha", "Ganadores", 5325.11, 4, 3.31, "Sigue"),
      ("Reservá hoy, pagala en más meses", "Video nuevo", 33903.83, 16, 2.23, "Sigue; viene bajando el costo"),
      ("Precio congelado", "Ganadores", 34360.64, 15, 1.99, "En observación"),
      ("¿Cuánto necesitás para reservar?", "Segunda versión del video de la seña", 2302.37, 0, 1.90, "Sigue hasta el 30/12 o hasta gastar $6.000")]
assert abs(sum(a[2] for a in AN) - T["g"]) < 1 and sum(a[3] for a in AN) + 1 == T["c"]
v13, v09, v14, ctl, v15 = AN
cc = lambda a: a[2] / a[3]

W, H = 520, 175
def chart(kind):
    m = dict(t=22, r=8, b=26, l=28 if kind == "c" else 50); n = len(DIA); step = (W - m["l"] - m["r"]) / n; bw = step * .62
    ymax, tick = (20, 5) if kind == "c" else (3500, 1000)
    y = lambda v: H - m["b"] - (H - m["t"] - m["b"]) * v / ymax
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="{"Conversaciones" if kind=="c" else "Costo por conversación"} por día">']
    for t in range(0, ymax + 1, tick):
        s.append(f'<line x1="{m["l"]}" x2="{W-m["r"]}" y1="{y(t):.1f}" y2="{y(t):.1f}" class="grid"/><text x="{m["l"]-6}" y="{y(t)+4:.1f}" class="ax" text-anchor="end">{t if kind=="c" else money(t)}</text>')
    X = [m["l"] + k * step + step / 2 for k in range(n)]
    if kind == "g":
        s.append('<polyline fill="none" class="line" points="' + " ".join(f"{X[k]:.1f},{y(g/c):.1f}" for k, (_, g, c) in enumerate(DIA)) + '"/>')
    for k, (f, g, c) in enumerate(DIA):
        if kind == "c":
            s.append(f'<rect x="{X[k]-bw/2:.1f}" y="{y(c):.1f}" width="{bw:.1f}" height="{y(0)-y(c):.1f}" rx="2" class="{"bar-a" if k < CORTE else "bar-b"}"/><text x="{X[k]:.1f}" y="{y(c)-4:.1f}" class="lbl" text-anchor="middle">{c}</text>')
        else:
            s.append(f'<circle cx="{X[k]:.1f}" cy="{y(g/c):.1f}" r="3.5" class="dot"/><text x="{X[k]:.1f}" y="{y(g/c)-7:.1f}" class="ax" text-anchor="middle" style="font-size:7px">{num(g/c/1000,1)}k</text>')
        s.append(f'<text x="{X[k]:.1f}" y="{H-8}" class="ax" text-anchor="middle">{f[:2]}</text>')
    cx = m["l"] + CORTE * step
    s.append(f'<line x1="{cx:.1f}" x2="{cx:.1f}" y1="{m["t"]-8}" y2="{H-m["b"]}" class="ref" stroke-dasharray="4 3"/><text x="{cx+4:.1f}" y="{m["t"]-8}" class="ax">Segunda tanda</text>')
    return "".join(s) + "</svg>"

t_et = table(["Período", "Inversión", "Conversaciones", "Costo por conv."], [
    ('<b>Tanda anterior</b><span class="note">14 al 21/12</span>', money(153706.74), 97, money(ANT)),
    ('<b>Segunda tanda, hasta ahora</b><span class="note">23 al 27/12</span>', money(T["g"]), T["c"], money(T["costo"])),
    ('Nochebuena y Navidad<span class="note">24 y 25/12</span>', money(sum(g for _, g, _ in fies)), sum(c for *_, c in fies), money(cf)),
    ('Los otros tres días<span class="note">23, 26 y 27/12</span>', money(sum(g for _, g, _ in norm)), sum(c for *_, c in norm), money(cn))], {1, 2, 3}, hl=(1,))
t_an = table(["Anuncio", "Inversión", "Conv.", "Costo por conv.", "CTR", "Lectura al 27/12"],
    [(f'<b>{a[0]}</b><span class="note">{a[1]}</span>', money(a[2]), a[3], money(cc(a)) if a[3] else "—", pct(a[4]), a[5]) for a in AN], {1, 2, 3, 4}, hl=(0,))

HTML = f"""<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><title>Trebelno · Informe al {HOY}</title><style>{CSS}</style></head><body>
<div class="page cover">
  <p class="eyebrow">Trebelno Recepciones · Meta Ads · Informe al {HOY}</p>
  <h1>Segunda tanda:<br>los primeros 5 días</h1>
  <p class="period">Del 23 al 27 de diciembre de 2026, día 5 de 14 · Mensajes a WhatsApp · XV 2027 · Burzaco (9 km)</p>
  <p class="lead">Entre los videos nuevos y los ganadores llegaron <b>{T["c"]} conversaciones</b> a <b>{money(T["costo"])}</b> cada una. Es <span class="bad">{sube}% más caro que la tanda anterior</span> ({money(ANT)}). La buena señal es el video nuevo <b>«¿De verdad con $500.000 reservo?»</b>: es el más barato de todos, a {money(cc(v13))}, aunque todavía con pocas conversaciones.</p>
  <div class="kpis">
    <div class="kpi"><h3>Conversaciones</h3><div class="v">{T["c"]}</div><p>{num(T["c"]/5,1)} por día</p></div>
    <div class="kpi"><h3>Costo por conversación</h3><div class="v">{money(T["costo"])}</div><p>Antes: {money(ANT)}</p></div>
    <div class="kpi"><h3>Inversión</h3><div class="v">{money(T["g"])}</div><p>Reducida el 24 y 25/12</p></div>
    <div class="kpi"><h3>Videos nuevos</h3><div class="v">{B["c"]} conv.</div><p>A {money(B["g"]/B["c"])} cada una</p></div>
    <div class="kpi"><h3>Ganadores</h3><div class="v">{A["c"]} conv.</div><p>A {money(A["g"]/A["c"])} cada una</p></div>
  </div>
  <section>
    <h2>Día a día</h2>
    <p class="sub">En gris, los días previos; en bordó, la segunda tanda. Costo en miles de pesos. El 27/12 está contado hasta las 22:43.</p>
    <div class="charts"><div class="card"><h3>Conversaciones por día</h3>{chart("c")}</div><div class="card"><h3>Costo por conversación</h3>{chart("g")}</div></div>
  </section>
  <section>
    <h2>Contra la tanda anterior</h2>
    {t_et}
    <p class="note">Las fiestas no explican la suba: el 24 y 25/12 se invirtió menos y cada conversación salió más barata que en los otros tres días. Alcance del 23 al 27/12: {num(T["alc"])} personas, que vieron los anuncios {num(T["frec"],1)} veces en promedio.</p>
  </section>
</div>
<div class="page">
  <div class="win">
    <div class="hero">
      <p class="eyebrow">Lo que mejor viene</p>
      <h2>La duda de la seña, dicha en voz alta</h2>
      <p>«¿De verdad con $500.000 reservo?» trajo <b>{v13[3]} conversaciones a {money(cc(v13))}</b>, menos de la mitad que «Precio congelado» en los mismos días.</p>
      <p>Lo tomamos como una señal fuerte, no como un resultado cerrado: recibió solo {money(v13[2])} de inversión. Falta ver si mantiene el costo cuando se muestre más.</p>
    </div>
    <div class="side">
      <div class="kpi"><h3>«Reservá hoy, pagala en más meses»</h3><div class="v">{v14[3]} conversaciones</div><p>El que más trajo. Arrancó en {money(16703.18/6)} (23 al 25/12) y bajó a {money(17200.65/10)} (26 y 27/12).</p></div>
      <div class="kpi"><h3>«Precio congelado» se encareció</h3><div class="v">{money(cc(ctl))} por conv.</div><p>Del 18 al 21/12 salía $1.629. Puede estar cansándose después de más de un mes al aire.</p></div>
    </div>
  </div>
  <section>
    <h2>Anuncio por anuncio</h2>
    <p class="sub">Del 23 al 27/12, del más barato al más caro.</p>
    {t_an}
    <p class="note">Suman 41. La conversación restante llegó por «Todo incluido», ya pausado: alguien que había visto el anuncio y escribió después.</p>
  </section>
  <section>
    <h2>Lo que sigue</h2>
    <ol class="steps">
      <li><strong>30/12, decisión:</strong> con dos días más de datos. Si «¿De verdad con $500.000 reservo?» se mantiene más barato que «Precio congelado», pasa a los ganadores para que reciba más inversión.</li>
      <li><strong>31/12 y 1/1:</strong> los ganadores bajan a $4.000 por día. El 2/1 vuelven a $12.000.</li>
      <li><strong>2 al 5/1:</strong> grabación y edición de los videos de la tercera tanda, partiendo de las dudas reales sobre la seña.</li>
      <li><strong>5/1, cierre:</strong> último día de la segunda tanda. El 6/1 va el informe final.</li>
    </ol>
  </section>
  <section><div class="ask">
    <h2>Lo que necesitamos del salón</h2>
    <ul>
      <li><b>Cuotas para 2028:</b> ¿son hasta 24 si los XV son en 2028? Lo dice un video que está al aire.</li>
      <li><b>Cambio de fecha:</b> ¿se puede cambiar dentro de los 30 días manteniendo el valor? ¿Los 30 días cuentan desde la reserva? También está al aire.</li>
      <li><b>Invitados y fechas:</b> si los $7.980.000 son desde 70 u 80 invitados, y qué fechas de 2027 ya están tomadas.</li>
      <li><b>Calidad de las consultas:</b> de las {T["c"]} conversaciones, cuántas pidieron visita o dejaron seña.</li>
    </ul></div>
    <p class="note">Conversación = una persona que tocó el anuncio y escribió al WhatsApp del salón. Fuente: Administrador de anuncios de Meta, datos leídos el {HOY}. Preparado por JFL IT.</p>
  </section>
</div></body></html>"""
(AQUI / "informe_27.html").write_text(HTML, encoding="utf-8")
print(T["costo"], ANT, sube, cf, cn, [round(cc(a)) for a in AN if a[3]], B["g"]/B["c"], A["g"]/A["c"])

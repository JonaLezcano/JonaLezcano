# Campaña 1 (15 días) · Trebelno · XV 2027 · seis anuncios sobre el ángulo ganador.
# Oferta: lo que Sebastián le pasó a Jona por WhatsApp el 24/11 + el PDF «Trebelno Eventos - Catering».
# [[VARIABLE]] = dato a confirmar con el salón · [VALIDAR] = frase que el salón tiene que aprobar.
# Fuente de cada plano: G = se graba en la jornada · A = archivo de fiestas reales y testimonios.

OFERTA = dict(
    invitados="80", precio="$7.980.000", sena="$500.000", saldo="$7.480.000",
    cuotas_desde="$400.000", cierre="10 días antes del evento", capacidad="140",
)

INCLUYE = [
    ("Catering de primer nivel", "4 menús a elección: tradicional, criollo, pastas o elaborado"),
    ("Barra de tragos", "en la recepción"),
    ("Bebidas libres", "toda la fiesta"),
    ("Salón completamente equipado", "con personal: maître, mozos, recepcionista, limpieza"),
    ("Ambientación", ""),
    ("Parque natural ambientado", ""),
    ("Técnica", "DJ, sonido, iluminación y pantallas"),
    ("Fotografía profesional", "cobertura completa"),
]
COMPARTEN = "Todos los menús incluyen recepción, mesa dulce, brindis con torta y fin de fiesta."
SEGURIDAD = "Grupo electrógeno de 50 KVA, estacionamiento privado, seguridad, asistencia médica y cámaras."

CTA = "Escribinos por WhatsApp con la fecha y la cantidad de invitados, y te cotizamos en el momento 👇"

ANUNCIOS = [
 dict(
  n="01", corto="cuanto-sale", angulo="La pregunta del ganador",
  titulo="¿Cuánto sale un 15 en 2027?",
  idea="Es el anuncio ganador hecho de nuevo: abre con la misma pregunta, pero ahora la responde Sebastián a cámara y con el número real. El ganador nunca dio el precio; este sí, y así llegan mensajes de gente que ya sabe cuánto sale.",
  donde="Pista con las luces encendidas", prop="Hoja A4 con «$7.980.000» escrito en fibrón grueso",
  ganchos=[
   ("A","«¿Cuánto sale un cumple de 15 en 2027? Te lo digo con números.»","¿Cuánto sale un 15 en 2027?","Sebastián en la pista, plano medio, sostiene la hoja dada vuelta"),
   ("B","«Si tu hija cumple 15 en 2027, guardá este video.»","¿Cumple 15 en 2027?","Mismo plano; señala a cámara en «tu hija»"),
   ("C","«Siete millones novecientos ochenta mil. Eso sale un 15 con todo incluido. Y no aumenta.»","$7.980.000 · todo incluido","Arranca con la hoja ya mostrando el número"),
  ],
  beats=[
   ("0–3 s","Pista · hoja dada vuelta","G","Gancho","¿CUÁNTO SALE UN 15 EN 2027?"),
   ("3–8 s","Da vuelta la hoja","G","«Desde siete millones novecientos ochenta mil, para 80 invitados, con todo incluido.»","DESDE $7.980.000 · 80 INVITADOS · TODO INCLUIDO"),
   ("8–14 s","Fiestas reales: pista, catering y barra (VO)","A","«Y el precio queda congelado el día que reservás. Lo que reservás hoy es lo que pagás.»","PRECIO CONGELADO"),
   ("14–20 s","Plano medio","G","«Reservás con quinientos mil y el resto lo pagás mes a mes, hasta diez días antes de la fiesta.»","SEÑA $500.000 · CUOTAS MENSUALES"),
   ("20–26 s","Primer plano, cierre","G","«Escribinos la fecha y cuántos invitados, y te cotizamos en el momento.»","ESCRIBINOS TU FECHA →"),
  ],
  ad=dict(principal="¿Cuánto sale un cumple de 15 en 2027? 🎉\n\nEn Trebelno, una fiesta para 80 invitados con todo incluido sale desde $7.980.000. Y cuando reservás, el precio final queda congelado: lo que reservás hoy es lo que pagás.\n\n💳 Seña de $500.000 y el resto en cuotas mensuales, hasta 10 días antes de la fiesta\n✅ Catering, barra de tragos, bebidas libres, DJ, luces, pantallas, ambientación y fotografía\n\n📍 Burzaco · hasta 140 invitados\n\n" + CTA,
          titulo="Tu 15 en 2027, desde $7.980.000", desc="Todo incluido · precio congelado",
          primera_b="¿Tu hija cumple 15 en 2027? Guardá esta info 👇"),
  nota="El número va escrito a mano en la hoja: se ve real y se lee sin sonido. Confirmar que «desde $7.980.000» vale para cualquier fecha de 2027 y no solo para abril y mayo [VALIDAR].",
 ),
 dict(
  n="02", corto="congelado", angulo="Precio congelado",
  titulo="Todo aumenta. Tu fiesta, no.",
  idea="La promesa central del ganador: lo que reservás hoy es lo que pagás. Con un objeto del salón (frapera con hielo) se entiende sin sonido en el primer segundo.",
  donde="Barra", prop="Frapera con hielo y una etiqueta de precio («$7.980.000») plastificada",
  ganchos=[
   ("A","«En 2027 todo va a costar más. Tu fiesta de 15, no.»","Todo aumenta. Tu fiesta, no.","Sebastián hunde la etiqueta en el hielo y levanta la vista a cámara"),
   ("B","«¿Te dijeron que el precio del salón se ajusta? Acá no.»","¿Se ajusta? Acá no.","Plano medio en la barra, niega con la cabeza"),
   ("C","«Lo que reservás hoy es lo que pagás. Te explico.»","Lo que reservás hoy es lo que pagás","Primer plano de la etiqueta en el hielo → Sebastián"),
  ],
  beats=[
   ("0–3 s","Etiqueta en la frapera","G","Gancho","TODO AUMENTA. TU FIESTA, NO."),
   ("3–9 s","Plano medio en la barra","G","«Cuando reservás en Trebelno, el valor final de tu fiesta queda congelado. No se ajusta.» [VALIDAR]","PRECIO FINAL CONGELADO"),
   ("9–15 s","Fiestas reales: salón armado y mesa dulce (VO)","A","«Ochenta invitados, todo incluido, desde siete millones novecientos ochenta mil.»","DESDE $7.980.000 · 80 INVITADOS"),
   ("15–21 s","Plano medio","G","«Dejás quinientos mil de seña y vas pagando mes a mes. Mientras todo sube, tu fiesta ya se está pagando.»","SEÑA $500.000 · MES A MES"),
   ("21–27 s","Primer plano, cierre","G","«Escribí CONGELAR con tu fecha y te pasamos el presupuesto.»","ESCRIBÍ «CONGELAR» →"),
  ],
  ad=dict(principal="Todo aumenta. Tu fiesta de 15, no 🧊\n\nEn Trebelno, el día que reservás el precio final queda congelado. Lo que reservás hoy es lo que pagás, aunque la fiesta sea a fin de 2027.\n\n✅ 80 invitados, todo incluido, desde $7.980.000\n💳 Seña de $500.000 y cuotas mensuales hasta 10 días antes del evento\n\n📍 Burzaco\n\nEscribinos «CONGELAR» con tu fecha y te pasamos el presupuesto 👇",
          titulo="Congelá el precio de tus XV", desc="Lo que reservás hoy es lo que pagás",
          primera_b="¿Te dijeron que el precio del salón se ajusta? En Trebelno, no 🧊"),
  nota="El título es el mismo del anuncio ganador: ya está probado. «No se ajusta» solo si el salón confirma que las cuotas tampoco tienen ajuste [VALIDAR].",
 ),
 dict(
  n="03", corto="sena", angulo="La seña",
  titulo="Con $500.000, la fecha es tuya",
  idea="Bajamos la barrera de entrada: en vez del total, el número para empezar. Un almanaque 2027 con un sábado marcado en rojo dice «tu fecha» sin palabras.",
  donde="Mesa armada del salón", prop="Almanaque 2027 grande (A2 impreso) y fibrón rojo",
  ganchos=[
   ("A","«Con quinientos mil, tu fecha de 2027 ya es tuya.»","Con $500.000 reservás tu fecha","Sebastián marca un sábado del almanaque con el fibrón rojo"),
   ("B","«¿Cuánto necesitás hoy para reservar los 15 de 2027? Menos de lo que pensás.»","¿Cuánto necesitás para reservar?","Plano medio, almanaque detrás"),
   ("C","«Los sábados de 2027 ya se están reservando.» [VALIDAR]","Los sábados 2027 se están reservando","Detalle del almanaque con fechas tachadas reales"),
  ],
  beats=[
   ("0–3 s","Marca el sábado en el almanaque","G","Gancho","CON $500.000 RESERVÁS TU FECHA"),
   ("3–9 s","Plano medio con el almanaque","G","«Dejás quinientos mil de seña y la fecha queda reservada, con el precio congelado.»","SEÑA $500.000 · PRECIO CONGELADO"),
   ("9–15 s","Fiestas reales: entrada y pista (VO)","A","«El resto lo pagás mes a mes, hasta diez días antes de la fiesta.»","EL RESTO, MES A MES"),
   ("15–21 s","Ráfaga de sectores (VO)","A","«Fiesta para ochenta invitados, todo incluido, desde siete millones novecientos ochenta mil.»","TODO INCLUIDO · DESDE $7.980.000"),
   ("21–27 s","Señala el almanaque, cierre","G","«Decime qué fecha querés y te digo si está libre.»","ESCRIBINOS TU FECHA →"),
  ],
  ad=dict(principal="Con $500.000 reservás la fecha de los 15 en 2027 📅\n\nDejás la seña, la fecha queda tuya y el precio final queda congelado. El resto lo pagás mes a mes, hasta 10 días antes de la fiesta.\n\n✅ 80 invitados, todo incluido, desde $7.980.000\n✅ Catering, barra de tragos, bebidas libres, DJ, luces, pantallas y fotografía\n\n📍 Burzaco · hasta 140 invitados\n\nEscribinos tu fecha y te decimos si está libre 👇",
          titulo="Reservá tus XV con $500.000", desc="Precio congelado · todo incluido",
          primera_b="¿Cuánto necesitás hoy para reservar los 15 de 2027? Menos de lo que pensás 👇"),
  nota="Las fechas tachadas del gancho C tienen que ser reales: Meta y la gente castigan la escasez inventada. Si no hay fechas tomadas para mostrar, el gancho C no se usa.",
 ),
 dict(
  n="04", corto="incluido", angulo="Todo incluido",
  titulo="Todo esto entra en el precio",
  idea="«Todo incluido» tuvo el mejor CTR de la campaña actual (3,74%). Ahora lo cuenta Sebastián caminando el salón, con los 8 servicios de la propuesta y un contador de 1/8 a 8/8.",
  donde="Recorrido: salón → barra → parque → cabina del DJ → pista", prop="Gimbal · salón armado con luces",
  ganchos=[
   ("A","«Fiesta de 15 todo incluido: te muestro qué entra en el precio.»","Todo esto entra en el precio","Sebastián entra al cuadro caminando y hace el gesto de «vení»"),
   ("B","«Ocho cosas que en Trebelno no pagás aparte.»","8 cosas que no pagás aparte","Levanta la mano y cuenta con los dedos"),
   ("C","Ráfaga de 8 planos de 0,3 s + «Todo esto, con precio congelado.»","Todo esto, precio congelado","Ráfaga: un plano por servicio, al ritmo de la música"),
  ],
  beats=[
   ("0–3 s","Walk & talk: entra al cuadro","G","Gancho","TODO ESTO ENTRA EN EL PRECIO"),
   ("3–8 s","Mesa armada + platos del archivo","G+A","«Uno: catering de primer nivel, con cuatro menús para elegir.»","1/8 CATERING · 4 MENÚS"),
   ("8–14 s","Barra → salón","G+A","«Dos y tres: barra de tragos y bebidas libres. Cuatro: el salón, completamente equipado.»","2/8 BARRA · 3/8 BEBIDAS · 4/8 SALÓN"),
   ("14–20 s","Parque → cabina del DJ","G+A","«Cinco y seis: la ambientación y nuestro parque natural. Siete: DJ, sonido, luces y pantallas.»","5/8 AMBIENTACIÓN · 6/8 PARQUE · 7/8 DJ Y LUCES"),
   ("20–24 s","Fotógrafo en una fiesta real","A","«Ocho: fotografía profesional.»","8/8 FOTOGRAFÍA"),
   ("24–30 s","Pista, a cámara","G","«Todo eso, para ochenta invitados, desde siete millones novecientos ochenta mil y con el precio congelado. Pedime el detalle por WhatsApp.»","DESDE $7.980.000 · PEDÍ EL DETALLE →"),
  ],
  ad=dict(principal="Todo esto entra en el precio de tu fiesta de 15 ✨\n\n✔️ Catering de primer nivel (4 menús a elección)\n✔️ Barra de tragos\n✔️ Bebidas libres\n✔️ Salón completamente equipado\n✔️ Ambientación\n✔️ Parque natural ambientado\n✔️ DJ, sonido, iluminación y pantallas\n✔️ Fotografía profesional\n\n80 invitados desde $7.980.000, con el precio congelado. Escribinos y te mandamos el detalle del paquete para tu fecha 👇\n\n📍 Burzaco",
          titulo="Todo incluido, precio congelado", desc="Pedí el detalle del paquete",
          primera_b="8 cosas que en Trebelno no pagás aparte 👇"),
  nota="Los 8 ítems son textuales de la propuesta. Lo que no esté armado en la jornada sale del archivo.",
 ),
 dict(
  n="05", corto="mamas", angulo="Lo que dicen las mamás",
  titulo="«[[FRASE MAMÁ]]»",
  idea="Una mamá real abre el anuncio y Sebastián cierra con la oferta del ganador. Suma la prueba social que falta en los otros cinco, sin salir del ángulo económico.",
  donde="Archivo + cierre en la pista", prop="Testimonios de madres del archivo",
  ganchos=[
   ("A","Frase textual de una mamá sobre la tranquilidad o el pago: «[[FRASE MAMÁ]]»","Frase de la mamá, resumida","Entrada de la quinceañera → corte seco a la mamá"),
   ("B","Otra mamá: «[[FRASE MAMÁ 2]]»","Frase de la mamá 2, resumida","Vals → mamá emocionada"),
   ("C","Sebastián: «Esto es lo que más nos dicen las mamás después de la fiesta.»","Lo que nos dicen las mamás","Sebastián en la pista → corte al testimonio"),
  ],
  beats=[
   ("0–3 s","Entrada de la quinceañera → mamá","A","Gancho","FRASE DE LA MAMÁ"),
   ("3–10 s","Testimonio de la mamá","A","[[FRASE MAMÁ 3]]","FRASE CLAVE EN PANTALLA"),
   ("10–16 s","Vals, velas, pista (VO del testimonio)","A","Continúa el testimonio","—"),
   ("16–22 s","Sebastián en la pista","G","«Tu fiesta de 15 en 2027: ochenta invitados, todo incluido, desde siete millones novecientos ochenta mil, con el precio congelado.»","DESDE $7.980.000 · PRECIO CONGELADO"),
   ("22–28 s","Primer plano, cierre","G","«Reservás con quinientos mil. Escribinos tu fecha.»","SEÑA $500.000 · ESCRIBINOS →"),
  ],
  ad=dict(principal="«[[FRASE MAMÁ]]» 💛\n\nAsí lo vivieron las familias en Trebelno. Si los 15 son en 2027: 80 invitados, todo incluido, desde $7.980.000 y con el precio final congelado.\n\n💳 Seña de $500.000 y el resto mes a mes\n\n📍 Burzaco\n\n" + CTA,
          titulo="Lo cuentan las mamás", desc="Todo incluido · precio congelado",
          primera_b="«[[FRASE MAMÁ 2]]» 💛"),
  nota="Solo frases textuales: en pantalla se pueden resumir, nunca inventar. Javi transcribe los testimonios y marca las 3 mejores frases de madres antes de la jornada. Confirmar que esas familias autorizaron el uso en publicidad paga.",
 ),
 dict(
  n="06", corto="cuenta", angulo="La cuenta con tu fecha",
  titulo="Hagamos la cuenta: tu 15, mes a mes",
  idea="El anuncio de cuotas de la campaña actual tuvo buen CTR pero salió caro: prometía sin mostrar. Acá Sebastián hace la cuenta real a mano, con un mes de ejemplo, y el que mira entiende que cuanto antes reserva, menos paga por mes.",
  donde="Mesa armada con luz cálida", prop="Block blanco grande y fibrón negro",
  ganchos=[
   ("A","«¿Cuánto pagás por mes si los 15 son en [[MES EJEMPLO]] de 2027? Hagamos la cuenta.»","¿Cuánto por mes? Hagamos la cuenta","Sebastián destapa el fibrón sobre el block"),
   ("B","«La cuenta que hacen todas las mamás antes de reservar.»","La cuenta de las mamás","Primer plano del block con el número"),
   ("C","«Cuanto antes reservás, menos pagás por mes. Te muestro.»","Cuanto antes, menos por mes","Sebastián da vuelta el block hacia cámara"),
  ],
  beats=[
   ("0–3 s","Destapa el fibrón","G","Gancho","¿CUÁNTO POR MES? HAGAMOS LA CUENTA"),
   ("3–9 s","Escribe en el block (cenital)","G","«Siete millones novecientos ochenta mil: ochenta invitados con todo incluido.»","$7.980.000 · TODO INCLUIDO"),
   ("9–15 s","Escribe la resta","G","«Menos quinientos mil de seña.»","− $500.000 DE SEÑA"),
   ("15–21 s","Escribe la división","G","«Te quedan [[N CUOTAS]] cuotas de [[CUOTA EJEMPLO]]. Y el precio no cambia.» [VALIDAR]","[[N CUOTAS]] CUOTAS DE [[CUOTA EJEMPLO]]"),
   ("21–27 s","A cámara, cierre","G","«Cuanto antes reservás, más meses tenés para pagarla. Escribime tu fecha y te hago tu cuenta.»","ESCRIBINOS TU FECHA →"),
  ],
  ad=dict(principal="¿Cuánto pagás por mes si los 15 son en [[MES EJEMPLO]] de 2027? 🧮\n\n$7.980.000 para 80 invitados, todo incluido\n− $500.000 de seña\n= [[N CUOTAS]] cuotas de [[CUOTA EJEMPLO]]\n\nY el precio final queda congelado. Cuanto antes reservás, más meses tenés para pagarla.\n\n📍 Burzaco\n\nEscribinos tu fecha y te hacemos tu cuenta 👇",
          titulo="Tu 15 en 2027, mes a mes", desc="Te hacemos la cuenta con tu fecha",
          primera_b="La cuenta que hacen todas las mamás antes de reservar los 15 🧮"),
  nota="Referencia, con una seña de $500.000 y saldo de $7.480.000: fiesta en septiembre 2027 → 8 cuotas de $935.000; en noviembre → 10 de $748.000; en diciembre → 11 de $680.000. No usamos «cuotas desde $400.000»: para llegar a ese valor hacen falta unos 19 meses (fiestas de mediados de 2028).",
 ),
]

VARIABLES = [
 ("FRASE MAMÁ / 2 / 3", "Frases textuales de madres del archivo (Javi las transcribe y marca)", "05"),
 ("MES EJEMPLO · N CUOTAS · CUOTA EJEMPLO", "Mes de ejemplo para la cuenta y su cuota real según el salón", "06"),
]

VALIDAR = [
 ("¿«Desde $7.980.000» vale para cualquier fecha de 2027?", "Sebastián lo pasó como ejemplo para abril y mayo de 2027. Si en otras fechas sale más, el anuncio dice «desde» y lo aclara el WhatsApp."),
 ("¿Las cuotas también quedan fijas?", "«Valor final congelado» cubre el total. Para decir «no se ajusta» (anuncio 02) tienen que quedar fijas también las cuotas."),
 ("¿Cuántas cuotas como máximo para una fiesta 2027?", "Se paga todo hasta 10 días antes del evento, así que una fiesta en noviembre 2027 tiene unas 10 cuotas. Los anuncios anteriores decían «hasta 24 cuotas fijas»: eso solo da para fiestas de fines de 2028. En esta campaña no lo usamos."),
 ("Mes de ejemplo para el anuncio 06", "Proponemos noviembre 2027: 10 cuotas de $748.000. Confirmar el valor exacto con el salón."),
 ("Fechas 2027 ya tomadas", "Solo para el gancho C del anuncio 03. Si no hay, ese gancho no se usa."),
]

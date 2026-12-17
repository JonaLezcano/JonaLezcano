# Renovación R1 · Trebelno · XV 2027 · dos guiones nuevos sobre el ángulo ganador: la seña de $500.000.
# Ganador por costo desde el corte del 14/12: «Con $500.000 reservás tu fecha» ($1.109 por conversación,
# 27% menos que «Precio congelado»). Mismo formato que C1 · 01 Guiones y textos.
# [[VARIABLE]] = dato a confirmar con el salón · [VALIDAR] = frase que el salón tiene que aprobar.
# Fuente de cada plano: G = se graba en la jornada · A = archivo de fiestas reales.

CTA = "Escribinos tu fecha y te decimos si está libre 👇"

ANUNCIOS = [
 dict(
  n="13", corto="pregunta", angulo="La seña · respuesta",
  titulo="¿De verdad con $500.000 reservo?",
  idea="El ángulo ganador contado como respuesta: Sebastián contesta a cámara la pregunta que más llega por WhatsApp desde que salió el video de la seña. El formato de respuesta a un comentario se ve como un Reel más, no como publicidad, y despeja la duda que frena el mensaje: «¿dónde está la trampa?».",
  donde="Barra o pista con luces", prop="Celular con el chat real (nombre y foto tapados). En la edición se suma el sticker de comentario con [[PREGUNTA REAL]]",
  ganchos=[
   ("A","«Me escribieron: ¿de verdad con quinientos mil ya reservo la fecha? Sí. Te explico cómo.»","«[[PREGUNTA REAL]]» (sticker de comentario)","Sebastián lee el celular y levanta la vista a cámara"),
   ("B","«La pregunta que más nos hacen por WhatsApp desde que dijimos que con quinientos mil reservás.»","La pregunta que más nos hacen","Plano medio; gira el celular hacia cámara"),
   ("C","«Sí, con quinientos mil. Y no, el precio no cambia después.» [VALIDAR]","Sí, con $500.000. Y el precio no cambia.","Primer plano; asiente antes de hablar"),
  ],
  beats=[
   ("0–3 s","Lee el celular → mira a cámara","G","Gancho","STICKER: «[[PREGUNTA REAL]]»"),
   ("3–9 s","Plano medio","G","«Sí. Dejás quinientos mil de seña y la fecha queda a tu nombre. Y ese día el precio final queda congelado.»","SEÑA $500.000 · FECHA RESERVADA · PRECIO CONGELADO"),
   ("9–15 s","Fiestas reales: entrada y pista (VO)","A","«¿Y el resto? En cuotas mensuales, hasta diez días antes de la fiesta.»","EL RESTO, MES A MES"),
   ("15–21 s","Ráfaga: catering, barra, DJ, fotógrafo (VO)","A","«Para [[INVITADOS]] invitados, con todo incluido: catering, barra, bebidas, DJ, luces y fotografía. Desde siete millones novecientos ochenta mil.»","TODO INCLUIDO · DESDE $7.980.000"),
   ("21–27 s","Primer plano, cierre","G","«¿Tenés otra pregunta? Escribime. Y pasame tu fecha, que te digo si está libre.»","ESCRIBINOS TU FECHA →"),
  ],
  ad=dict(principal="«¿De verdad con $500.000 ya reservo la fecha?» Sí 🙌\n\nDejás la seña, la fecha de los 15 queda a tu nombre y el precio final queda congelado. El resto lo pagás en cuotas mensuales, hasta 10 días antes de la fiesta.\n\n✅ [[INVITADOS]] invitados, todo incluido, desde $7.980.000\n✅ Catering, barra de tragos, bebidas libres, DJ, luces, pantallas y fotografía\n\n📍 Burzaco · hasta 140 invitados\n\n" + CTA,
          titulo="Sí: con $500.000 reservás tus XV", desc="Precio congelado · todo incluido",
          primera_b="La pregunta que más nos hacen por WhatsApp 👇"),
  nota="La pregunta tiene que ser real: se copia de un chat o de un comentario de la campaña, sin nombre ni foto. No se inventa. Si viene escrita distinto, Sebastián la lee tal cual y el sticker la muestra igual. El gancho C dice que el precio no cambia: solo va si las cuotas también son fijas [VALIDAR].",
 ),
 dict(
  n="14", corto="antes", angulo="La seña · cuanto antes",
  titulo="Reservá hoy, pagala en más meses",
  idea="La seña baja más el tiempo: quien reserva ahora tiene más meses para pagar y la cuota queda más baja. Con dos hojas y un fibrón, Sebastián muestra la misma fiesta reservada hoy y reservada en mayo. Le da a la seña un motivo para hacerlo ya, sin inventar escasez.",
  donde="Mesa armada con luz cálida", prop="Dos hojas A3 con los meses de 2027 en fila, tituladas «RESERVÁS HOY» y «RESERVÁS EN MAYO» · fibrón rojo grueso",
  ganchos=[
   ("A","«Misma fiesta de 15. Si la reservás hoy, la pagás en el doble de meses.»","Reservá hoy: el doble de meses para pagar","Sebastián apoya las dos hojas una al lado de la otra"),
   ("B","«¿Para qué reservar ahora si los 15 son en noviembre de 2027? Por esto.»","¿Para qué reservar ahora?","Plano medio; golpea con el dedo la hoja «HOY»"),
   ("C","«Esperar para reservar te deja cuotas más altas. Te lo muestro con números.»","Esperar te sale más caro por mes","Cenital: el fibrón tacha los meses perdidos en la hoja «MAYO»"),
  ],
  beats=[
   ("0–3 s","Apoya las dos hojas en la mesa","G","Gancho","EL DOBLE DE MESES PARA PAGAR"),
   ("3–9 s","Cenital: marca enero a octubre en «HOY»","G","«Si los 15 son en noviembre de 2027 y reservás hoy con quinientos mil, te quedan diez cuotas de [[CUOTA HOY]].» [VALIDAR]","HOY: $500.000 + 10 CUOTAS DE [[CUOTA HOY]]"),
   ("9–15 s","Cenital: marca junio a octubre en «MAYO»","G","«Si esperás a mayo, son cinco cuotas de [[CUOTA MAYO]]. Y con el precio que tenga en mayo.» [VALIDAR]","EN MAYO: 5 CUOTAS DE [[CUOTA MAYO]]"),
   ("15–21 s","Fiestas reales: pista y catering (VO)","A","«Reservando hoy, el precio queda congelado: [[INVITADOS]] invitados, todo incluido, desde siete millones novecientos ochenta mil.»","PRECIO CONGELADO · DESDE $7.980.000"),
   ("21–27 s","A cámara, cierre","G","«Pasame tu fecha y te hago la cuenta con tus meses.»","ESCRIBINOS TU FECHA →"),
  ],
  ad=dict(principal="Misma fiesta de 15, el doble de meses para pagarla 📅\n\nSi los 15 son en noviembre de 2027:\n✅ Reservás hoy con $500.000 → 10 cuotas de [[CUOTA HOY]], con el precio congelado\n⏳ Esperás a mayo → 5 cuotas de [[CUOTA MAYO]], con el precio de mayo\n\n[[INVITADOS]] invitados, todo incluido, desde $7.980.000: catering, barra de tragos, bebidas libres, DJ, luces, pantallas y fotografía.\n\n📍 Burzaco\n\nEscribinos tu fecha y te hacemos la cuenta con tus meses 👇",
          titulo="Reservá hoy, pagala en más meses", desc="Seña $500.000 · precio congelado",
          primera_b="¿Para qué reservar ahora si los 15 son en noviembre de 2027? 👇"),
  nota="Referencia (saldo $7.480.000, última cuota 10 días antes): reservando hoy, 10 cuotas de $748.000; en mayo, 5 de $1.496.000. Con montos solo si el salón confirma cuotas fijas [VALIDAR]; si no, se graba sin montos.",
 ),
]

VARIABLES = [
 ("INVITADOS", "Desde cuántos invitados vale $7.980.000. Los videos actuales dicen 70; la propuesta del 24/11 decía 80", "13 · 14"),
 ("PREGUNTA REAL", "Pregunta textual de un chat o comentario de la campaña, sin nombre", "13"),
 ("CUOTA HOY · CUOTA MAYO", "Cuota de una fiesta en noviembre 2027, reservando hoy y reservando en mayo", "14"),
]

VALIDAR = [
 ("¿Desde 70 o desde 80 invitados?", "Los videos que están al aire dicen 70 y el WhatsApp del 24/11 decía 80. Los dos guiones nuevos usan el número que confirme el salón."),
 ("¿Las cuotas quedan fijas?", "El gancho C del 13 y todo el 14 dicen que el precio no cambia después de reservar. Si las cuotas tienen ajuste, esas frases no van."),
 ("¿Cuántas cuotas para una fiesta en noviembre 2027?", "La cuenta del 14 supone que se paga hasta 10 días antes: 10 cuotas reservando hoy y 5 reservando en mayo."),
 ("¿El precio sube para quien reserva más tarde?", "El 14 dice «con el precio que tenga en mayo». Si no hay un aumento previsto, se saca esa frase y queda solo la diferencia de cuotas."),
]

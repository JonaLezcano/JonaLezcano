# Golpe y Fuga (nombre provisorio)

Juego de Roblox: robás locales, escapás de la policía y cobrás en la guarida.
Es un juego original inspirado en el ciclo de los juegos de robos (como ROB RUN).

## Probarlo (5 minutos)

1. Instalá [Roblox Studio](https://create.roblox.com/) (gratis, Windows o Mac) y entrá con tu cuenta.
2. Descargá `GolpeYFuga.rbxlx` y abrilo con doble clic.
3. Apretá **Play** (F5). Para probar de a varios: pestaña **Test** → iniciar un servidor con 2 jugadores.

## Cómo se juega

1. Acercate al círculo amarillo de un local y apretá **E** (en celular, tocá el botón).
2. Quedate cerca hasta que se llene la barra. Suena la alarma y sale la policía.
3. Cargando botín vas más lento. Podés volver a la **guarida** (verde) a cobrar o seguir robando.
4. Cada robo sin cobrar sube la racha (+25 % de botín) y las estrellas (más policías y más rápidos).
5. Si te atrapan, perdés la mochila.
6. En la guarida comprás zapatillas, mochila y ganzúa (3 niveles cada una).

## Stack

| Para qué | Herramienta | ¿Ya hace falta? |
|---|---|---|
| Editor, motor, servidores y publicación | Roblox Studio | Sí |
| Lenguaje | Luau | Sí |
| Guardado de progreso | DataStore de Roblox | Al publicar |
| Imágenes, música y efectos | Adobe Firefly ([prompts](docs/FIREFLY.md)) | Siguiente paso |
| Modelos 3D | Bloques (ahora); después Creator Store o Blender | Más adelante |
| Código fuente y versiones | GitHub + [Rojo](https://rojo.space/) | Para iterar |

No necesitás servidores propios ni base de datos: Roblox los provee.

## Qué hay en el repo

| Archivo | Contenido |
|---|---|
| `src/shared/Config.luau` | **Precios, tiempos, velocidades, IDs de imágenes y audios** |
| `src/shared/Rules.luau` | Cuentas del juego |
| `src/server/Main.server.luau` | Robos, policía, guardado, tienda |
| `src/client/Hud.client.luau` | Interfaz y sonidos |
| `tools/build_map.py` | Genera el mapa (`src/map.model.json`) |
| `GolpeYFuga.rbxlx` | El juego armado, listo para abrir |

Armar de nuevo el archivo después de un cambio:

```bash
python3 tools/build_map.py
```

```bash
rojo build -o GolpeYFuga.rbxlx
```

Si editás cosas dentro de Studio, **no vuelven solas al repo** y un nuevo armado no las incluye.
Mientras el código viva acá, pedí los cambios acá; cuando quieras decorar a mano en Studio, separamos el mapa.

## Activar el guardado

Publicá el juego (File → Publish to Roblox) y en Game Settings → Security activá
**Enable Studio Access to API Services**. Sin eso se juega igual, pero el progreso no se guarda.

## Estado

Primera maqueta. Está verificado que el archivo se arma, que el chequeo de tipos pasa y que las cuentas
dan bien (`tests/rules_test.luau`). **Todavía no se jugó en Roblox Studio.**

## Próximos pasos posibles

1. Ajustar la sensación: velocidades, tiempos, distancias.
2. Arte y audio con Firefly.
3. Feedback: monedas que saltan, sirenas, flecha a la guarida.
4. Retención: recompensa diaria, ranking, más locales y zonas.
5. Jugadores policías contra ladrones.
6. Monetización (Game Passes), cuando el juego enganche.

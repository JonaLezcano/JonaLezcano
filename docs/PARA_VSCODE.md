# Instrucciones para el asistente de VS Code

Sos el asistente que continúa este proyecto desde la computadora del usuario.
Respondé en español (rioplatense) y explicá los pasos: es su primer juego.

## El proyecto

**Golpe y Fuga** (nombre provisorio): juego de Roblox donde robás locales, escapás de la policía y
cobrás en la guarida. Es un juego original inspirado en el ciclo de los juegos de robos (como ROB RUN):
no copies su nombre, arte, mapa ni sonidos.

Objetivo: presentar una maqueta jugable y después ajustar cada detalle. Un MMORPG queda para más adelante.

## Estado actual

- Hay una maqueta completa: 3 locales, policía que persigue, racha, tienda, guardado e interfaz.
- El archivo se armó con Rojo 7.4.4, pasa el chequeo de tipos y las pruebas de reglas.
- **Nunca se jugó en Roblox Studio.** Lo primero es probarlo y corregir lo que falle.
- No tiene imágenes ni audio. Los modelos son bloques.

## Paso 1: traer el código

```bash
git clone -b claude/practical-cori-az8s5y https://github.com/JonaLezcano/JonaLezcano.git golpe-y-fuga
```

Leé `docs/JUEGO.md` (cómo se juega y qué hay en cada archivo) y `docs/FIREFLY.md` (prompts).
El repo es **público** y es el del perfil de GitHub del usuario: no toques el `README.md` de la raíz
ni subas datos privados.

## Paso 2: probar en Roblox Studio

1. Verificá que Roblox Studio esté instalado (se baja de https://create.roblox.com/) y con la sesión iniciada.
2. Abrí `GolpeYFuga.rbxlx` y apretá **F5**.
3. Si podés ver o controlar Studio (por ejemplo, con su servidor MCP), leé vos la ventana **Output**.
   Si no, pedile al usuario que te pegue los mensajes en rojo.

Checklist de la prueba:

- [ ] El personaje aparece en la guarida y se ve la interfaz.
- [ ] Con **E** en un círculo amarillo empieza el robo y se llena la barra.
- [ ] Aparece la policía, corre y persigue sin trabarse en las paredes.
- [ ] Si te atrapa, perdés la mochila y volvés a la guarida.
- [ ] Al volver con botín, sube la plata.
- [ ] En la guarida se ven los botones y las compras funcionan.
- [ ] Con 2 jugadores (pestaña Test) cada uno tiene su propia policía.

## Paso 3: trabajar con Rojo

Para editar en VS Code y ver los cambios en Studio:

1. Bajá Rojo 7.4.4 para el sistema del usuario desde https://github.com/rojo-rbx/rojo/releases/tag/v7.4.4
2. `rojo plugin install` (instala el plugin en Studio).
3. `rojo serve`, y en Studio: plugin Rojo → **Connect**.

Armar el archivo de nuevo: `rojo build -o GolpeYFuga.rbxlx`.

El mapa se genera con `python tools/build_map.py` (en Mac, `python3`). Cambiá el mapa en ese script,
no en `src/map.model.json` ni a mano en Studio, porque se pisa.

## Paso 4: arte y audio con Adobe Firefly

El usuario tiene Firefly abierto en su Chrome. Usá los prompts de `docs/FIREFLY.md`
(3 imágenes de locales, ícono, miniatura, 5 efectos y 1 música).

- Si tenés herramientas para controlar Chrome, generá vos. Si no, pasale los prompts de a uno
  y pedile que descargue cada resultado.
- Antes de generar, avisale cuántas generaciones van a ser. No compres créditos ni cambies su plan.
- Guardá los archivos en `assets/imagenes` y `assets/audio`, nombrados con la clave de Config
  (`Kiosco`, `Joyeria`, `Banco`, `alarm`, `loot`, `deposit`, `busted`, `buy`, `music`).

Para cargarlos:

1. En Studio: **Asset Manager → Import**. Asset Manager suele pedir que el juego esté publicado
   y modera cada archivo antes de habilitarlo. Publicá solo con el OK del usuario (ver abajo).
2. **Copy ID** y pegalo en `src/shared/Config.luau` como `"rbxassetid://NUMERO"`,
   en `Config.Images` o `Config.Sounds`.
3. Si una imagen no se ve, puede que hayas copiado el ID del Decal y no el de la imagen: pegá el ID en la
   propiedad `Texture` de un Decal en Studio y copiá el número que queda.

## Reglas del código

- Los números para ajustar (precios, tiempos, velocidades, IDs) van en `src/shared/Config.luau`.
- La plata, el botín y las compras los decide solo el servidor. El cliente muestra y pide.
- Las cuentas puras van en `src/shared/Rules.luau`, con su prueba en `tests/rules_test.luau`.
- Cambios chicos: uno, probarlo en Studio, y recién el siguiente.

## Antes de estas cosas, preguntá

- Publicar el juego en Roblox o cambiar quién puede entrar.
- Gastar plata o créditos, o activar monetización.
- Hacer push, abrir un pull request o borrar archivos.

Para que se guarde el progreso hay que publicar el juego y activar
**Game Settings → Security → Enable Studio Access to API Services**.

## Qué sigue después de la prueba

1. Ajustar velocidades, tiempos y distancias según cómo se sienta.
2. Arte y audio.
3. Feedback visual: monedas, sirenas, flecha a la guarida.
4. Retención: recompensa diaria, ranking, más locales.
5. Jugadores policías contra ladrones.
6. Game Passes, cuando el juego enganche.

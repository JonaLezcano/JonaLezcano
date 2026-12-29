# Prompts para Adobe Firefly

Van en inglés (los efectos de sonido de Firefly solo aceptan inglés). Estilo común de las imágenes,
para agregar al final de cada una: `cartoon 3D style, bright saturated colors, bold shapes, no text`.

## Imágenes

| Uso | Proporción | Prompt |
|---|---|---|
| Ícono del juego | 1:1 | Happy thief with a mask running with a big money bag, police lights behind |
| Miniatura | 16:9 | Cartoon city chase, a masked thief escaping police officers, money flying |
| Kiosco | 1:1 | Small corner shop shelves full of snacks and a cash register, front view |
| Joyería | 1:1 | Jewelry store display case full of colorful gems, front view |
| Banco | 1:1 | Giant round bank vault door with gold bars, front view |

## Efectos de sonido

| Clave en Config | Prompt |
|---|---|
| alarm | Loud store burglar alarm, short |
| loot | Bag of coins grabbed quickly, bright jingle |
| deposit | Cash register cha-ching with coins, rewarding |
| busted | Short police siren followed by a comic fail tone |
| buy | Upbeat power-up chime, short |

## Música (`music`)

`Upbeat funky heist theme, playful bass line, fast drums, instrumental, loopable`

## Meterlos en el juego

1. En Studio: **Asset Manager → Import** y elegí los archivos (Roblox los modera antes de habilitarlos).
2. Clic derecho en cada uno → **Copy ID**.
3. Pegalo en `src/shared/Config.luau` como `"rbxassetid://NUMERO"`, en `Config.Images` o `Config.Sounds`.
   En Studio ese archivo está en ReplicatedStorage → Shared → Config.

El ícono y la miniatura no van en Config: se suben en la página del juego al publicarlo.

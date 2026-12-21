# Juegos

Fecha de verificación: 2026-12-20. Lo marcado "verificar" no se pudo confirmar.

## Cuándo elegir esto

- El track pide un juego, o el jurado premia "se juega en 30 segundos".
- Quieres un demo visual que se entienda sin explicar.
- Evítalo si nadie en el equipo ha tocado un motor: en 24-48 h gana el alcance pequeño (una mecánica, una pantalla).

## Stack (todo gratis)

| Necesidad | Elige | Nota |
|---|---|---|
| Motor 2D/3D con editor | [Godot 4](https://godotengine.org/) (MIT, sin regalías) | Exporta a web; sin C# en web (documentado, [docs](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html)) |
| Juego web en JS/TS | [Phaser](https://phaser.io/) | `npm create @phaserjs/game@latest` (verificar); corre en cualquier navegador |
| Sin código | [Construct](https://www.construct.net/) (plan gratis limitado, verificar) | Solo si nadie programa |
| Arte | [Kenney](https://kenney.nl/assets) (CC0), [OpenGameArt](https://opengameart.org/) (revisa licencia por asset), [itch.io assets gratis](https://itch.io/game-assets/free) | Anota autor/licencia de lo que no sea CC0 |
| Sonido | [Kenney audio](https://kenney.nl/assets/category:Audio), [freesound.org](https://freesound.org/) (revisa licencia), [jsfxr](https://sfxr.me/) | jsfxr genera efectos en el navegador |
| Publicar | [itch.io](https://itch.io/) (gratis) | Sube un zip HTML5, jugable en la página |
| Deploy alterno | Vercel / GitHub Pages ([quickDeploy](../../core/deploy/quickDeploy.md)) | Útil si necesitas headers propios |

Costos y límites de servicios: [freeTiers](../../core/freeTiers.md).

## Godot a web (lo esencial)

- Renderer: Compatibility (WebGL 2). Forward+ y Mobile no corren en web.
- Export single-thread: es el default desde 4.3 y el más compatible con itch.io (documentado). Si activas threads necesitas headers de cross-origin isolation.
- Project > Export > Web > Export Project, nombra el archivo `index.html`, comprime todo en un zip y súbelo a itch.io como "HTML". Marca "This file will be played in the browser".
- Prueba local con servidor, no con doble clic: `python -m http.server` dentro de la carpeta exportada.

## Plan de las primeras 2 horas

Contexto de tiempos: [timeline](../../core/method/timeline.md).

| Min | Qué |
|---|---|
| 0-20 | Una frase de juego: verbo central + condición de victoria/derrota. Corta todo lo demás |
| 20-40 | Elige motor por lo que ya sabe el equipo. Repo, proyecto vacío, export a web probado con una pantalla en blanco |
| 40-90 | Prototipo con cuadros de colores: movimiento + la mecánica central jugable de principio a fin |
| 90-120 | Sube ese build feo a itch.io (privado/borrador). Ya tienes un demo seguro; el resto es pulir |

Reparto típico: 1 programa mecánica, 1 arte/audio con packs de Kenney, 1 nivel/UI/pitch.

## Tips de game jam

- Loop completo antes que contenido: menú, jugar, ganar/perder, reiniciar.
- Una build web subida cada pocas horas; nunca pruebes el export por primera vez en la última hora.
- Pantalla de título con controles escritos; el juez no lee el README.
- Screen shake, partículas y sonido dan más "pulido" por minuto que cualquier feature.
- Respeta el tema de la jam de forma visible en los primeros 10 segundos.
- Créditos de assets en el juego y en la página de itch.io.

## Trampas

- Export web de Godot con C# o con renderer Forward+: no funciona.
- Audio no suena hasta que el usuario hace clic (política del navegador): pon un botón "Jugar".
- Assets con licencia NC o sin licencia: descártalos si hay premio comercial.
- Builds pesados: comprime texturas y audio; itch.io tiene límite por archivo/tamaño (verificar).
- Mobile/touch: si el juez juega en celular, prueba controles táctiles o declara "solo teclado".
- Tema "multijugador": necesitas backend; usa [Supabase realtime](../web/README.md) o un servidor WebSocket mínimo, o mejor haz hot-seat local.

## Links

- [Godot: Exporting for the Web](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html)
- [Phaser docs](https://docs.phaser.io/)
- [itch.io: HTML5 games](https://itch.io/docs/creators/html5)
- [Kenney](https://kenney.nl/assets)

Sin probar: contenido investigado, no ejecutado.

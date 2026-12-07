# Videos con ChatGPT

Guía en español para crear reels con ChatGPT, Python, FFmpeg y Blender. Empieza con una idea y termina con un MP4 revisado. No necesitas una API propia para probar la ruta sin narración.

## Haz tu primer reel con ChatGPT

**Dos rebotes** es un ejemplo original de 8 segundos, sin audio y sin imágenes de terceros. El círculo rebota dos veces y una flecha marca el segundo contacto. Se exportó a 1080 × 1920, 30 fps, en MP4.

[![Vista previa: círculo verde y flecha en el segundo contacto](ejemplos/portada.jpg)](ejemplos/dos-rebotes.mp4)

**[Descarga el MP4](https://github.com/nleonl29/videos-con-chatgpt/raw/refs/heads/main/ejemplos/dos-rebotes.mp4)** · [Ver el código de ejemplo](ejemplos/dos-rebotes.py)

1. **Pide el video en ChatGPT.** Copia el [prompt de ejemplo](#prompt-para-copiar-en-chatgpt). Si tu sesión puede ejecutar Python y FFmpeg, pídele el MP4, no solo instrucciones.
2. **Si prefieres reproducir esta demo exacta**, descarga [el script](ejemplos/dos-rebotes.py), abre la terminal en esa carpeta y ejecuta:
   ```bash
   python -m pip install "Pillow>=10.1"
   python dos-rebotes.py
   ```
   Requiere Python 3 y FFmpeg con `libx264`. En Windows puedes usar `py` en lugar de `python` si corresponde. El script no sobrescribe un MP4 existente: cambia el destino con `--salida otra-prueba.mp4`.
3. **Elige la versión.** Sin voz, usa el MP4 tal cual. Con voz, guarda en `guion.txt`: «La pelota rebota. Fíjate en el segundo contacto: la flecha marca dónde toca el suelo». Sigue [la receta de voz de Alex](#narración-con-microsoft-edge-tts) y usa `dos-rebotes.mp4` como entrada. Mide la locución y ajusta el texto o los tiempos si no cabe; sincroniza «segundo contacto» con la flecha a los 4,5 segundos.

### Si algo falla

| Lo que pasa | Cómo seguir |
| --- | --- |
| ChatGPT solo devuelve texto o código. | Usa una sesión con capacidad de ejecutar y adjuntar archivos, o ejecuta el script en tu equipo. |
| `ffmpeg` no se reconoce o falta `libx264`. | Instala una distribución de FFmpeg con ese codificador; comprueba `ffmpeg -version` y `ffmpeg -encoders` en una terminal nueva. |
| Falta Blender. | La demo no lo necesita. Termina primero en 2D y ensaya 3D cuando puedas abrir y renderizar una escena de prueba. |
| Edge TTS no genera audio. | Revisa la conexión y `edge-tts --list-voices`. Si no está disponible, graba tu voz o usa la demo muda. |

## Tu primer plano 3D con Blender

**Órbita 3D** es un plano original de 8 segundos: un cubo turquesa sobre un pedestal, tres luces y una cámara que arranca y frena suavemente. No necesita modelos externos, cuentas ni GPU.

[![Cubo turquesa iluminado sobre un pedestal](ejemplos/3d/portada.jpg)](ejemplos/3d/orbita-3d.mp4)

**[Descargar MP4](https://github.com/nleonl29/videos-con-chatgpt/raw/refs/heads/main/ejemplos/3d/orbita-3d.mp4)** · **[Descargar escena editable .blend](https://github.com/nleonl29/videos-con-chatgpt/raw/refs/heads/main/ejemplos/3d/orbita-3d.blend)** · [Ver el script que genera la escena](ejemplos/3d/crear-orbita.py)

1. **Abre la escena** en Blender 4.3.2 o una versión compatible. En la línea de tiempo hay dos claves: fotograma 1 (arranque) y 240 (llegada). La interpolación Bézier suaviza el movimiento.
2. **Haz tu propia versión.** Cambia el color del cubo o apaga una luz por vez para ver qué hace: la principal da forma, el relleno abre las sombras y el contraluz separa el objeto del fondo.
3. **Comprueba antes de renderizar todo.** Prueba los cuadros 1, 120 y 240. La escena está preparada para Cycles por CPU; sube la resolución o las muestras solo después de comprobar el tiempo y la calidad.
4. **Exporta a MP4.** Desde la carpeta del archivo, si tienes Blender y FFmpeg en la terminal. El recorte fijo del comando está pensado **solo para los fotogramas originales de 270 × 480**:

   ```bash
   blender -b orbita-3d.blend -o //frames/ -a
   ffmpeg -framerate 30 -start_number 1 -i frames/%04d.png \
     -vf "crop=252:448:9:26,hqdn3d=6:5:6:5,gblur=sigma=0.45,scale=1080:1920:flags=bicubic,setsar=1" \
     -an -c:v libx264 -pix_fmt yuv420p -preset fast -b:v 280k \
     -maxrate 310k -bufsize 400k -movflags +faststart orbita-3d.mp4
   ```

La demo se renderizó a 270 × 480 para aligerar el cálculo y se exportó a 1080 × 1920, a 30 FPS. No es un render nativo a 1080p. Puedes subir el porcentaje de resolución en Blender para un plano final más detallado. Si cambias la resolución, vuelve a renderizar la secuencia y utiliza el [comando sin recorte fijo](#comandos-m%C3%ADnimos), que conserva el encuadre y añade bandas solo si la proporción no coincide. No reutilices `crop=252:448:9:26` con otra resolución.

## Qué se ha probado

| Entorno | Resultado observado | Qué revisar antes de empezar |
| --- | --- | --- |
| ChatGPT (chat normal) | Python y FFmpeg disponibles en una sesión de prueba; Blender y `bpy` no estaban disponibles en esa sesión. | Si hay terminal, prueba la ruta 2D. Si no, el chat puede preparar guion y código, pero eso no equivale a un video renderizado. |
| ChatGPT Work | Se probó una producción 3D geométrica con Blender por CPU y montaje con FFmpeg. | Confirma que el entorno tenga acceso a terminal, espacio de trabajo y Blender. |
| ChatGPT Dot | Se completaron videos 2D y 2.5D con Python, Pillow, NumPy y FFmpeg. También se completaron piezas 3D con Blender por CPU y FFmpeg. | La producción depende de la computadora conectada. Que Dot pueda redactar un guion no significa que esa sesión pueda renderizar. |

El nombre del entorno no garantiza las mismas herramientas en todas las sesiones. Si el render ocurrió en otro entorno, indícalo. Esta guía no afirma que la ruta completa se haya validado por separado en Codex ni que todas las funciones estén disponibles en todos los planes.

## Tres rutas de producción

| Ruta | Herramientas | Ejemplo para practicar |
| --- | --- | --- |
| **2D: dibujos y diagramas animados** | Python + Pillow; NumPy si facilita cálculos o movimiento; FFmpeg para montar. | Dibuja un círculo que rebota y añade una flecha en el punto de contacto. Genera cada fotograma como PNG numerado. |
| **2.5D: capas con profundidad aparente** | Python + Pillow/NumPy para componer capas; FFmpeg para montar. | Separa un paisaje en fondo, plano medio y primer plano. Desplaza las capas a velocidades distintas. Es paralaje, no geometría 3D. |
| **3D: objetos, luces y cámara** | Blender para geometría, materiales, luces y animación; FFmpeg para montar. | Modela un cubo y haz orbitar la cámara con arranque y frenado suaves. Prueba un fotograma y dos segundos antes de renderizar todo; empieza con una resolución de prueba y un motor compatible con el equipo. |

## Narración con Microsoft Edge TTS

La voz principal que probamos para narración en español de Perú es **Alex** (`es-PE-AlexNeural`). Un punto de partida probado es `+4%` de velocidad. Para una segunda voz peruana, prueba **Camila** (`es-PE-CamilaNeural`). Escucha una muestra antes de generar todo el guion.

[`edge-tts`](https://github.com/rany2/edge-tts) es un cliente de terceros para el servicio de voz en línea de Microsoft Edge, no el SDK de Azure Speech. Necesita conexión y envía el texto a Microsoft. Comprueba las voces disponibles en tu sesión y usa solo texto que puedas compartir con el servicio. Los identificadores también aparecen en el [catálogo de voces de Microsoft](https://learn.microsoft.com/es-es/azure/ai-services/speech-service/language-support#text-to-speech).

Guarda el texto en `guion.txt` (UTF-8) y ejecuta:

```bash
python -m pip install edge-tts
edge-tts --list-voices
edge-tts --voice es-PE-AlexNeural --rate=+4% --file guion.txt --write-media narracion.mp3
```

Para añadir la narración a un MP4 sin audio, ajusta antes la duración de los planos a la locución. El siguiente comando conserva la imagen y codifica la voz en AAC:

```bash
ffmpeg -i video.mp4 -i narracion.mp3 -map 0:v:0 -map 1:a:0 \
  -c:v copy -c:a aac -b:a 128k -movflags +faststart video-con-voz.mp4
```

Revisa pronunciación, pausas y que la última frase coincida con el cierre. Whisper local puede ayudar a cotejar la narración, pero no genera la voz. Si Edge TTS no está disponible, usa una grabación propia; para una prueba de imagen, también puedes exportar sin audio.

## Del guion al MP4

1. **Guion y planos.** Para un corto, elige una sola idea. Abre con lo que se verá, no con una introducción larga. Anota acción, rótulo y duración por plano. Si usas material ajeno, verifica la licencia.
2. **Comprueba el entorno.** Ejecuta `python --version`, `ffmpeg -version` y `ffprobe -version`; para 3D, también `blender --version`. Comprueba `python -c "import PIL"` si vas por 2D/2.5D y que FFmpeg tenga el codificador `libx264`. Si falta algo, instala solo si tienes permiso o usa un entorno que ya lo tenga. Si no puedes ejecutar herramientas ni entregar archivos, no des el render por hecho.
3. **Renderiza y revisa una muestra.** Usa 30 FPS y encuadre vertical. Inspecciona inicio, mitad y final; comprueba que el texto no quede pegado a los bordes. Para 3D, exporta por fotogramas para poder retomar un render interrumpido.
4. **Monta.** Combina los fotogramas y, si procede, voz, efectos y música. Usa subtítulos sincronizados si hay diálogo. Para el MP4 final: 1080 × 1920, 30 FPS constantes, H.264 (`yuv420p`) y AAC si hay audio.
5. **Verifica y entrega.** Comprueba resolución, duración, FPS y códecs con FFprobe. Prueba la decodificación completa y revisa visualmente tres puntos del video; si hay voz, escucha que se entienda sobre la música. Adjunta el MP4. La publicación no forma parte de esta guía.

### Comandos mínimos

Si ya tienes fotogramas verticales del mismo tamaño, numerados desde `0001.png`, esto genera un MP4 de prueba sin audio. Si ya están a 1080 × 1920 no se cambia el encuadre.

```bash
ffmpeg -framerate 30 -start_number 1 -i frames/%04d.png \
  -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" \
  -c:v libx264 -pix_fmt yuv420p -movflags +faststart video.mp4

ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate:format=duration \
  -of default=noprint_wrappers=1 video.mp4

ffmpeg -v error -xerror -i video.mp4 -f null -
```

### Prompt para copiar en ChatGPT

> Crea y entrégame un MP4 vertical de 8 segundos, sin voz ni música, con un círculo que rebota dos veces y una flecha que aparece en el segundo contacto. Usa Python y Pillow para dibujar los fotogramas a 30 FPS y FFmpeg para exportar a 1080 × 1920, H.264. Antes de producirlo, comprueba si puedes ejecutar las herramientas en esta sesión. Si están disponibles, genera el video, revisa inicio, mitad y final, verifica duración y resolución con FFprobe y adjunta el MP4. Si no puedes renderizar, entrega el guion visual y un script reproducible y especifica qué quedó sin ejecutar. No publiques nada.

Para ensayar **2.5D**, cambia el círculo por un paisaje de tres capas con paralaje. Para **3D**, pide una órbita de cámara alrededor de un cubo en Blender, y solicita además el archivo `.blend`.

**Documentación:** [Pillow: dibujo](https://pillow.readthedocs.io/en/stable/reference/ImageDraw.html) · [Blender: render desde la línea de comandos](https://docs.blender.org/manual/en/latest/advanced/command_line/render.html) · [FFmpeg](https://ffmpeg.org/ffmpeg.html) · [FFprobe](https://ffmpeg.org/ffprobe.html) · [Whisper](https://github.com/openai/whisper)

## Sobre VEZZ

Esta guía fue creada por **Nilton León**, de **[VEZZ](https://vezz.ws/)**. El repositorio enseña a hacer videos; por separado, VEZZ desarrolla sitios y sistemas web a medida, crea herramientas con inteligencia artificial y ofrece servicios de correo para negocios.

- **[Sistemas web](https://vezz.ws/sistemas/):** ejemplos de sistemas y prototipos para negocios.
- **[VEZZ IA](https://ia.vezz.ws/):** chat y herramientas web con inteligencia artificial.
- **[VEZZ Correos](https://correos.vezz.ws/):** servicios de correo para dominios propios.

Si buscas una web o un sistema para tu negocio, puedes ver las opciones en **[vezz.ws](https://vezz.ws/)**. No necesitas contratar un servicio de VEZZ para usar esta guía.

También puedes explorar el [directorio público de Central](https://central.vezz.ws/), que reúne sitios, herramientas, demos y prototipos de VEZZ y LunaWebNet.

## Licencia

La [licencia MIT](ejemplos/LICENSE-MIT.txt) se aplica **solo a los scripts Python de los ejemplos**: [dos-rebotes.py](ejemplos/dos-rebotes.py) y [crear-orbita.py](ejemplos/3d/crear-orbita.py). Puedes usarlos, adaptarlos y redistribuirlos, incluso con fines comerciales, si conservas el aviso de copyright y de licencia.

El texto de la guía, los MP4, las portadas, el archivo `.blend` y las marcas **no están cubiertos por MIT**. Que estos materiales puedan verse o descargarse no concede una licencia adicional para reutilizarlos o republicarlos.

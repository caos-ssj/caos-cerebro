---
tipo: ficha
estado: activo
tags: [contenido-ia, reels, video, automatizacion, fichas, herramientas-gratis]
dominio: automatizacion
resumen: "Ficha técnica del perfil Automatizador de IA. Evaluado en sesión 2026-09-27 al planear Contenido IA - Instagram Reels - Plan. Actualizada 2026-09-28: se comprobó pieza por pieza contra esta máquina y…"
fecha: 2026-09-28
---

# Ficha - Stack gratis para contenido con IA (vídeo corto / Reels)

> Ficha técnica del perfil Automatizador de IA. Evaluado en sesión 2026-09-27 al planear
> Contenido IA - Instagram Reels - Plan.
> **Actualizada 2026-09-28**: se comprobó pieza por pieza contra esta máquina y el stack
> cambió. Lo que era research (OBS + CapCut) pasó a ser **cadena real y probada**
> (`ffmpeg x11grab` + Shotcut + un toolkit propio), porque las dos herramientas que el plan
> asumía **no existen aquí**. Ya no es solo research: hay piezas verificadas en producción.

## Qué es
Mapa de herramientas **gratuitas o open-source** para producir vídeo corto (reels/tutoriales)
con ayuda de IA, sin depender de las APIs de pago que asume el pipeline "AS Video Studio"
(OpenAI + Cartesia) evaluado en [[conocimiento/Notas/2026-09-26 Adrián Sáenz - He Creado Un Canal De YouTube Solo Con Claude|la ficha de conocimiento de Adrián Sáenz]].
Sirve para cualquier proyecto del perfil que necesite producir contenido audiovisual barato
(marketing de la agencia, demos, reels), no solo para el proyecto de Instagram que lo originó.

## Restricción de hardware verificada (2026-09-27)
Esta máquina tiene **GPU AMD integrada (Barcelo, APU), no dedicada** (`lspci` → `amdgpu`,
sin tarjeta discreta) y **16 vCPU / 13 GB RAM** (CPU de sobra, GPU no). Consecuencia práctica:
**no conviene depender de generación local de imágenes tipo Stable Diffusion** (sería lenta);
mejor usar tiers gratis en la nube para imagen, y dejar el CPU para lo que sí rinde local
(texto, audio, montaje).

## Comprobación en esta máquina (2026-09-28) — lo que cambió

| Herramienta que asumía el plan | Realidad comprobada | Sustituto |
|---|---|---|
| **OBS Studio** | **no instalado** | **`ffmpeg x11grab`** — ya instalado, sesión **X11** confirmada (`XDG_SESSION_TYPE=x11`, pantalla 1920×1080). Graba ventana o región sin instalar nada y **es scriptable**, así que la grabación deja de ser un paso manual |
| **CapCut** | **no tiene versión de escritorio para Linux** — solo la web, que **sube el metraje a servidores de terceros** | **Shotcut 26.8.1** (GPL, ya instalado vía Flatpak) para el montaje a mano, y `ffmpeg` para el montaje scripteado |
| **Piper TTS** | no instalado | **no hace falta**: el formato acordado es sin locución (texto animado + música) |
| Auto-captions de CapCut | — | **innecesarias**: sin narración, el texto en pantalla sale del guion ya verificado, no de un ASR que escribe mal `think`, `n8n` y `JSON` |

> **El motivo de fondo no es la comodidad, es la regla de privacidad de la propia bóveda:**
> estos reels graban pantallas con notas y workflows propios. Subir ese metraje a la web de
> CapCut contradice el aviso de privacidad del plan. La cadena local no tiene ese problema.

### Toolkit propio (`~/repos/caos-stack/scripts/reel/`, 2026-09-28)
Escrito y **probado de punta a punta** el mismo día (grabación → tarjeta → montaje → mp4
1080×1920 verificado con `ffprobe`). Sin commitear todavía: el repo tiene trabajo pendiente
de otros carriles.

| Script | Qué hace |
|---|---|
| `reel-rec.sh` | Graba una ventana real: clic con `xwininfo`, cuenta atrás, mp4 a 30 fps |
| `reel-card.py` | Tarjeta brutalista 1080×1920 con la marca (`#0A0A0A`/`#F2F2F2`/`#FF4D00`), la cifra en naranja como único elemento roto |
| `reel-build.sh` | Monta el reel desde un manifiesto de texto (`clip\|fichero\|segundos\|texto`), escala a 9:16 sin deformar y superpone el texto con ajuste de línea |

Es, además, el dogfooding que el propio plan anticipaba: la producción de contenido de la
agencia corre sobre la automatización de la agencia.

## Estado por pieza (research original, 2026-09-27 — conservado)
| Pieza | Herramienta | Licencia / tipo | Corre en | Nota |
|---|---|---|---|---|
| Guion / outline | Claude (Pro, ya pagado) | SaaS de pago (ya cubierto) | Nube | $0 marginal, no es gasto nuevo |
| Voz sintética | **Piper TTS** | MIT, 100% open-source | Local, CPU (sin GPU) | Calidad decente pero notoriamente sintética; alternativa preferida en reels informativos: sin narración, solo texto animado + música |
| Imagen generada | Tiers gratis diarios: Bing/Copilot Image Creator, Google ImageFX, créditos gratis de Leonardo.ai/Playground | SaaS, tier gratis (no OSS) | Nube | Límites cambian con frecuencia — **verificar el tier vigente antes de depender de uno**, no asumir que esta lista sigue igual en unas semanas |
| Grabación de pantalla real | ~~OBS Studio~~ → **`ffmpeg x11grab`** | LGPL/GPL | Local | ⚠️ sustituido 2026-09-28 (ver tabla de arriba): OBS no está instalado y `x11grab` ya cubre el caso, además scriptable |
| Música / SFX | Biblioteca nativa de Instagram/Reels, o Jamendo/FreeSound | Gratis / CC | — | La biblioteca nativa es la vía más simple para reels |
| Montaje + subtítulos | ~~CapCut~~ → **Shotcut 26.8.1** | GPL | Local | ⚠️ sustituido 2026-09-28: CapCut no tiene versión Linux y su web sube el metraje a terceros |
| Montaje scripteado (automatización futura) | Python + `ffmpeg` | Ambos libres | Local | Permite automatizar imagen+texto+música→vídeo; más setup, pero es el camino real a "automatizar la producción de contenido" |

## Decisiones/lecciones de esta sesión
1. **"Grabarme" ≠ "grabar la pantalla".** El usuario no quiere aparecer en cámara ni narrar,
   pero grabar el trabajo real (n8n, Obsidian) no requiere que él participe en cámara y es más
   auténtico y más barato que pedirle a una IA que invente una metáfora visual.
2. **AS Video Studio no es la herramienta correcta para todo formato.** Ese pipeline (guion→
   imágenes IA→voz IA→montaje) está pensado para vídeo narrado anónimo de tema abstracto
   (14 min), no para reels cortos ni para contenido que puede mostrar pantalla real. Se evaluó
   y se aparcó, no se descartó — sigue siendo una opción si el canal suma un formato de
   "vídeo-ensayo" narrado más adelante.
3. **Validar a mano antes de automatizar.** Mismo criterio que ya rige el resto de la bóveda
   (no gastar/automatizar sin evidencia, ver Plan VPS Bluehost):
   armar los primeros reels con CapCut + tiers gratis, medir qué funciona, y solo entonces
   construir el pipeline `ffmpeg`/n8n automatizado.
4. **El pipeline automatizado, si se construye, es en sí mismo contenido/caso de estudio**
   (dogfooding: la agencia de automatización usa su propia automatización para producir su
   propio contenido) — no perder de vista esa capa extra de valor al documentarlo.

## Lo que sigue siendo research (no instalado)
- **Imagen generada por IA** (tiers gratis en la nube): sin usar todavía — solo hará falta en
  los temas conceptuales sin pantalla real que mostrar. Verificar el tier vigente al usarlo.
- **Piper TTS**: no instalado y por ahora no previsto (formato sin locución).

## Cómo se documenta en la bóveda
Aplicación real y decisiones de negocio → Contenido IA - Instagram Reels - Plan.
Esta ficha se actualiza cuando alguna pieza pase de "evaluada" a "instalada/verificada en esta
máquina" (mismo criterio que [[conocimiento/Fichas/n8n]] o [[conocimiento/Fichas/MCP]]).

## Notas relacionadas

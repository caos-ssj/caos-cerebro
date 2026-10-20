---
tipo: ficha
estado: activo
tags: [ficha, linux, audio, pipewire, easyeffects, ecualizador]
fecha: 2026-09-23
dominio: automatizacion
resumen: "Sesión 2026-09-23 · Linux Mint 22.3 (Zena) · PipeWire 1.0.5 + WirePlumber · EasyEffects 7.1.6-1ubuntu0.24.04.1 · Barra de sonido genérica (USB/cable/Bluetooth)."
---

# EasyEffects — Ecualizador libre para barra de sonido

> Sesión 2026-09-23 · Linux Mint 22.3 (Zena) · PipeWire 1.0.5 + WirePlumber · EasyEffects 7.1.6-1ubuntu0.24.04.1 · Barra de sonido genérica (USB/cable/Bluetooth).

## Qué se logró
Configuración de estudio **gratuita** en EasyEffects para una barra genérica:
sonido neutro + **sin saturación al subir volumen**, con preset instalado y
regla de **autoload por dispositivo**.

## Por qué EasyEffects (decisión 2026-09-23)
- Linux: PipeWire nativo → EasyEffects es el estándar libre (PulseEffects
  quedó en desuso). Alternativas: EqualizerAPO + Peace (Windows) o
  SoundSource/eqMac (macOS).
- Conexión por USB/cable/Bluetooth desde el propio equipo → se procesa en la
  pestaña **Salida (Output)**.

## Preguntas de la sesión (recolección)
1. SO → **Linux**.
2. Conexión de la barra al equipo → **USB / cable / Bluetooth** (salida desde el PC).
3. Objetivo principal → **sonido equilibrado neutro**.
4. Modelo de barra → **genérica** (sin marca/mediciones → curva conservadora).

## Causa raíz de la saturación (diagnóstico)
- **Clipping digital:** realzar frecuencias pasa de 0 dB → recorte (distorsión).
- **Sobrecarga física:** altavoces pequeños de la barra intentando reproducir
  subgraves (< 50 Hz) que no pueden mover.
- Regla de oro: **atenuar antes que potenciar**; si se potencia algo, bajar ganancia global.

## Curva "BarraGenerica-Neutral" (EQ 10 bandas · modo IIR)
`input-gain: -3.0 dB` (anti-clipping) · `split-channels: false`.

| Hz | dB | Motivo |
|---|---|---|
| 32 | -6.0 | Mata subgraves que la barra no reproduce (evita saturación) |
| 64 | -2.0 | Alivia el golpe del driver pequeño |
| 125 | -1.0 | Limpia retumbo / efecto "caja de cartón" |
| 250 | 0.0 | Baja-media neutra |
| 500 | 0.0 | Media neutra |
| 1000 | +1.0 | Voces presentes |
| 2000 | +1.5 | Diálogos claros (1–3 kHz) |
| 4000 | +1.0 | Aire sin dureza |
| 8000 | 0.0 | Sin zona chillona |
| 16000 | -1.0 | Suaviza brillo artificial |

Cadena: **equalizer#0 → limiter#0** (el limitador va DESPUÉS del EQ).

## Limitador (clave anti-saturación)
- Modo `Herm Thin` · threshold **-0.5 dB** (techo) · attack 10 · release 12 ·
  lookahead 5 · `gain-boost: false` · oversampling/dithering `None`.

## Cómo funciona el formato de preset en EasyEffects 7.x
- El estado de los plugins **no** vive en GSettings de plugin (schemas son
  reubicables/relocables); el **JSON del preset** es la fuente de verdad.
- Archivos: `~/.config/easyeffects/output/*.json` y `input/*.json`.
- Estructura: `"output"` (o `"input"`) con `blocklist`, `plugins_order`
  (`nombre#indice`, p. ej. `equalizer#0`) y una sección por plugin con sus
  claves. Bands del EQ en `left`/`right` → `band{N}` con `type/mode/slope/
  solo/mute/gain/frequency/q/width`.
- El esquema GSettings (p. ej. `com.github.wwmm.easyeffects.limiter`) define
  rangos: **cuidado con rangos** (el `release` del limitador es 0.25–20, no 100).

## Regla de autoload por dispositivo
- Formato: archivo en `~/.config/easyeffects/autoload/output/` nombrado
  `node.name:` `output_route_name + ".json"` con campos `device`,
  `device-description`, `device-profile`, `preset-name`.
- El matching usa `node.name` (sink, p. ej. `alsa_output.pci-0000_04_00.6.
  analog-stereo`) y el `route` activo del dispositivo
  (p. ej. `analog-output-headphones`).
- Con la regla creada, el preset **se aplica solo** cada vez que se conecta la
  barra al dispositivo de salida.

## Verificaciones realizadas (real siempre)
- `python3 -c "import json; json.load(...)"` → JSON de preset y de autoload válidos.
- Rango del schema: `release=12.0` dentro de 0.25–20.
- `wpctl status` / `pw-cli`: sink activo y ruta confirmados por hardware
  (`alsa_output.pci-0000_04_00.6.analog-stereo` · `analog-output-headphones`).

## Comandos útiles
```bash
# Ver dispositivo y ruta activos
wpctl status
pw-cli info all

# Validar un preset/autoload de EasyEffects
python3 -c "import json; json.load(open('ruta.json')); print('OK')"

# Esquemas y rangos de los plugins
gsettings list-relocatable-schemas | grep wwmm
```

## Enlaces
- Config opencode → `<config-opencode>/opencode.jsonc` (MCP obsidian)
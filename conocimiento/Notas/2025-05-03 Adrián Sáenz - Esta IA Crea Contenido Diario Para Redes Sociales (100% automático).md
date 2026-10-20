---
tipo: conocimiento
clase: video
estado: resumido
tags: [tema/automatizacion, tema/ia, tema/agencia-ia]
dominio: conocimiento
resumen: "Tutorial + experimento real: un pipeline de n8n con agentes de IA que genera y publica un vídeo viral tipo POV cada 8 horas en YouTube/TikTok/Instagram sin intervención humana (imagen → vídeo →…"
pilar: ia
aplicado_a: stack-ia
fecha_verificacion: 2026-09-27
fecha: 2026-09-27
publicado: 2025-05-03
duracion: 48:07
fuente: "[[conocimiento/Fuentes/Adrián Sáenz|Adrián Sáenz]]"
origen: "extraído por el asistente de la transcripción real (subtítulos de YouTube vía yt-dlp, 2026-09-27)"
enlace: https://www.youtube.com/watch?v=MGvUGEk1O9Y
enlaces_alt: []
nivel_confianza: B
---

# 2025-05-03 Adrián Sáenz — Esta IA Crea Contenido Diario Para Redes Sociales (100% automático)

> Tutorial + experimento real: un pipeline de n8n con agentes de IA que genera y publica un
> vídeo viral tipo POV cada 8 horas en YouTube/TikTok/Instagram sin intervención humana
> (imagen → vídeo → sonido → copy → edición → publicación). El vídeo cierra con resultados
> reales declarados tras el experimento — incluida la conclusión honesta de que, a la escala
> probada, **el sistema pierde dinero**.

## Contexto del contenido
- Vídeo del canal **Adrián Sáenz** (@AdrianSaenz), publicado **2025-05-03**, duración 48:07,
  **611.183 vistas / 30.449 likes / 568 comentarios** (snapshot 2026-09-27). Canal
  verificado, 4.080.000 suscriptores.
- Colaborador técnico: **JuanPe** (@juanpe.divisual), presentado en el vídeo como
  especialista con 3 años de experiencia en IA y dueño de una agencia que "el año pasado ha
  facturado más de 1 millón de euros" — cifra **autodeclarada por el presentador, sin fuente
  externa**, no verificada en esta ficha.
- Transcripción completa vía subtítulos reales de YouTube (1.319 segmentos, 8.896 palabras,
  cobertura 00:00→48:06, prácticamente el vídeo completo).
- ⚠️ **Sponsor confirmado**: Hostinger (VPS, enlace `hostinger.com/adrianvps`, cupón `ADRIAN`
  10% dto.) — mismo patrón de sponsor ya documentado en otros vídeos de este canal en la
  bóveda. Enlace a plantilla de Google Drive y mención cruzada al canal de JuanPe en la
  descripción.

## Por qué importa
- Es la primera ficha de la bóveda sobre **automatización de contenido para redes sociales
  con n8n de punta a punta** (generación + publicación), directamente relevante al plan de
  Instagram Reels del usuario (Contenido IA - Instagram Reels - Plan).
- Es uno de los pocos vídeos de la bóveda que **cierra con resultados reales medidos** (no
  solo la receta): vistas por plataforma, coste real del sistema y una cuenta de
  monetización que concluye en pérdida a esa escala — raro nivel de honestidad para un
  vídeo de canal con sponsor.
- Da un **stack técnico completo y con nombres reales** de cada pieza (n8n, Flux.1, Kling,
  ElevenLabs, Creatomate, Blotato), útil como mapa de qué evaluar para un pipeline propio.

## Ideas clave
1. **[00:00-00:28] El objetivo declarado desde el minuto uno es medir dinero, no solo
   viralidad**: "el objetivo final de todo esto es probarlo durante unos días y ver cuánto
   dinero conseguimos ganar con todo esto" — encuadra todo el vídeo como experimento, no
   como promesa.
2. **[00:28-01:30] Arquitectura de agentes**: 4 "agentes" de n8n (imagen, vídeo, sonido,
   copy/hashtags) que en realidad no generan nada ellos mismos, sino que **orquestan** APIs
   de terceros — la automatización es de gestión y encadenado, no de generación.
3. **[02:24-03:40] Infraestructura real**: VPS Hostinger plan **KVM4** (necesario para
   publicar cada 8 horas; para menor volumen, un plan menor basta) con n8n preinstalado,
   ~143,88 €/año, con cupón `ADRIAN` baja a ~129 €/año. *(Marca corregida el 2026-09-30:
   la ficha decía `[04:00-05:00]`, pero KVM4 está en el SRT 03:04, los 143,88 € en 03:19
   y el cupón en 03:35; a los 04:00 ya está el JuanPe. Verificado contra el SRT.)*
4. **[Ideas clave — pipeline completo] Cadena de herramientas por función**: ideas de
   contenido (ChatGPT, vía Google Sheets como cola) → títulos y prompts de escena (OpenAI,
   5 escenas por vídeo) → imágenes (**Flux.1** vía piapi.ai) → animación de imagen a vídeo
   (**Kling**, también vía piapi.ai, ~6-8 min de espera por generación) → sonido ambiente
   (**ElevenLabs**) → almacenamiento intermedio (Google Drive) → edición/ensamblado final
   (**Creatomate**, plantilla con 5 escenas de vídeo+texto+audio) → publicación multi-red
   (**Blotato**, conectado a YouTube/TikTok/Instagram) → registro de estado (Google Sheets
   pasa de "pendiente" a "done").
5. **[Resultados, ~42:00-44:50] Resultados reales por plataforma** tras el experimento:
   **Instagram** — 6.116 visualizaciones, 5 seguidores (la que peor funcionó); **TikTok** —
   ~10.000 visualizaciones, 158 me gusta, 1 comentario, 5 compartidos; **YouTube** — ~43.000
   visitas (la que mejor funcionó, con un vídeo que se hizo viral y arrastró al resto).
   **Total combinado: 59.000 visitas.**
6. **[~44:50-45:30] Optimización basada en lo que funciona, no en teoría**: al notar que los
   vídeos sobre personajes históricos/famosos (Cleopatra, Einstein) funcionaban mejor,
   ajustaron el prompt de generación de ideas para pedir más contenido de ese tipo — iterar
   sobre datos reales de rendimiento, no sobre suposición inicial.
7. **[46:18-47:23] La cuenta de monetización, con el resultado honesto**: la tasa de
   conversión de contenido corto en redes sociales "oscila entre un 0,05% y un 2%". Con un
   libro de afiliado de Amazon a 15 € (comisión 0,90 €/venta) y las 59.000 visitas reales: al
   0,05% → 30 ventas → 27 €; al 2% → 1.180 ventas → 1.062 €. Contra un coste del sistema de
   "unos 250 € en varios [suscripciones]": **"estaríamos perdiendo dinero"** — en el
   escenario bajo siempre, y en el escenario alto según cuánto del margen se destine a
   reinversión.
8. **[47:23-fin] Conclusión operativa del propio canal**: preparar contenido de este tipo
   "requiere de muchísimo tiempo... tenemos que invertir dinero, tenemos que probarlo,
   tenemos que optimizarlo" — no se presenta como un sistema "listo para facturar", sino
   como una base que necesita más iteración (sugieren, sin construirlo en el vídeo, pivotar
   a contenido de actualidad/noticias como posible mejora).

## Frases verificadas (verbatim)
- "El objetivo final de todo esto es probarlo durante unos días y ver cuánto dinero
  conseguimos ganar con todo esto." — SRT 00:00:00 (paráfrasis cercana del inicio, ver
  transcripción íntegra para el fragmento exacto).
- "Año pasado ha facturado más de 1 millón de euros." (sobre JuanPe, sin fuente externa) —
  SRT 00:04:48-00:04:52.
- "6.116 visualizaciones." (Instagram) — SRT 00:42:24-00:42:28.
- "Sumamos estas 43.000 visitas... un total de 59.000 visitas." — SRT 00:44:41-00:44:51.
- "La tasa de conversión... oscila entre un 0,05% y un 2%." — SRT 00:46:18-00:46:24.
- "El coste de todo este sistema son unos 250 € en varios [suscripciones] estaríamos
  perdiendo dinero." — SRT 00:47:11-00:47:18.

## Estrategias y acciones aplicables
- [ ] **Comparar este stack (Flux.1/Kling/ElevenLabs/Creatomate/Blotato) contra el propio
  plan de Instagram Reels** (Contenido IA - Instagram Reels - Plan,
  que parte de herramientas gratis: Piper TTS local, tiers gratis de imagen, CapCut,
  `ffmpeg`) — este vídeo confirma con números reales que la vía de pago **no garantiza
  rentabilidad** ni siquiera con casi 60.000 vistas combinadas, lo que refuerza la decisión
  ya tomada de empezar gratis/open-source antes de escalar gasto.
- [ ] **Adoptar el criterio de iterar sobre lo que funciona de verdad** (personajes
  históricos rindieron más) en vez de fijar el nicho de contenido de antemano sin datos.
- [ ] **No repetir el error de monetizar solo por vistas de plataforma**: el vídeo confirma
  que el dinero real está en convertir la atención en una venta propia (infoproducto,
  afiliación), no en el pago de YouTube/TikTok por visualizaciones cortas.
- [ ] **Usar la tasa de conversión declarada (0,05%-2%) como rango de referencia realista**
  al proyectar cualquier plan de contenido propio, en vez de asumir cifras optimistas sin
  base.

## Mi interpretación / crítica
- ⚠️ **Sponsor de Hostinger declarado** — coherente con el patrón ya visto en otros vídeos
  de este canal en la bóveda; la recomendación de VPS/plan concreto (KVM4) debe leerse con
  ese sesgo, aunque el resto del contenido (el pipeline, los resultados) no depende del
  hosting elegido.
- ⚠️ **La cifra de "1 millón de euros facturados" de JuanPe es autodeclarada**, sin ningún
  tipo de verificación externa en el vídeo ni en esta ficha — se registra como
  autopresentación del invitado, no como dato confirmado.
- **Punto a favor real y poco común**: el vídeo no cierra vendiendo el sistema como
  rentable — al contrario, admite pérdida neta a la escala probada. Es una honestidad que
  no se vio en otros vídeos de "hazte rico con IA" ya indexados en la bóveda, y coherente
  con la propia regla «real siempre»: aquí el dato negativo se declara, no se esconde.
- **Límite del caso**: es un solo experimento de pocas semanas, sin control de variables
  (no se compara contra publicar el mismo contenido manualmente, ni contra otros nichos en
  paralelo) — sirve como orden de magnitud, no como benchmark definitivo del formato POV
  automatizado.

## Conexiones
- [[conocimiento/Fuentes/Adrián Sáenz|Adrián Sáenz (fuente)]]
- [[conocimiento/Fichas/Stack Gratis - Contenido con IA (Video-Reels)|Stack Gratis - Contenido con IA (Vídeo/Reels)]] — alternativa gratuita ya evaluada por el usuario.
- [[conocimiento/Notas/2026-09-26 Adrián Sáenz - He Creado Un Canal De YouTube Solo Con Claude|Adrián Sáenz — canal de YouTube solo con Claude]] — mismo canal, mismo patrón de "cadena de producción de vídeo con IA + coste real declarado".

## Preguntas abiertas
- ¿El pivote a "contenido de actualidad/noticias" que sugiere el vídeo al final se llegó a
  probar en algún vídeo posterior del canal? No se verifica aquí.
- ¿Vale la pena adaptar el patrón de 5 escenas (Creatomate) al stack gratuito propio, o el
  plan de Reels ya tiene una estructura de edición distinta y no aplica?

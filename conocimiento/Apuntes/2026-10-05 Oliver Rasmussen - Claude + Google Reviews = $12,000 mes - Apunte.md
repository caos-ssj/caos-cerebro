---
tipo: apunte
clase: video
estado: resumido
tags: [tema/agencia-ia, tema/ventas, tema/negocios, tema/automatizacion]
dominio: conocimiento
resumen: "Agente de Reseñas de Google (entrada $300/mes + upsells) con prospección por brecha de reseñas vs competidor y venta por demo viva; aplicado al embudo de clínicas (prueba 14 días + módulo reseñas/reactivación 6 meses)."
fecha: 2026-10-06
publicado: 2026-10-05
duracion: 19:34
origen: "resumen de IA sobre transcripción ASR (pista `es`) + metadatos yt-dlp (ficha ligera, sin transcripción completa)"
enlace: https://www.youtube.com/watch?v=16t-36TIRE0
enlaces_alt: []
pilar: negocio
aplicado_a: agencia-ia
nivel_confianza: B
fecha_verificacion: 2026-10-06
---

# Apunte - Oliver Rasmussen: "Claude + Google Reviews = $12,000/month"

## Contexto del contenido
- **Vídeo:** canal **Oliver Rasmussen**, publicado **2026-10-05**, duración **19:34**, **10.044 vistas** (snapshot yt-dlp 2026-10-06).
- **Ficha ligera** (decisión del usuario 2026-10-06): sin transcripción completa ni SRT; se guarda solo lo aplicable al escenario actual.
- **Intención comercial declarada:** el vídeo cierra con CTA a su propia habilidad de prompts/comunidad (enlaces en la descripción). Cifras de ingresos de clientes propias **no auditables**.

## Oferta y modelo del autor (lo que nos importa)
| Pieza | Precio |
|---|---|
| Agente de Reseñas Google (puerta de entrada) | **$300/mes**, garantía 30 días sin preguntas |
| Upsell en la misma llamada: Speed-to-Lead | **$200/mes** |
| Upsell: web de alta conversión | **$500 setup** |
| Paquete completo | $500/mes → **$12k/mes = 20 clientes** · ~70 % sube al paquete · margen ~95 % |

- Precio bajo **a propósito**: oferta estandarizada vendible a cientos de negocios; rechaza igualas de $2–5k (10× más difíciles de cerrar y retener).
- **Cifra clave (declarada, no verificada):** clientes pagando desde 2023, ~$10k gastados por dos de ellos.

## Ideas clave
1. **Prospección por dolor cuantificado:** scrape de Google Maps a CSV → nombre, reseñas propias, **reseñas del competidor**, email → limpiar nombres (quitar LLC/S.A.S.) para que no parezca automatizado. El filtro es la **brecha de reseñas tuya vs competidor**, no la intuición.
2. **Venta por demo viva, nunca descripción:** mensaje inicial = *«Hice algo para [negocio], se ve en 10 segundos, ¿te lo mando?»* — sin precio, sin pitch, sin tecnología. El dueño abre una URL con **sus** datos en su propio móvil. El correo de mayor conversión: comparativa de reseñas + *«¿le ayudaría si lográramos que su negocio tenga más reseñas? Preparé un ejemplo, ¿le importa echarle un vistazo?»*.
3. **Cumplimiento anti «review gating»:** el vídeo afirma que Google eliminó **292 millones de reseñas en 2026** por filtrar reseñas negativas *(cifra del vídeo, sin verificar — verificar antes de citarla)*. Diseño conforme: la página **siempre** deja elegir estrellas y llegar a Google; en 1-3 estrellas se **ofrece** contacto previo para arreglar el problema, pero **nunca se bloquea** el enlace de reseña.
4. **Secuencia operativa (3 flujos):** etiqueta «trabajo completado» → espera 2 h → **solo horario laboral 9-7, sin domingos** → SMS → etiqueta «reseña pedida» → espera 2 días → bifurcación (4-5★ pedir reseña + reactivar · 1-3★ aviso al dueño para llamar · sin respuesta → recordatorio final). **Link único por cliente** para trackear quién reseñó. Base previa: subir números y enviar en **lotes de 10** (drip), no todo de golpe.
5. **Reactivación con intervalo por oficio:** limpiezas 30 días · plagas 90 · techos 180 · **dentistas 6 meses** (el propio vídeo lo da).

## Estrategias y acciones aplicables
- [ ] **Pitch de la prueba de 14 días con demo viva**: llevar demo con los datos de la clínica en la primera llamada; nada de describir la tecnología (regla «nunca describir, siempre mostrar URL viva»).
- [ ] **Módulo de reseñas + reactivación 6 meses como upsell** de Clínica v1: el CRM ya tiene al paciente; el trigger sería «consulta atendida» → secuencia por SMS/WhatsApp en **n8n** (no hace falta GoHighLevel).
- [ ] Si se construye, **página anti-gating conforme** (1-3★ ofrecen contacto, nunca bloquean la reseña).

## Mi interpretación / crítica
- **Complementario, no competidor:** ellos entran baratos con reseñas y suben a Speed-to-Lead (= tu Clínica v1 Pro); nosotros entramos con captación (prueba 14 días) y las reseñas serían **nuestro** upsell — mismo embudo en dirección opuesta.
- **Su Speed-to-Lead ($200/mes) es tu oferta actual** — referencia de precio externa para tus planes (Pro CO 349k COP/mes ≈ $86 USD queda muy por debajo).
- **Cifras de ingresos no auditables** ($12k/mes, clientes desde 2023) — declaraciones del autor.
- **Stack:** él usa GoHighLevel (caro) + Vercel; el mismo flujo se replica en **n8n + SQLite** que ya está en producción en la bóveda.

## Conexiones
- [[conocimiento/Notas/2026-09-27 Facundo Corengia - No Vendas Agentes de IA Vende ESTO Con Pruebas|Corengia — vender sistemas]] · [[conocimiento/Apuntes/2026-09-23 Jesus Jauregui - El Secreto de los Gurús de la IA - Apunte|Jauregui — anti-humo]] — mismo pilar negocio.

## Preguntas abiertas
- ¿Es cierta la cifra de **292 M de reseñas eliminadas por Google en 2026** por review gating? (Buscar fuente de Google/imprensa antes de citarla fuera de la bóveda.)
- ¿El módulo de reseñas por SMS es viable en Colombia con las tarifas de WhatsApp Business API / SMS locales al coste asumido?

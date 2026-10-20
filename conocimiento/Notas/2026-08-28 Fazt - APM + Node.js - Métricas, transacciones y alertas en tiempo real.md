---
tipo: conocimiento
clase: video
estado: resumido
tags: [tema/desarrollo, tema/devops, tema/ia, tema/monitoreo, tema/negocios]
dominio: conocimiento
resumen: "- Vídeo: tutorial del canal Fazt (@FaztTech) sobre APM (Application Performance Monitoring) aplicado a un backend Node.js usando ManageEngine Applications Manager (agente + plataforma de monitoreo),…"
pilar: ia
aplicado_a: stack-ia
fecha_verificacion: 2026-09-25
fecha: 2026-09-25
publicado: 2026-08-28
duracion: 15:59
podcast: "Fazt (YouTube)"
fuente: "[[conocimiento/Fuentes/Fazt|Fazt]]"
origen: "extraído por el asistente del vídeo (transcript real de YouTube + verificación web 2026-09-25)"
enlace: https://www.youtube.com/watch?v=_02hrU4GusU
enlaces_alt: ["https://www.manageengine.com/latam/applications_manager/"]
nivel_confianza: B
---

# APM + Node.js: Métricas, transacciones y alertas en tiempo real — Fazt

## Contexto del contenido
- **Vídeo:** tutorial del canal **Fazt** (@FaztTech) sobre **APM (Application Performance Monitoring)** aplicado a un backend **Node.js** usando **ManageEngine Applications Manager** (agente + plataforma de monitoreo), publicado **28-08-2026**, duración **15:59** (12.377 visualizaciones / 176 likes en la captura).
- **Origen de esta ficha:** transcripción real del audio (`Conocimiento/Transcripciones/`, ASR) + descripción oficial + verificación web del producto (2026-09-25). ASR ambiguo en términos (ver notas de la transcripción; p.ej. "Manage Engine/Manas Engine" = ManageEngine, "IPI" = API, "locks" = logs, "Elastip stock" = AWS Elastic Beanstalk, "Cubernetes" = Kubernetes).
- **Contenido patrocinado:** el vídeo es *de facto* un **tutorial patrocinado por ManageEngine**: la descripción abre con el CTA de Applications Manager y de Site24x7 (enlaces con `utm_source=fazt-fso-aug`, campaña de influenciador de YouTube), y el CTA final del vídeo repite el **trial de 30 días**. Ver sección ⚠️.
- **Contexto que importa:** segunda fuente técnica de la bóveda del mismo autor que el entorno AI-en-VPS (2026-08-29). Conecta con el perfil **Automatizador de IA**: monitorear backends/APIs en producción (n8n, bots, APIs propias) es el paso siguiente natural tras "montar y delegar" — sin monitoreo no hay notificación de caída/errores.

## Por qué importa
- Da el **paso a paso verificable** de APM: añadir una biblioteca al código del backend → en envían métricas a una plataforma (peticiones, tiempos, errores, CPU/red, BD) → alertas por umbral. Exactamente aplicable a cualquier API propia en producción.
- Introduce el concepto **APM** y lo que debe resolverse en producción: "no siempre va a ser un solo cliente... se va a tener que responder a varios al mismo tiempo" — mentalidad de operaciones, no solo de desarrollo.
- Alerta concreta de seguridad/gestión: la **clave de licencia** del agente es "la forma en la que se pueden conectar a su plataforma... [la que permite] enviar los datos de su aplicación" — coherente con la política de la bóveda (secretos en `.env`, nunca en notas).
- Complementa la nota [[conocimiento/Notas/2026-08-29 Fazt - El Entorno de Desarrollo con IA que Nadie te Enseña|Fazt — entorno IA en VPS]]: monitorizar (+ alertas) el backend que ese mismo entorno despliega.

## Ideas clave (timestamps del transcript real)
1. **Qué es APM (00:00–00:54):** "es muy importante que en algún momento aprendan a monitorizarlos [los proyectos backend en producción]". APM = "añadir una biblioteca extra dentro de tu proyecto de backend, de tal forma que este se empieza a monitorizar en cada acción", es decir, cada petición, si el servidor está caído o si hay consumo extra en CPU o recursos de red. Sencillo de añadir pero poco conocido ("no muchos lo conocen").
2. **Cómo funciona (00:54–02:07):** en producción hay muchos clientes pidiendo al server a la vez → necesitas monitorizar errores/caídas. La vía básica son los **logs** (registros en archivo del servidor); la vía avanzada y fácil es "**delegar el trabajo de monitoreo del rendimiento de la aplicación a una plataforma de terceros**" (ManageEngine Applications Manager). La biblioteca hace que "nuestro servidor se pueda comunicar con su plataforma": "cualquier petición que se hace a nuestro servidor se va a registrar en su plataforma", sin revolver archivos en el VPS.
3. **ManageEngine / Application Manager (03:16–04:17):** ManageEngine es "la plataforma entera enfocada en operaciones de IT" (monitoreo de todo tipo, seguridad, analíticas). **Applications Manager** monitoriza aplicaciones, "se integra con más de 150 tecnologías y podemos tener una perspectiva basada en IA incluso". **Dos versiones:** Professional ("para empresas pequeñas o medianas... monitorizar hasta 500 aplicaciones en función de carga") y Enterprise (mucho más: monitoreo distribuido, failover, escala a miles — verificado en manageengine.com). Trial de **30 días gratis** (self-hosted on-premise: "esta aplicación viene en dos versiones… vamos a utilizar profesional").
4. **Instalación (04:17–05:12):** se instala como aplicación local o en servidor (disponible para Windows y Linux); el instalador ejecuta la plataforma en el **puerto 9090**; tras registrar usuario/contraseña se entra al panel.
5. **API de ejemplo con Cursor (05:12–06:35):** crea un proyecto "e-commerce API" con un agente de IA (Cursor): "crea una REST API para un e-commerce con productos, categorías, usuarios y demás datos" + seed de datos + documentación con **Swagger**. Muestra el patrón moderno: *pedir a un agente que genere la app y el test* en vez de escribirla a mano.
6. **Conexión de la app con APM (06:35–08:39):** en el panel → **APM Insight** ("monitor de APM") → se elige el lenguaje (**Node.js**). Pasos de la guía: (a) descargar el **agente** (aplicación que se une a tu backend para comunicarlo con la plataforma), (b) `npm install <ruta-del-agente>` desde la terminal, (c) añadir **una línea de importación** al inicio del código — con Cursor: "añade esta línea de código para monitorizar el proyecto usando ManageEngine Application Manager" (o "pasarle la URL porque esto está en el localhost… cursor puede navegar aquí, puede leer el contenido y puede terminar de configurarlo"). Con TypeScript el import es distinto (import vs require).
7. **Archivo de configuración y clave de licencia (08:39–09:19):** se descarga un archivo de configuración (se pasa al agente de IA) y una **clave de licencia**. ⚠️ Fazt avisa: "esta clave deben mantenerla segura o no la deben compartir porque principalmente es la forma en que se pueden conectar a su plataforma y... enviar los datos de su aplicación a Application Manager" (también se puede cambiar).
8. **Métricas y análisis (09:19–10:46):** tras reiniciar la API, el panel APM muestra métricas en tiempo real. Ejemplo del vídeo: **tiempo de respuesta promedio 8 ms**, cantidad de peticiones y "un 5,2% de error", desglose de **errores 400 y 500**, y **throughput** ("la salida de datos... qué tan rápido sirve el contenido"). "Lo bueno es que tenemos el tiempo, por lo que… podríamos decir a la gente que revise en ese momento estos logs" — correlación temporal entre métrica y logs.
9. **Transacciones (10:46–11:42):** vista de operaciones por ruta del backend y "ver individualmente cuánto tiempo responde cada una" — "cuando tengan una aplicación real... esta es una medición que vale mucho la pena porque podrían reducir el tiempo de respuesta de alguna ruta que es importante, como rutas de pagos de carritos o de reservas de productos". Los **traces** (seguimientos) son los logs de operaciones (p.ej. "un 401... un post en el login", producto inexistente).
10. **Excepciones, mapa de servicios y BD (11:42–12:26):** módulo de excepciones (mensajes lanzados por el backend) y mapa de servicios (instancias). Monitoreo de operaciones de BD: quedó vacío porque el ejemplo usa **SQLite** (BD de archivo); los controladores de APM soportan BP que funcionan en red: "postgres SQL, DB2, SQL Server, las más populares" (verificado: sondeos a nivel de BD para consultas lentas).
11. **Alertas y umbrales (12:26–13:27):** "configurar alertas a partir de un historial o configurar alguna a partir de un umbral, por ejemplo si ocurre un error o están recibiendo demasiadas peticiones". En "umbrales asociados para atributos" se asocian umbrales a atributos (p.ej. **tiempo de respuesta** o **utilización de CPU**) y se lanzan notificaciones al superarse. En "acciones" se pueden invocar comandos cuando una condición es crítica.
12. **Más métricas y opciones (13:27–14:06):** se pueden añadir más umbrales (consumo de red, ancho de banda, **disponibilidad**): "si su aplicación cae, ustedes van a recibir una notificación". También **grupos de monitoreo** y los **controladores** (los programas que conectan las apps con la plataforma).
13. **Tecnologías y entornos compatibles (14:06–14:49):** no solo backend: "también puede ser una aplicación de frontend que tenga backend ejecutando, por ejemplo **Next.js**". Soportados: **Koa, hapi.js, Node** con bibliotecas como Express; las BD soportadas para monitoreo de operaciones; y entornos de ejecución "en **AWS Elastic Beanstalk**, en Docker o en **Kubernetes** incluso" (coherente con manageengine.com: Amazon Cloud, Kubernetes, OpenShift).
14. **Para qué sirve APM en producción (14:49–15:26):** "añadir una biblioteca dentro del código... a partir de allí se van a empezar a enviar métricas... va a ayudar a tomar acciones sobre qué peticiones necesitan mejorarse o si se cae el proyecto o pasa algo con tu backend […]". Cierre: CTA del trial de 30 días (enlace en descripción y comentario anclado).

## Frases verificadas (verbatim)
- "Es muy importante que en algún momento aprendan a monitorizarlos [los proyectos backend en producción]." (00:04–00:07)
- "APM... se trata básicamente de añadir una biblioteca extra dentro de tu proyecto de backend, de tal forma que este se empieza a monitorizar en cada acción." (00:10–00:16)
- "En producción puede que haya muchos clientes... se va a tener que responder a varios al mismo tiempo." (01:11–01:16)
- "Delegar el trabajo de monitoreo del rendimiento de la aplicación a una plataforma de terceros." (01:46–01:50)
- "Esta biblioteca nos sirve para que nuestro servidor pueda comunicarse con su plataforma. De esa forma cualquier petición que se hace a nuestro servidor se va a registrar en su plataforma." (02:18–02:27)
- "Esta clave deben mantenerla segura o no la deben compartir, porque principalmente es la forma en la que se pueden conectar a su plataforma." (09:00–09:07)
- "Cuando tengan una aplicación real... ustedes podrían reducir el tiempo de respuesta de alguna ruta que es importante, como pueden ser rutas de pagos de carritos o de reservas de productos." (11:04–11:19)
- "Si su aplicación cae, ustedes van a recibir una notificación." (13:37–13:41)
- "Te va a ayudar a tomar acciones sobre qué peticiones necesitan mejorarse o si se cae el proyecto o pasa algo con tu backend, te puede notificar sin la necesidad de que estés pendiente." (14:59–15:07)
- (Todas extraídas del transcript real, vídeo 28-08-2026; ver Transcripción/SRT para el contexto completo.)

## ⚠️ Sección patrocinada / intencionalidad (verificado 2026-09-25)
- **Patrocinio de ManageEngine (CTE confirmado):** la descripción empieza con promoción directa de **ManageEngine Applications Manager** y de **Site24x7** (con enlaces referidos `utm_source=fazt-fso-aug`, tipología de campaña de influenciador YouTube), y el vídeo es un tutorial de punta a punta de ese producto con **trial gratis de 30 días** como CTA principal (repitiéndose al cierre y "enlace en el comentario anclado"). Tratar el vídeo como **publicidad educativa**, no como comparativa neutral de herramientas APM (no menciona alternativas tipo Datadog/New Relic/Prometheus).
- **Fazt, mismo sesgo que en su otro vídeo:** beneficio indirecto para su negocio (canal, asesorías en fazt.dev y contenido propio). El patrón de "pedirle a un agente de IA (Cursor) que genere la API" refuerza también su línea editorial de agentes IA.
- **Afirmaciones del producto a contrastar:** "más de 150 tecnologías", "perspectiva basada en IA", "500 aplicaciones en Professional", "trial 30 días" son datos del fabricante (verificados de forma cruzada en manageengine.com, 2026-09-25), no datos objetivos de mercado.

## Estrategias y acciones aplicables
- [ ] **Monitorear APIs/backends propios en producción** (perfil Automatizador de IA: n8n, bots, MiniApp Lead-Capture, Caos_System): decidir entre APM comerciales (ManageEngine, 30 días trial) y alternativas open source (Prometheus/Grafana) según escala y presupuesto.
- [ ] **Prueba real de ManageEngine:** usar el trial de 30 días en un backend Node/Express con una API real para validar alertas por umbral (tiempo de respuesta, CPU, disponibilidad) antes de decidir.
- [ ] **Guardar la clave de licencia como secreto** (`.env` / gestor de secretos, nunca en la bóveda), siguiendo la regla de seguridad de la bóveda.
- [ ] **Usar el mismo flujo de trabajo con agentes IA** (generar la API, el seed y el test pidiéndolo a Cursor/Claude) para acelerar pruebas comparativas de herramientas de monitoreo.
- [ ] **Definir las rutas críticas a vigilar primero** (pagos, reservas, login) y configurar alertas específicas en lugar de monitorizar todo por igual.

## Mi interpretación / crítica
- **Valor real:** es el capítulo técnico que faltaba: **monitoreo y alertas** del backend que la nota "entorno IA en VPS" despliega. El ejemplo de la clave de licencia es una buena práctica de seguridad real (los agentes de APM necesitan credenciales para reportar a la plataforma). El CTA de "pedirle a un agente que genere la app + el test" es un patrón moderno de desarrollo reutilizable.
- **Sesgo por diseño:** el vídeo es publicidad de ManageEngine; no compara con Datadog, New Relic, Sentry, Prometheus ni log platforms (la bóveda debe completar la comparativa por su cuenta si decide instrumentar). La recomendación de APM "comercial" para pymes no es neutral.
- **Limitación práctica señalada por el propio vídeo:** el monitoreo de BD no aplica a SQLite (BD de archivo) — importante para proyectos ligeros/single-file; y la versión gratuita es un trial, no un tier free persistente (gestión de costos al expirar).
- **Conexión con el patrón Automatizador de IA:** la alerta por umbral ("se cae → notificación") es exactamente el tipo de automatización que la bóveda documenta como valor para clientes (monitoreo reactivo sin intervención humana) — el mismo principio del bot de Telegram de Fazt en el vídeo anterior.

## Conexiones
- [[conocimiento/Fuentes/Fazt|Fazt]] (ficha fuente: Jesús Napa, fazt.dev, fxCode)
- [[conocimiento/Notas/2026-08-29 Fazt - El Entorno de Desarrollo con IA que Nadie te Enseña|Fazt — entorno de desarrollo IA en VPS]] (mismo autor; aquí se monitoriza lo que allí se despliega)
- [[conocimiento/Notas/2026-07-08 Rodolfo Carpintier - El Gurú de los Negocios (Webpositer)|Rodolfo Carpintier]] (operación/sistematización del software como negocio — contexto del "por qué monitorizar")

## Preguntas abiertas
- ¿Completar la comparativa de herramientas APM para proyectos del perfil Automatizador de IA (ManageEngine vs Prometheus/Grafana vs Sentry vs Datadog) en una ficha técnica aparte?
- ¿Valorar instrumentar un backend real de la bóveda/repo con APM (mínimo alertas por caída/tiempo de respuesta) como evidencia de trabajo "monitoreo en producción"?
- ¿Separar el frontmatter `enlaces_alt` del índice, o mantener el enlace oficial del producto citado (ManageEngine) como referencia?
- ¿Esta ficha y la del entorno VPS deberían agruparse como "hilo Fazt — infraestructura/agentes" para facilitar la consulta futura?

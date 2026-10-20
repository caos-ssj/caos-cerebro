---
tipo: conocimiento
clase: sintesis
estado: activo
tags: [tema/ia, tema/automatizacion, tema/devops]
dominio: conocimiento
resumen: "Composición de 29 pares verificados de ocho notas fuente. No propone eliminar proveedores externos: propone conservar control operativo, económico y de recuperación donde la dependencia afectaría el…"
pilar: ia
aplicado_a: stack-ia
fecha: 2026-09-29
fecha_verificacion: 2026-09-29
origen: "composición asistida a partir de 29 pares verificados del eje E2; revisión de citas en preguntas-verificadas.jsonl y notas fuente. No se ejecutó una sesión humana cronometrada de 90 min."
nivel_confianza: B
eje: "E2-Automatizar para no depender de terceros"
---

# Síntesis E2 — Automatizar para no depender de terceros

> Composición de 29 pares verificados de ocho notas fuente. No propone eliminar proveedores externos: propone conservar control operativo, económico y de recuperación donde la dependencia afectaría el servicio.

## Tesis

**La autonomía útil no consiste en autoalojarlo todo: consiste en elegir conscientemente qué delegar, tener observabilidad y salidas, proteger credenciales, y evitar que la arquitectura crezca más rápido que la carga real.**

## Mapa de cinco conceptos

1. **Elegir infraestructura según coste y carga, no por prestigio.** Un VPS convierte parte del gasto en coste mensual fijo y consolida servicios (FZ-009); la guía de Sáenz describe una sola máquina para varias piezas (CV-007), aunque el ASR de ese tramo confundió «VPS» con «UPS». La advertencia de Fazt es igualmente importante: un montaje multiagente puede ser excesivo para un desarrollador con un proyecto y un cliente (FZ-014). En el stack propio, no migrar por novedad es una decisión de autonomía, no inacción.
2. **Delegar solo cuando la coordinación manual sea el cuello de botella.** Herdr ofrece persistencia, estado y comunicación de agentes según las demostraciones (FS-001/FS-007); Pi y Hermes cubren casos distintos y no invalidan por sí solos la decisión local de usar terminales paralelas (FS-003/FS-006, FZ-013/014). El criterio de adopción debe ser ahorro medido de coordinación, no número de agentes.
3. **La observabilidad reduce dependencia de la revisión manual.** Logs locales son una base; alertas externas pueden avisar de caída y latencia (FZ-001/002). La herramienta elegida depende de requisitos y coste: una demo patrocinada no es comparativa neutral (FZ-003). La aplicación viva del vault es la monitorización con Uptime Kuma, con alerta Telegram todavía pendiente de configurar en Kuma.
4. **Seguridad y continuidad son parte de la autonomía.** Proteger claves de integración y no compartirlas (FZ-004); reducir exposición del servidor con usuario no-root, firewall y acceso limitado por VPN según el contexto (FZ-010). La bóveda ya mantiene credenciales fuera de las notas. Añadir capas nuevas también introduce mantenimiento y puntos de fallo.
5. **Las integraciones deben evitar trabajo repetido, no crear acoplamiento invisible.** MCP permite conectar herramientas como Notion o Metricool a un flujo de agente (FS-004, RV-001/003); el OAuth y los límites del plan forman parte del funcionamiento, no son detalles menores (RV-002/003). Mantener instrucciones, errores y alternativa manual documentados hace que un cambio del proveedor no deje el proceso opaco.

## Aristas

- **E6 — cadena de producción:** la instrumentación debe medir coste y fallos de cada etapa antes de escalar agentes.
- **E1 — monetización:** elegir infraestructura solo si reduce coste de entrega o habilita un servicio que se pueda vender y mantener.
- **E5 — hábitos:** revisar el estado del sistema, con criterios y alertas, evita reaccionar solo después de una caída.

## Antítesis

- Autoalojamiento no equivale automáticamente a menor coste total: también consume horas de operación.
- Un orquestador no aporta valor si todavía no hay concurrencia que lo justifique.
- Una demo de APM patrocinada no prueba superioridad frente a alternativas.
- No poner tokens, claves ni secretos en notas, prompts públicos o repositorios.

## Aplicación al stack

La decisión actual —n8n/CRM en el stack propio, Herdr como launcher/tablero principal y Uptime Kuma para monitoreo— es consistente con el criterio de carga presente. El usuario eligió migrar el launcher a Herdr; zellij queda como fallback. La utilidad en tareas simultáneas todavía no está medida. Registrar disponibilidad, latencia, fallos, tiempo de recuperación y coste de mantenimiento.

## Repaso de recuperación

1. ¿Qué evidencia justificaría migrar de terminales paralelas a un orquestador?
2. ¿Qué señales debe medir un monitor además de «está encendido»?
3. ¿Qué coste operativo añade el autoalojamiento?
4. ¿Cómo se preserva la continuidad si OAuth o un MCP deja de funcionar?
5. ¿Por qué un enlace patrocinado no basta para escoger una plataforma?

## Trazabilidad

Pares del eje: CV-010/012, FZ-001…006/008…014, CV-006/007, FS-001/003/004/006/007, SF-006, JG-003, RV-001/002/003, MG-004/005. CV-006 mantiene la aclaración de Claude confirmada en la guía primaria; el SRT escribe «Cloud» en el tramo citado. CV-007 conserva una cita ASR con «UPS», por lo que la lectura corregida no debe presentarse como literal.

## Conexiones


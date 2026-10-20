---
tipo: ficha
estado: activo
tags: [javascript, n8n, gap, 2026]
fecha: 2026-10-03
dominio: automatizacion
resumen: "Gap P1 de JavaScript en n8n: 1 workflow real completado con nodos JS + documentación"
aplicado_a: stack-ia
---

# JavaScript para n8n

> **Gap P1** declarado en `Tarifas y Mercado 2026`: hoy solo fluimos con Python en n8n; el único bloqueo de ````javascript```` impide completar workflows que usan nodos JS.
> **Objetivo:** completar 1 workflow real con nodos JavaScript y documentación.

## Estado actual
- **n8n versión:** 2.8.4 self-host
- **Puerto por defecto:** `:5678` (pendiente saneamiento, Área 7 · P0)
- **Último nodo JS usado:** nunca — es el gap

## Pasos para cerrar el gap
| Paso | Acción | Hecho = |
|---|---|---|
| 1 | Abrir n8n en `http://localhost:5678` | Panel cargado |
| 2 | Crear un workflow nuevo | Canvas en blanco |
| 3 | Añadir un nodo **Function** | Configurar `javascript` como lenguaje |
| 4 | Escribir una pequeña función `javascript` que retorne un objeto JSON | `{"test": true, "hora": new Date().toISOString()}` |
| 5 | Desplegar y ejecutar el workflow | Ejecución exitosa, output en consola |
| 6 | Capturar captura de pantalla del workflow terminado + output | Documentación en la ficha |

## Evidencia (para marcar [x])
- [ ] Captura de workflow con nodo Function en JavaScript
- [ ] Output de ejecución en consola
- [ ] Comentario en la ficha con lección aprendida

## Lección aprendida (después de completar)
> *Breve reflexión sobre qué bloqueo encontró y cómo superarlo. Sirve para futuros gaps.*
# caos-cerebro · [English](README.md) · [Español](README.es.md)

AI QA & Agent Evaluation Engineer — parte de Proyecto CAOS (proyectos personales y demos, no despliegues de clientes).

Base de conocimiento pública con búsqueda y acceso MCP.

## Links

[Portfolio](https://yqx.dnx.mybluehost.me/portfolio/) · [Email](mailto:braynerssj26@gmail.com) · [WhatsApp](https://wa.me/573219253256) · [LinkedIn](https://www.linkedin.com/in/brayner-jaime/) · [GitLab](https://gitlab.com/braynerssj26/caos-cerebro)

## Qué contiene

Memoria en archivos Markdown para agentes, con 83 notas y 199 pares de preguntas y respuestas con su procedencia. La búsqueda combina un índice de resúmenes y BM25; un servidor MCP expone búsqueda y lectura, y también hay una API HTTP.

## Primeros pasos

Requiere Python 3.10 o posterior. La búsqueda y las evaluaciones usan la biblioteca estándar; el servidor MCP y la API necesitan las dependencias de `make venv`.

```bash
python3 tools/buscar.py "¿cómo vender sin presionar?"
make eval
make check
```

## Evidencia y límites

La evaluación documentada el 10 de noviembre de 2026 usó 188 preguntas: el método híbrido encontró la nota correcta en primera posición en 167 y entre las tres primeras en 186. Los parámetros se eligieron con esas mismas preguntas; no es una validación independiente. Consulta la [documentación en inglés](README.md) para metodología, licencias y configuración MCP.

---

*Personal project; test data; not a client deployment.*

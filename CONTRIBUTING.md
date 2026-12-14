# Cómo trabajamos en este repositorio

1. **Issue.** Cada tarea empieza como un issue (plantilla «Tarea») asignado a una persona.
2. **Rama.** Una rama por issue: `rol/descripcion-corta`, por ejemplo `interfaz/barra-lateral` o `llm/manejo-errores`.
3. **Commits pequeños** y con mensajes en presente: `Añadir botón de borrar historial`.
4. **Pull request** hacia `main`, enlazando el issue (`Closes #3`) y rellenando la plantilla.
5. **Revisión.** Otra persona del equipo lee el código, lo prueba y aprueba o pide cambios.
6. **Merge** cuando está aprobado y `pytest` pasa.

## Código escrito con asistentes de IA

Se puede (y se recomienda) usar Copilot, Claude o ChatGPT, con tres reglas:

- **Lo entiendes antes de hacer commit.** Si no sabrías explicarlo en la revisión, no entra.
- **Commits pequeños**: un cambio grande generado de golpe es imposible de revisar y de deshacer.
- **Dilo en el PR**: marca la casilla «He usado un asistente de IA» y explica qué parte.

## Secretos

La clave va en `.env`. Nunca en el código, en un issue, en un PR ni en una captura. Si se sube por error, avisad al profesor enseguida: hay que anularla y crear otra.

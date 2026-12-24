# E1-04 · Editores de texto con documentos largos

## Contexto

Los editores de texto enriquecido en el navegador se sienten fluidos con documentos cortos. Cuando el documento crece y la app lo convierte completo a otro formato, como Markdown, en cada cambio, escribir empieza a trabarse. Si para evitarlo se convierte menos seguido, se corre el riesgo de perder lo último que se escribió.

## Qué queremos

Saber a partir de qué tamaño un editor como Tiptap se empieza a trabar al convertir a Markdown en cada cambio, también en computadoras lentas. Y qué estrategias de conversión y guardado lo evitan sin perder lo escrito, aunque se cierre la pestaña.

## Para empezar

- Tiptap y su extensión de Markdown.
- El panel de rendimiento de las DevTools de Chrome y su opción para hacer más lenta la CPU.
- `requestIdleCallback` y Playwright.

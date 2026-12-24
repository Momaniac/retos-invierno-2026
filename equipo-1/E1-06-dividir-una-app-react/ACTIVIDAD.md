# E1-06 · Dividir el código de una app de React

## Contexto

Una app de React que importa todas sus pantallas de golpe tiene una primera carga pesada, y en computadoras modestas o con conexiones lentas se nota. Cargar cada pantalla cuando se necesita ayuda, pero trae sus propios problemas: pantallas en blanco, errores cuando no hay red y cambios en lo que hace cada pantalla.

## Qué queremos

Saber cuánto baja la carga inicial de una app con pantallas pesadas (tablas, mapas, gráficas) al pasar a carga por pantalla, qué técnicas y herramientas hay para dividir y analizar el código, y qué trampas tiene. Y cómo hacerlo paso a paso sin romper nada.

## Para empezar

- `React.lazy` y `Suspense`.
- Vite y analizadores de bundles como rollup-plugin-visualizer.

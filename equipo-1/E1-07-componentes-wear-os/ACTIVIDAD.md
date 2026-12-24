# E1-07 · Componentes accesibles para relojes Wear OS

## Contexto

En un reloj la pantalla es chica, redonda o cuadrada, y mucha gente usa letra grande o lector de pantalla. Las apps suelen rehacer sus botones y avisos en cada pantalla, y la accesibilidad se queda en el camino.

## Qué queremos

Un conjunto de piezas reutilizables para Wear OS hechas con Compose: botones de sí y no, respuestas rápidas, un patrón de vibración y un aviso en pantalla. Que cada pieza haga una sola cosa, no dependa de la pantalla que la usa y funcione con lector de pantalla, letra grande y pantallas redondas y cuadradas. También queremos saber qué no se puede comprobar en el emulador.

## Para empezar

- Compose para Wear OS y las guías de accesibilidad de Wear OS.
- El emulador de Android Studio y Android Lint.

## Cuidados

Las piezas no piden permisos ni red, y no guardan ni mandan datos de salud.

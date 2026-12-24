# E1-05 · Casos de prueba para optimizadores de rutas

## Contexto

Quien planea visitas a varias ciudades necesita un orden de paradas y un costo de viaje confiables: gasolina, casetas y hospedaje. Los optimizadores de rutas dan resultados distintos y es difícil saber cuál se equivoca. Hacen falta casos de prueba que cualquiera pueda repetir.

## Qué queremos

- Una implementación de referencia, sencilla y comprobable: distancia entre puntos, horarios, un circuito que sale de una sede y regresa a ella, y viáticos con parámetros (gasolina por distancia y rendimiento, casetas y hospedaje por noche).
- Casos de prueba guardados como datos, para correrlos contra cualquier otro optimizador.
- Qué debería cumplir cualquier optimizador para que se pueda confiar en él.

## Para empezar

- La fórmula de Haversine.
- Los métodos de vecino más cercano y 2-opt.

## Cuidados

Solo lugares inventados o públicos, y que se diga cuáles son.

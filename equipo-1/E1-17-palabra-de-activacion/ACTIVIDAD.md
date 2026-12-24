# E1-17 · Palabra de activación propia

## Contexto

Un asistente de voz que escucha todo el tiempo gasta batería y procesador, y se activa cuando no debe. Un detector de palabra de activación ligero puede escuchar solo su nombre. Hoy se puede entrenar uno propio con voces sintetizadas, pero hay que medir cuántas veces se activa por error.

## Qué queremos

- Un detector entrenado con openWakeWord para una palabra de prueba que tú elijas, con voces sintetizadas, documentado para que otra persona lo repita.
- Qué tan bien detecta con voces distintas a las del entrenamiento, y qué tan seguido se activa por error con plática, televisión y palabras parecidas.
- Si conviene más el detector o buscar la palabra en el texto que transcribe Whisper: aciertos, activaciones falsas y uso de procesador.

## Para empezar

- openWakeWord.
- Whisper y whisper.cpp.

## Cuidados

- La plática y la televisión de fondo salen de conjuntos con licencia que lo permita.
- Lo que entregues no lleva grabaciones de personas.

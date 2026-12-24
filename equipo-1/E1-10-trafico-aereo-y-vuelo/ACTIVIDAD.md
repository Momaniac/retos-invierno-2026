# E1-10 · Tráfico aéreo y condiciones para volar un dron

## Contexto

Con los receptores ADS-B que comparten voluntarios se puede ver casi en vivo qué aviones pasan cerca, pero la cobertura cambia mucho de una región a otra y los datos llegan con retraso. Quien vuela un dron también necesita saber el viento, la lluvia, las nubes, las horas de luz y qué tan cerca está de un aeródromo. Esa información existe, pero está repartida.

## Qué queremos

- Qué tan bien se ven los aviones en distintas ciudades de México y a distintas horas, con varias fuentes públicas, y qué permite cada una: uso comercial, crédito y límites.
- Un servicio de solo lectura que reciba un punto y un radio y devuelva los aviones cercanos, con su fuente y la antigüedad del dato.
- Un revisor que junte aviones, viento, lluvia, nubes, horas de luz y distancia a aeródromos y helipuertos, y conteste «se puede ir», «no se puede» o «falta un dato», con el porqué, a partir de las reglas de la NOM-107-SCT3-2019.
- Qué haría falta para una antena receptora propia de 1090 MHz y qué dice la ley mexicana sobre recibir ADS-B y homologar el receptor.

## Para empezar

- OpenSky, adsb.lol y adsb.fi.
- Reportes METAR de los aeropuertos y pronósticos del Servicio Meteorológico Nacional.
- La NOM-107-SCT3-2019 y la información pública de la AFAC.

## Cuidados

- No se vuela, no se compra y no se transmite nada. Se respetan los límites de pedidos de cada fuente.
- Se filtran los aviones militares y de gobierno, no se muestran dueños y no se sigue a un avión en particular.
- El revisor nunca autoriza un vuelo: decide el piloto. Si falta un dato, no se sale.
- Lo legal se trata como pregunta para la autoridad, no como respuesta.

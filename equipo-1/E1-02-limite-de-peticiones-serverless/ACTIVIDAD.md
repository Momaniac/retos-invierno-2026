# E1-02 · Limitar peticiones en funciones serverless

## Contexto

En las funciones serverless no hay un servidor que dure: cada petición puede caer en una instancia distinta. Por eso un contador en memoria no sirve para limitar peticiones, y un script o una cuenta robada pueden sacar muchos datos en poco tiempo. En los planes gratuitos las opciones son todavía más limitadas.

## Qué queremos

- Entender por qué un contador en memoria no basta en serverless.
- Qué opciones gratuitas hay para limitar peticiones: sus límites, la latencia que agregan y qué datos salen y hacia dónde.
- Un módulo que limite por usuario y por ruta, que se pueda prender y apagar, que con el límite apagado la app se comporte igual que sin él y que no guarde el correo del usuario en claro.

## Para empezar

- Algoritmos de ventana deslizante y de cubeta de fichas (token bucket).
- La respuesta HTTP 429 y el encabezado `Retry-After`.
- Una app mínima en Next.js o similar para probarlo.

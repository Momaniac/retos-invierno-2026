# E2-03 · Buscar en documentos aunque pregunten con otras palabras

## Contexto

Buscar por palabras falla cuando la persona pregunta con palabras distintas a las del documento. La búsqueda por significado resuelve parte de eso, pero también se equivoca, y combinar las dos no siempre ayuda. En español hay menos pruebas publicadas que en inglés.

## Qué queremos

Saber qué combinación de modelo de embeddings, reordenamiento de resultados y buscador encuentra mejor el párrafo correcto en documentos en español, cuánto tarda, cuánto espacio ocupa y qué pasa cuando la respuesta no está en ningún documento. También si combinar la búsqueda por palabras con la búsqueda por significado de verdad mejora. Y tener un servicio para agregar, buscar y borrar documentos que diga de qué documento y de qué parte sale cada resultado.

## Para empezar

PostgreSQL con pgvector, Qdrant, Meilisearch y OpenSearch, más modelos de embeddings en español o multilingües y modelos para reordenar resultados. Como documentos sirven textos públicos en español, como leyes, manuales y normas.

## Cuidados

- Lo que montes corre solo en tu computadora. No lo abras a internet.

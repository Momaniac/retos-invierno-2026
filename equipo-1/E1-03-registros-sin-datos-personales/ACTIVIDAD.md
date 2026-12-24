# E1-03 · Registros que no filtran datos personales

## Contexto

Para saber cuándo falla una app hay que registrar lo que pasa. Muchos servicios gratuitos de observabilidad se llevan esos registros a otro país. Si en un registro se cuela un correo, un teléfono, una CURP o un RFC, el dato personal sale sin que nadie lo haya decidido.

## Qué queremos

- Qué opciones gratuitas de observabilidad (errores, registros y alertas) hay para una app en un plan gratuito serverless: límites, retención, qué datos salen, hacia dónde y cómo se conectan.
- Un registrador estructurado que borre los datos personales antes de escribir y que nunca truene, reciba lo que reciba.
- Qué conviene registrar en una API típica, qué nunca, y cómo comprobarlo.

## Cuidados

Solo datos inventados: correos, teléfonos, CURP y RFC ficticios.

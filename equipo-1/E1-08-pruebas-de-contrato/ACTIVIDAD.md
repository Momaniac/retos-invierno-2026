# E1-08 · Pruebas de contrato entre clientes y un servidor

## Contexto

Cuando dos clientes escritos en lenguajes distintos hablan con el mismo servidor, cada uno interpreta la API a su manera. Las diferencias se descubren tarde, cuando algo ya falló. Las pruebas de contrato buscan que todos hablen igual y que se note en cuanto uno se aparta.

## Qué queremos

- Un contrato que describa cada intercambio con su petición y su respuesta, y una forma de validarlo.
- Un servidor falso que conteste según el contrato.
- Dos clientes mínimos, uno en Kotlin y otro en TypeScript, con sus pruebas del contrato.
- Que cambiar un campo del contrato haga fallar a los dos.
- Qué herramientas y enfoques de pruebas de contrato existen.

## Para empezar

- Pact, JSON Schema y OpenAPI.
- JUnit y `node:test`.

## Cuidados

El servidor falso escucha solo en la propia computadora.

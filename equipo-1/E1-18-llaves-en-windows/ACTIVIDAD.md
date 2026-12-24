# E1-18 · Guardar llaves de cifrado en Windows

## Contexto

Una app de escritorio que guarda datos sensibles, como contraseñas, tokens o datos biométricos, necesita una llave de cifrado. Si la llave queda en claro en un archivo, quien copie el archivo se lleva todo. Windows ofrece varias formas de protegerla, y cada una protege cosas distintas.

## Qué queremos

- Comparar DPAPI, Windows Hello y TPM para guardar una llave desde Node.js: qué protege cada uno y qué no, si pide rostro, huella o PIN, si sirve sin conexión y qué pasa al cambiar la contraseña.
- Un prototipo en Node que cree, lea y borre una llave con la opción recomendada, sin pasar la llave por la línea de comandos.
- Comprobar que el archivo guardado no trae la llave en claro, que otra cuenta de Windows no puede abrirla y qué pasa si se copia a otra computadora.
- Qué opción usar en una app real y cuáles son sus límites.

## Para empezar

La documentación de Microsoft sobre DPAPI, Windows Hello y TPM.

## Cuidados

Ninguna llave, real o de prueba, va en lo que entregues.

# E1-01 · Validar archivos por su contenido

## Contexto

Muchas apps aceptan archivos que suben las personas y confían en la extensión o en el tipo que declara el navegador. Basta cambiarle el nombre a un archivo para engañarlas. El problema llega hasta lo que procesa ese archivo después, incluida una IA que lo lea.

## Qué queremos

Una forma de saber qué es de verdad un archivo antes de procesarlo, a partir de su contenido: PDF, documentos de Word nuevos y viejos, JPEG y PNG. Que rechace lo vacío, lo incompleto, lo que no está permitido y lo que no coincide con lo declarado, y que diga por qué. Que no tenga que leer el archivo completo para decidir.

## Para empezar

- Firmas de archivo («magic numbers») y dónde están documentadas.
- La estructura de un DOCX (un zip con las partes de Word) y la de un DOC (contenedor OLE).
- Bibliotecas como file-type o libmagic.

## Cuidados

Solo archivos de muestra sintéticos. Ningún documento real de personas.

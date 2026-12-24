# E1-09 · La imagen real de un lugar desde satélite

## Contexto

Pedir la foto real más reciente de un lugar parece sencillo. En la práctica hay que encontrar el lugar por su nombre, elegir la fuente correcta, saber de cuándo es la imagen y si las nubes tapan justo la parte que interesa. Muchos visores mezclan fechas o rellenan huecos y lo presentan como si fuera una sola foto.

## Qué queremos

- Un servicio de solo lectura que reciba un nombre de lugar o unas coordenadas y una fecha, y devuelva el recorte real más reciente, con su fecha, hora, fuente y créditos.
- Que mida las nubes en el recorte pedido y no en toda la escena, y que diga «no hay imagen clara» en vez de inventar.
- Que pase del nombre al lugar con un catálogo de municipios de México y pregunte cuando hay dos con el mismo nombre.
- Que compare cómo cambió un terreno entre fechas con índices de vegetación, agua y zonas quemadas, y que diga qué se puede afirmar y qué no.
- Cómo se comporta con muchos pedidos y cuando falta internet.

## Para empezar

- Sentinel-2 y su capa de clasificación de escena, y GOES-19 visible e infrarroja.
- Earth Search, Copernicus Data Space Ecosystem, Microsoft Planetary Computer, Landsat del USGS y NASA GIBS.
- Sentinel-2A tiene operación anunciada hasta el 31 de diciembre de 2026.

## Cuidados

- Solo imágenes medidas. Nunca se rellena ni se mejora una imagen con IA, y no se presentan como reales mapas que mezclan fechas distintas.
- Cada imagen lleva su fuente, fecha, hora y el crédito que pide su licencia, como «Contains modified Copernicus Sentinel data» o el de NASA GIBS.

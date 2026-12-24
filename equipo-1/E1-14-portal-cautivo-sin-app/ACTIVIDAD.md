# E1-14 · Portal cautivo para usar un servicio sin instalar nada

## Contexto

Cuando alguien se conecta al Wi-Fi de un lugar, su celular puede abrir una ventanita de portal cautivo. Esa ventanita podría servir para usar un servicio sin instalar ninguna app, por ejemplo hablarle por voz desde el propio celular. Cada sistema la abre y la limita de forma distinta.

## Qué queremos

- Cómo detecta el portal cautivo cada sistema (iOS, Android, Windows y macOS), qué permite su ventanita (cookies, JavaScript, cámara y micrófono) y qué propone el estándar moderno.
- Un portal cautivo de prueba, gratuito, con una página de aviso y un botón para continuar.
- Una página HTTPS que pida el micrófono y muestre el nivel de la voz, probada dentro y fuera de la ventanita.
- El flujo completo para llegar ahí, por ejemplo con un QR, una etiqueta NFC o una baliza, y sus riesgos.

## Para empezar

- RFC 8908 y RFC 8910.
- openNDS en OpenWrt, dentro de una máquina virtual.

## Cuidados

- Nada se expone a internet.
- La página no guarda ni manda audio.
- Se prueba en emulador o en el celular propio.

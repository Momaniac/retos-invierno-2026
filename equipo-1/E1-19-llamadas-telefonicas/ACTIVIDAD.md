# E1-19 · Llamadas telefónicas desde un asistente de voz

## Contexto

Que un asistente de voz pueda marcar y contestar una llamada abre usos útiles, como avisar a un contacto cuando algo sale mal. Hacerlo por software cambia mucho entre Android, iOS y las centrales telefónicas por internet. Además trae obligaciones legales: avisar que habla una máquina, la grabación y el consentimiento.

## Qué queremos

- Cómo se marca y se contesta por software en Android, en iOS y por internet con SIP, separando lo gratuito de lo de pago.
- Un prototipo que, en un entorno de prueba, marque o conteste, salude con voz sintetizada, escuche, transcriba, responda y cuelgue. Cuánto tarda en contestar y en cada respuesta, y qué tan seguido se cae la llamada.
- Qué pide la ley en México: avisar que habla un asistente, grabación y consentimiento, y datos personales.
- Qué camino conviene en el celular y en un servidor, con su costo, permisos y riesgos.

## Para empezar

- Android: el rol de marcador predeterminado, InCallService, ConnectionService, los permisos `CALL_PHONE` y `ANSWER_PHONE_CALLS` y las reglas de Google Play.
- iOS: CallKit y lo que no permite con llamadas celulares.
- SIP: Asterisk, FreeSWITCH, baresip, PJSIP y Linphone.
- Las llamadas falsas desde la consola del emulador de Android.

## Cuidados

- Solo llamadas simuladas: el emulador de Android y extensiones SIP locales entre dos softphones.
- Nunca se marca a números reales ni a números de emergencia como el 911.
- La voz siempre se identifica como asistente.
- No se guarda audio de las llamadas, y lo que entregues no lleva números de teléfono reales.

# E2-09 · Micrófono activo en segundo plano en Android

## Contexto

Una app de voz que sigue escuchando con la pantalla apagada choca con las reglas de Android. Desde Android 13 hay más límites para los servicios en primer plano, cada marca agrega su propio ahorro de batería y Google Play tiene reglas para usar el micrófono. Muchas apps dejan de escuchar sin avisar, o gastan demasiada batería.

## Qué queremos

Saber cómo mantener el micrófono activo de forma confiable en Android, a la vista de la persona y con poca batería. Qué lo detiene (pantalla apagada, otra app abierta, ahorro de batería, una llamada, audífonos Bluetooth, un reinicio), si se recupera solo y cuánto gasta. Y tener un módulo de Kotlin para React Native, con una app de ejemplo que detecte cuándo alguien habla. Prueba con los teléfonos Android que tengas a la mano.

## Para empezar

La documentación oficial de Android sobre servicios en primer plano, las reglas de Google Play para el micrófono y las bibliotecas abiertas para React Native y Kotlin.

## Cuidados

- La persona siempre debe saber que el micrófono está activo, con una notificación que le permita pausarlo.
- No guardes audio.

# E2-04 · Transcribir voz en vivo sin internet

## Contexto

Un asistente de voz necesita convertir lo que oye en texto mientras la persona habla, no al final. Hacerlo en vivo, sin internet y con ruido es más difícil que transcribir un archivo: hay que mostrar texto parcial, saber cuándo terminó la frase y no inventar palabras en los silencios. Hay varias formas de servirlo, y cada una tiene sus límites.

## Qué queremos

Un servicio que corra en una computadora sin internet, reciba audio en vivo en español de México y devuelva el texto parcial mientras se habla y el final de cada frase. Saber qué configuración conviene, cuánto tarda en aparecer el texto y en qué casos se equivoca. El modelo, el detector de voz y las grabaciones los eliges tú.

## Para empezar

whisper.cpp, faster-whisper, sherpa-onnx y Vosk en modo de transmisión. También sirve audio público en español con una licencia que permita usarlo.

## Cuidados

- Graba solo tu voz o la de quien te lo autorice por escrito, o usa audio público con licencia que lo permita.
- No entregues grabaciones de otras personas ni sus nombres.
- El servicio corre solo en tu computadora. No lo abras a internet.

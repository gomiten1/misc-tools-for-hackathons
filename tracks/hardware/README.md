# Hardware / IoT

Fecha de verificación: 2026-12-20. Lo marcado "verificar" no se pudo confirmar.

## Cuándo elegir esto

- El track pide algo físico: sensores, automatización, salud, agro, ciudad inteligente.
- Hay hardware disponible (del evento o propio) y alguien sabe soldar/cablear.
- Riesgo alto: el hardware falla en la demo. Prepara simulador y video de respaldo desde el inicio.

## Placa (elige una)

| Placa | Cuándo | Wifi/BT |
|---|---|---|
| ESP32 (DevKit) | Default: barata, wifi + BT, muchos ejemplos | Sí |
| Arduino Uno/Nano | Solo sensores/actuadores simples sin red (o con módulo aparte) | No |
| Raspberry Pi (3/4/5/Zero 2 W) | Cámara, visión, Python, servidor local | Sí |
| Raspberry Pi Pico W | Micropython, wifi simple | Sí |

Regla: ESP32 salvo que necesites cámara/ML pesado (Pi) o el kit del evento sea Arduino.

## Stack (todo gratis)

| Necesidad | Elige | Nota |
|---|---|---|
| IDE | [PlatformIO](https://platformio.org/) (extensión de VS Code) o [Arduino IDE](https://www.arduino.cc/en/software) | Arduino IDE es más rápido de arrancar; PlatformIO maneja mejor librerías |
| Simulador | [Wokwi](https://wokwi.com/) (ESP32, Arduino, Pico; plan gratis, verificar límites de librerías) | Sirve para avanzar sin placa y como respaldo del demo |
| Mensajería | MQTT con broker público: `broker.hivemq.com:1883`, `test.mosquitto.org` | Sin cuenta; cualquiera ve tus topics: usa nombres únicos y sin datos sensibles |
| Broker privado | [HiveMQ Cloud](https://www.hivemq.com/) free tier o Mosquitto local en la Pi (verificar cuotas) | Con usuario/contraseña, puerto 8883 TLS |
| Dashboard | [Node-RED](https://nodered.org/) (local o en Pi), [Grafana Cloud](https://grafana.com/products/cloud/) free (verificar), o una página web con MQTT sobre WebSocket ([MQTT.js](https://github.com/mqttjs/MQTT.js)) | Lo más simple: página estática que se suscribe al broker |
| Nube/API | Supabase o FastAPI ([web](../web/README.md)) | Si necesitas histórico: guarda lecturas en una tabla |
| Alternativa | [Blynk](https://blynk.io/) free (verificar) | Dashboard móvil rápido, menos control |

Límites y cuotas: [freeTiers](../../core/freeTiers.md).

## Esqueleto ESP32 (Arduino) a MQTT

```cpp
#include <WiFi.h>
#include <PubSubClient.h>

const char* ssid = "miHotspot";
const char* pass = "miClave";
const char* topic = "hackXYZ123/equipo/temperatura";

WiFiClient net;
PubSubClient mqtt(net);

void setup() {
  WiFi.begin(ssid, pass);
  while (WiFi.status() != WL_CONNECTED) delay(300);
  mqtt.setServer("broker.hivemq.com", 1883);
}

void loop() {
  if (!mqtt.connected()) mqtt.connect("esp32-hackXYZ123");
  mqtt.loop();
  mqtt.publish(topic, String(analogRead(34)).c_str());
  delay(2000);
}
```

Probar sin placa: pega esto en Wokwi (ssid `Wokwi-GUEST`, clave vacía) y suscríbete con el [cliente web de HiveMQ](https://www.hivemq.com/demos/websocket-client/) al mismo topic.

## Plan de las primeras 2 horas

Tiempos generales: [timeline](../../core/method/timeline.md).

| Min | Qué |
|---|---|
| 0-20 | Define: 1 sensor -> 1 dato -> 1 pantalla -> 1 acción. Lista de piezas y quién las consigue |
| 20-45 | Entorno: IDE, drivers USB (CP210x/CH340), "blink" subido a la placa. En paralelo, otro arma el circuito en Wokwi |
| 45-80 | Sensor leyendo por serial; luego wifi + publish MQTT |
| 80-120 | Dashboard recibiendo en vivo (aunque sea feo). A partir de aquí, extras y caja/presentación |

## Demo day

- Energía: lleva alargador, cargador y power bank; la placa por USB de un power bank evita depender del enchufe.
- Wifi: el del evento suele bloquear o saturar. Usa hotspot del celular, con SSID/clave sin caracteres raros, y configura la placa antes. Lleva un segundo celular de respaldo.
- Broker alcanzable desde el hotspot: prueba en esa red, no solo en casa.
- Video de respaldo del demo funcionando (30-60 s) y capturas del dashboard.
- Wokwi del proyecto abierto en una pestaña como plan C.
- Cables con etiquetas, cinta, cables de repuesto, un sensor extra.
- Datos de ejemplo guardados por si el sensor falla.

## Trampas

- Pines ADC2 del ESP32 no funcionan con wifi activo: usa ADC1 (GPIO 32-39).
- Cable USB solo de carga (sin datos): el puerto no aparece.
- ESP32 con 5 V en pines de 3.3 V los daña; revisa niveles lógicos.
- Brownout/reinicios: alimentación débil al usar wifi + motores; separa la fuente de motores.
- Broker público: mensajes visibles y sin garantía; no mandes datos personales.
- Redes con portal cautivo (hoteles, universidades): la placa no puede iniciar sesión; usa hotspot.
- Soldar a última hora: usa protoboard y jumpers, solda solo si hay tiempo.
- Un sensor falso en software no sustituye al real, pero un demo sin falla vale más: ten modo simulado.

## Links

- [PlatformIO docs](https://docs.platformio.org/)
- [Wokwi docs](https://docs.wokwi.com/)
- [ESP32 Arduino core](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
- [HiveMQ MQTT essentials](https://www.hivemq.com/mqtt/)
- [Node-RED](https://nodered.org/docs/)

Sin probar: contenido investigado, no ejecutado.

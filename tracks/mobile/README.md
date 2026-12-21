# Móvil

Investigación: 2026-12-20 (docs de Expo vía búsqueda). Lo marcado **verificar** no se pudo confirmar; míralo en la doc antes de apostar el hackathon a ello. Deploy y servicios: [quickDeploy](../../core/deploy/quickDeploy.md), [freeTiers](../../core/freeTiers.md).

## PWA vs Expo vs Flutter vs nativo

| Opción | Elígela si | Cámara/GPS/push | Demo a jueces | Costo |
|---|---|---|---|---|
| **PWA** | El equipo sabe web; la idea no necesita APIs nativas raras | Cámara y GPS sí (https). Push: Android sí; iOS solo si está instalada en inicio (**verificar**) | Un link o QR; sin tienda | Gratis |
| **Expo (React Native)** | El equipo sabe React/JS y quieres sentir "app real" | Cámara, GPS, sensores, notificaciones locales en Expo Go. Push remoto NO en Expo Go | Expo Go + QR (el juez necesita Expo Go) o APK | Gratis (EAS con cupo) |
| **Flutter** | Alguien ya lo domina | Todo vía plugins | APK sideload; sin hot-reload remoto fácil | Gratis; toolchain pesado (Android SDK) |
| **Nativo (Kotlin/Swift)** | Alguien ya lo domina y la idea es muy nativa (BLE, widgets, ARCore) | Todo | APK / Xcode (iOS requiere Mac) | Gratis; lento de iterar |

Regla: sin experiencia móvil previa, **PWA**. Con React, **Expo**. No aprendas Flutter/nativo durante el hackathon.

## Demo en un celular real, rápido

| Método | Comando / pasos | Notas |
|---|---|---|
| Expo Go + QR (misma wifi) | `npx expo start`, escanea el QR (cámara en iOS, app Expo Go en Android) | Wifi de eventos suele aislar clientes: si no conecta, usa tunnel |
| Expo tunnel | `npx expo start --tunnel` | Usa ngrok (pide `@expo/ngrok`, la CLI lo ofrece instalar); a veces intermitente según la doc |
| Hotspot del celular | Laptop conectada al hotspot del propio celular + `npx expo start` | Salva la mayoría de fallos de wifi |
| PWA desde URL pública | Despliega la carpeta (Vercel/Netlify/GitHub Pages, ver [quickDeploy](../../core/deploy/quickDeploy.md)); abre en el celular; Android Chrome: menú > Instalar app; iOS Safari: Compartir > Agregar a inicio | Tiene que ser https |
| Túnel a tu laptop | `cloudflared tunnel --url http://localhost:5173` da una URL `https://*.trycloudflare.com` sin cuenta (**verificar** que sigue sin cuenta; requiere instalar `cloudflared`) | Sirve para PWA/web y para probar APIs locales desde el celular |
| APK | Ver siguiente sección | Para dejar la app en el celular del juez |

Expo Go: set fijo de módulos nativos; un módulo nativo propio exige "development build". Push remoto no funciona en Expo Go (doc oficial). En iOS Expo Go solo carga el SDK más reciente publicado (fuente de curso antigua; **verificar**). Antes del evento: `npx create-expo-app@latest`, y comprueba que tu Expo Go abre el proyecto (la versión del SDK debe coincidir; **verificar** el SDK actual, la búsqueda mostró SDK 54 en docs).

## EAS Build y APK

| Tema | Hecho (2026-12-20) |
|---|---|
| Cupo plan Free | Página de precios: 15 builds Android + 15 iOS por mes, cola de baja prioridad. Fuentes de 2023 decían 30: **verificar** en expo.dev/pricing |
| Cola | Baja prioridad: puede tardar de minutos a bastante más. Lanza el build temprano, no a la hora 23 |
| Free sin cargos | El plan Free no genera sobrecargos; al agotar cupo, espera al mes siguiente o build local |
| Builds que fallan rápido | Desde mayo 2024 no cuentan contra el cupo (changelog Expo) |
| iOS | Instalar en iPhone real exige cuenta Apple Developer de pago (**verificar**): usa Expo Go o PWA |
| Build local | `eas build --local` evita cola y cupo; necesita Android SDK/Java instalados (**sin probar**) |

APK instalable (no AAB), en `eas.json`:

```json
{ "build": { "preview": { "distribution": "internal", "android": { "buildType": "apk" } } } }
```

```bash
npm i -g eas-cli && eas login
eas build -p android --profile preview
```

Te da un link de descarga/QR. En el celular: abrir el link, permitir "instalar apps desconocidas" para el navegador, instalar. Si Play Protect avisa, "instalar de todos modos". Un APK de preview no necesita servidor de desarrollo.

## Backend, auth, push (gratis)

| Necesidad | Opción | Nota |
|---|---|---|
| Backend + DB + auth | Supabase (ver [web](../web/README.md)) | SDK `@supabase/supabase-js` funciona en Expo y PWA |
| Alternativa | Firebase (Auth, Firestore) | Auth y Firestore funcionan en Expo con JS SDK; plan Spark gratis (**verificar** límites) |
| API propia | FastAPI de [web](../web/README.md) desplegada | El celular no ve tu `localhost`: usa URL pública o túnel |
| Push en Expo | Expo Push Service (`expo-notifications`) | Necesita development build/APK, no Expo Go. Android requiere credenciales FCM (**verificar** pasos actuales) |
| Push en PWA | Web Push (VAPID) | iOS solo con la PWA instalada; mucho setup: en hackathon usa notificación local o polling |
| Alternativa a push | Mostrar en la demo un toast/Realtime de Supabase | 5 minutos vs horas |

## Trampas: permisos, cámara, GPS, offline

- Cámara y GPS en web exigen **https** (o localhost). Un `http://192.168.x.x` en el celular NO las da: usa túnel o deploy.
- El permiso se pide tras un gesto del usuario (botón). Si el juez lo niega una vez, hay que reactivarlo en ajustes del navegador/app: ten un mensaje de ayuda.
- Expo: declara permisos en `app.json` (`expo-camera`, `expo-location` piden plugin/textos de uso). iOS rechaza si falta la descripción.
- GPS en interiores es lento e impreciso: ten coordenadas de respaldo (modo demo con ubicación fija).
- Offline: el service worker cachea solo lo que listas en `files`; las llamadas a la API no se cachean. Para la demo, graba un video de respaldo por si falla la red.
- Cache del SW: al cambiar archivos sube `cacheName` (`hack-v2`) o verás la versión vieja. En DevTools > Application > Unregister.
- Wifi del evento: lleva hotspot propio y APK ya instalado como plan B.
- iOS PWA: sin `beforeinstallprompt`, hay que instalar a mano (Compartir > Agregar a inicio); ponlo en el guion de la demo.
- Íconos de [code/pwa](code/pwa) son cuadrados sólidos de relleno: cámbialos por los tuyos (192 y 512 px) para que Chrome ofrezca instalar.

## PWA en 5 minutos

1. Copia [code/pwa](code/pwa) a tu proyecto; cambia nombre y colores en `manifest.webmanifest`; reemplaza los íconos.
2. Local: `cd code/pwa && python3 -m http.server 8000` y abre `http://localhost:8000` (localhost cuenta como contexto seguro).
3. En celular: despliega la carpeta (estática, sin build) en Vercel/Netlify/GitHub Pages o usa `cloudflared tunnel --url http://localhost:8000`.
4. Chrome Android: menú > Instalar app. iOS: Compartir > Agregar a inicio.
5. Chequeo: DevTools > Application > Manifest / Service Workers; Lighthouse > PWA.

## Qué está probado

| archivo | estado (probado/sin probar) |
|---|---|
| `code/pwa/manifest.webmanifest` | Probado: JSON válido, servido con `application/manifest+json` (python http.server). **Instalabilidad en navegador sin probar** |
| `code/pwa/sw.js` | Probado solo sintaxis (`node --check`) y que se sirve (200). **Registro, cache y offline sin probar** (sin navegador disponible) |
| `code/pwa/index.html` | Probado que se sirve (200). **Registro del SW, botón instalar y cámara sin probar** |
| `code/pwa/icon-192.png`, `icon-512.png` | Probado: PNG válidos (`file`), 192x192 y 512x512; placeholder |
| Comandos Expo/EAS/cloudflared | Sin probar (no se instaló nada); contrastados solo con docs de Expo por búsqueda |

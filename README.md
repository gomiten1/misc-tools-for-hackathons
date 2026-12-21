# Hackathon toolbox

Caja de herramientas para hackathones. Todo lo externo que se recomienda tiene plan gratis (verifica los límites, cambian). No lo leas entero: busca tu situación y salta.

## Ahora mismo necesito...

| Necesito | Ve a |
|---|---|
| Plan de horas del evento | [core/method/timeline.md](core/method/timeline.md) |
| Elegir/aterrizar la idea | [core/method/problemToSolution.md](core/method/problemToSolution.md) |
| Preparar el pitch y el demo | [core/method/pitch.md](core/method/pitch.md) |
| Checklist antes y durante | [core/method/checklist.md](core/method/checklist.md) |
| Publicar algo YA | [core/deploy/quickDeploy.md](core/deploy/quickDeploy.md) |
| Qué servicios son gratis | [core/freeTiers.md](core/freeTiers.md) |
| Postgres local en 1 comando | [core/code/docker/compose.yml](core/code/docker/compose.yml) |
| Links útiles | [refs/links.md](refs/links.md) |

## Por tipo de hackathon

| Tipo | Carpeta | Contiene |
|---|---|---|
| Web / full-stack | [tracks/web](tracks/web) | stack, API FastAPI+SQLite, front de un solo archivo, Supabase (auth+DB) |
| IA / LLM | [tracks/ai](tracks/ai) | stack, cliente LLM gratis sin dependencias, UI con Gradio |
| Móvil | [tracks/mobile](tracks/mobile) | Expo vs PWA, cómo demostrar en el celular |
| Datos / ML | [tracks/data](tracks/data) | notebooks, datasets, dashboard con Streamlit |
| Juegos / game jams | [tracks/games](tracks/games) | Godot, Phaser, itch.io, assets gratis |
| Web3 | [tracks/web3](tracks/web3) | Foundry/Hardhat, testnets, wallets |
| Hardware / IoT | [tracks/hardware](tracks/hardware) | ESP32, MQTT, simulador Wokwi |

## Cómo reutilizar el código

El código de cada track es una librería pequeña: copia los archivos de `tracks/<tipo>/code/` a tu proyecto e impórtalos (`from chat import ask`). Cada archivo trae su uso en el docstring y cada README una sección "Usar como librería". La fuente de verdad vive en el track, sin paquete aparte que mantener.

## Estado del código

Cada README de carpeta dice qué está **probado** y qué **sin probar**. Fecha de la investigación: 2026-12-20.

# Publicar rápido

Meta: URL pública antes del 20 % del evento. **Sin probar** (comandos de las CLIs oficiales; revisa `--help` si cambian).

| Qué | Comando | Resultado |
|---|---|---|
| Front estático / Next / Vite en Vercel | `npx vercel --prod` | URL `*.vercel.app` |
| Front estático en Cloudflare Pages | `npx wrangler pages deploy ./dist` | URL `*.pages.dev` |
| Backend con Dockerfile en Railway | `npx @railway/cli up` | URL pública tras generar dominio |
| Cualquier cosa local, para mostrarla ya | `cloudflared tunnel --url http://localhost:8000` | URL temporal pública |

## Tunnel para el demo

Si el despliegue se rompe a última hora, `cloudflared tunnel` (o `ngrok http 8000`) expone tu laptop. Plan B para el pitch.

## Variables de entorno

En cada plataforma: Settings → Environment Variables. En local: archivo `.env` (ignorado por git). Nunca subas llaves.

## Dockerfile mínimo para Python

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}"]
```

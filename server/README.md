# TradeSync PG — Servidor Gratuito (Cloudflare Workers + D1)

Backend gratuito 100 % compatible con `CustomServerBackendProvider.ts` y `RoomSyncClient` de **TradeSync PG**:
- **Sincronización cifrada de Amigos y Salas** (`/rooms/:room/members.json`)
- **Buscador de Amigos por Vivillon** con limpieza automática >30 días y cero ubicación (`/api/v1/vivillon-directory`)
- **Catálogo vivo de Eventos y Bonus diarios** (`/api/v1/catalog/manifest.json` + actualización instantánea en `/api/v1/admin/catalog`)
- **Colector de Telemetría OCR JSONL** (`/api/v1/telemetry/batch` + consulta privada `/api/v1/admin/telemetry`)
- **Registro de nicks y reportes de bugs** (`/api/v1/profiles`, `/api/v1/bugs`)

## Despliegue en 5 minutos (Plan gratuito de Cloudflare — 0 €/mes)

1. Crea una cuenta gratuita en https://dash.cloudflare.com/sign-up (no hace falta tarjeta de crédito).
2. En esta carpeta (`server/`):
   ```bash
   npm install
   npx wrangler login
   ```
   (Se abrirá el navegador para autorizar tu cuenta de Cloudflare.)
3. Crea la base de datos SQLite D1 gratuita:
   ```bash
   npx wrangler d1 create tradesync-pg-db
   ```
   Copia el `database_id` que devuelva y pégalo en `server/wrangler.toml`.
4. Inicializa las tablas remotas y define tu clave secreta de administrador (para leer telemetría OCR y actualizar eventos):
   ```bash
   npm run db:init:remote
   npx wrangler secret put ADMIN_TOKEN
   ```
5. Publica el servidor:
   ```bash
   npm run deploy
   ```
   Cloudflare te dará tu URL permanente HTTPS, por ejemplo:
   `https://tradesync-pg-api.<tu-subdominio>.workers.dev`

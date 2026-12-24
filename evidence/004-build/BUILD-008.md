# BUILD-008 Implementation Evidence — React, TypeScript, Vite, Tailwind CSS & shadcn/ui Foundation

- **Task:** `BUILD-008` (Phase 004 — Build)
- **Date:** 2026-12-23
- **Starting Branch / HEAD:** `feat/manorax-mvp` at `fc54ef6`
- **Codex Model / Effort:** Not exposed by the current Codex integration. *(Antigravity IDE setting: `Gemini Hydrogen (Medium)`.)*
- **Node / npm:** `v24.21.0` / `11.19.0`

## Architecture & Security (`SEC-R02` Same-Origin Proxy)
- Initialized `frontend/` with React 19, TypeScript 5.8 (`strict: true`), Vite 6, Tailwind CSS v4 (`@tailwindcss/vite`), `react-router-dom`, `lucide-react`, shadcn/ui-pattern components, ESLint, and Vitest + Testing Library.
- Vite dev server binds exclusively to `127.0.0.1:5173` and proxies `/api` to `http://127.0.0.1:8000` (`changeOrigin: true`), preserving `Origin: http://127.0.0.1:5173` and relative `/api/v1/...` requests.
- `AuthProvider` relies on the backend `HttpOnly; SameSite=Strict; Path=/api/v1` session cookie (`manorax_session`) and holds only the session-bound `csrf_token` in React memory (never `localStorage`, `sessionStorage`, `IndexedDB`, or URLs), recovering CSRF on page refresh via `GET /api/v1/auth/session`.
- Responsive dark-first `AppShell` (`#0B101A` background, `#121C2B` surface, `#38BDF8` accent), live `GET /api/v1/health` badge, and honest placeholder views for `BUILD-009`–`BUILD-011`.

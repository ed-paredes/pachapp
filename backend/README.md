# Pachapp backend

`uv` project (Python 3.12): `api` (FastAPI), `worker` (polling loop), `engine`, `shared` and
`ml` (local vision). Setup, `make` targets and the settings table are in the
[repository README](../README.md) and `.env.example`.

## Virtual try-on

The virtual try-on (CatVTON) lives in the separate `pachapp-tryon` repository. Here the
`/tryon` endpoints stay as an interface only: `GET /tryon/capabilities` reports it as
disabled, so the app hides every try-on control, `POST /tryon` answers 503 and no render can
be read. The `tryon_renders` table and the owner's model settings stay in the schema.

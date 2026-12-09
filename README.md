# gen-test

This project was generated with PyArch.

## Setup

1. Review `.env` (created from `.env.example` with working local defaults).
2. Change host ports or credentials there if they clash with other services.
3. Initialize the database schema:

```bash
pyarch db init
```

4. Run Docker Compose:

```bash
docker compose up -d
```

After changing models, create, apply, and restart with a reviewed migration:

```bash
pyarch db upgrade --message "describe schema change"
```

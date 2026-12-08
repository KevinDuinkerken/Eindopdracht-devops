# PostgreSQL – Podman quick setup

## 1. Start de databasecontainer

Voer in PowerShell uit:

```powershell
podman run -d `
  --name gamelibrary-db `
  -e POSTGRES_USER=username `
  -e POSTGRES_PASSWORD=wachtwoord `
  -e POSTGRES_DB=gamelibrary `
  -p 5432:5432 `
  -v gamelibrary-data:/var/lib/postgresql `
  docker.io/library/postgres:17-alpine
```

Dit maakt een PostgreSQL-container met:
- Database: `gamelibrary`
- Gebruiker: `username`
- Wachtwoord: `wachtwoord`
- Poort: `5432`
- Persistent volume: `gamelibrary-data`

Het volume bewaart de databasegegevens, ook wanneer de container stopt of wordt verwijderd.

## 2. Controleren of PostgreSQL draait

```powershell
podman ps
```

Controleer of PostgreSQL verbindingen accepteert:

```powershell
podman exec gamelibrary-db pg_isready -U gamelibrary -d gamelibrary
```

Verwachte melding:

```text
/var/run/postgresql:5432 - accepting connections
```

## 3. Container beheren

Start de bestaande container na een pc-herstart:

```powershell
podman start gamelibrary-db
```

Stop de container:

```powershell
podman stop gamelibrary-db
```

Bekijk de logs:

```powershell
podman logs gamelibrary-db
```

Bekijk alle containers, ook gestopte:

```powershell
podman ps -a
```

## 4. Verbinden met de database

Gebruik deze gegevens in DBeaver of in de backend:

| Instelling | Waarde |
|---|---|
| Host | `localhost` |
| Port | `5432` |
| Database | `gamelibrary` |
| Username | `gamelibrary` |
| Password | `devpassword` |

Voor de backend kan de connection string in `backend/.env` staan:

```env
DATABASE_URL=postgresql://gamelibrary:devpassword@localhost:5432/gamelibrary
```
Je kan het .env.example bestand kopiëren en hernoemen


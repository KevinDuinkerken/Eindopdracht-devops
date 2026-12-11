# PostgreSQL – Podman quick setup

## 1. Start de databasecontainer

Voer in PowerShell uit:

```powershell
podman run -d `
  --name gamelibrary-db `
  -e POSTGRES_USER=username `
  -e POSTGRES_PASSWORD=password `
  -e POSTGRES_DB=gamelibrary `
  -p 5432:5432 `
  -v gamelibrary-data:/var/lib/postgresql `
  docker.io/library/postgres:17-alpine
```

Dit maakt een PostgreSQL-container met:
- Database: `gamelibrary`
- Gebruiker: `username`
- Wachtwoord: `password`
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
| Username | `username` |
| Password | `password` |

Voor de backend kan de connection string in `backend/.env` staan:
Je kan het .env.example bestand kopiëren en hernoemen

```env
DATABASE_URL=postgresql://gamelibrary:devpassword@localhost:5432/gamelibrary
```


---


---
## UPDATE: Lokale ontwikkelomgeving

De applicatie kan nu lokaal worden opgebouwd en gestart met Podman Compose.
Hierbij worden de frontend, backend en database in afzonderlijke containers gestart.

### Benodigdheden

- Podman
- Podman Compose

### Applicatie lokaal opstarten

1. Navigeer in de terminal naar de hoofdmap van de repository: `Eindopdracht-devops`.

2. Start de Podman-machine indien deze nog niet draait (macOS/Windows):

   ```bash
   podman machine start
   ```

3. Bouw en start alle containers:

   ```bash
   podman compose up -d --build
   ```

4. Controleer of alle containers correct draaien:

   ```bash
   podman ps -a
   ```

De frontend, backend en database zouden nu lokaal beschikbaar moeten zijn.

### Bereikbaarheid

| Component | Adres |
| --- | --- |
| Frontend | http://localhost:8080 |
| Backend | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |
| Database (PostgreSQL) | localhost:5432 |

De database kan via DBeaver worden benaderd met de eerder beschreven verbindingsgegevens.

### Applicatie afsluiten

Om alle containers te stoppen en te verwijderen, voer je het volgende commando uit:

```bash
podman compose down
```





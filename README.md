# My Media Portal

Un progetto personale per catalogare e tenere traccia di film, serie TV e altri contenuti multimediali.

L'obiettivo è realizzare un portale web in cui gli utenti possano cercare contenuti tramite provider esterni, importarli nel catalogo personale, assegnare valutazioni e gestire una watchlist.

**Stato del progetto: in sviluppo.** Il backend è già operativo nelle sue funzionalità principali; il frontend React e alcune funzionalità aggiuntive sono ancora da realizzare.

## Tecnologie

- **Backend:** Python, FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy (async)
- **Migrazioni:** Alembic
- **Autenticazione:** JWT
- **Provider esterno:** The Movie Database (TMDB)
- **Containerizzazione:** Podman / Podman Compose

React è previsto per lo sviluppo del frontend. Redis e altri strumenti infrastrutturali potranno essere introdotti in futuro.

## Funzionalità

### Backend implementato

- Gestione degli utenti.
- Ricerca di film e serie TV tramite TMDB.
- Importazione dei contenuti nel catalogo locale.
- Gestione dei rating degli utenti.
- Gestione delle watchlist.
- Registrazione e login.
- Autenticazione tramite JWT.
- Protezione degli endpoint e controllo dell'ownership delle risorse.

### In sviluppo / pianificato

- Consolidamento di autenticazione e autorizzazione.
- Gestione dei ruoli utente e amministratore.
- Frontend React.
- Recensioni e annotazioni.
- Test automatici e miglioramento della gestione degli errori.
- Deployment online.


## Prerequisiti

- Podman
- Podman Compose
- Un account TMDB per ottenere le credenziali API

## Configurazione

Clona il repository e crea il file `.env` partendo dal template, se disponibile:

```bash
cp .env.example .env
```

Configura le variabili d'ambiente richieste dal progetto. In particolare:

```env
POSTGRES_USER=myuser
POSTGRES_PASSWORD=your_password
POSTGRES_DB=mediadb

TMDB_API_KEY=your_tmdb_api_key

SECRET_KEY=your_secret_key
```


## Avvio in ambiente locale

Dalla directory `infra`:

```bash
podman compose up --build -d
```


Gli indirizzi dei servizi, se configurati con le porte locali predefinite, sono:

- **Backend API:** http://localhost:8000
- **Documentazione Swagger:** http://localhost:8000/docs
- **PostgreSQL:** localhost:5432

## Database e migrazioni Alembic

Il database è gestito tramite Alembic. Le modifiche ai modelli SQLAlchemy non aggiornano automaticamente lo schema PostgreSQL: è necessario generare e applicare una migration.

I comandi seguenti vanno eseguiti dalla directory `infra`, utilizzando il servizio `alembic` definito nel Compose.

### 1. Controllare la versione corrente

```bash
podman compose run --rm alembic alembic current
```

Mostra la revisione attualmente applicata al database.

### 2. Generare una nuova migration

Dopo aver modificato o aggiunto un modello SQLAlchemy:

```bash
podman compose run --rm alembic alembic revision --autogenerate -m "descrizione modifica"
```

Alembic confronta i metadata dei modelli con lo schema del database e genera una migration nella directory `backend/alembic/versions/`.

### 3. Applicare le migration

```bash
podman compose run --rm alembic alembic upgrade head
```

Applica tutte le migration mancanti fino all'ultima revisione.

### 3. User

impostare uno user come admin

podman exec -it media-portal-db psql -U myuser -d mediadb

UPDATE users
SET role = 'admin'
WHERE id = 3;

## API

L'API è organizzata sotto il prefisso `/api/v1`.

La documentazione interattiva degli endpoint è disponibile tramite Swagger:

http://localhost:8000/docs

Gli endpoint protetti richiedono un JWT nell'header HTTP:

```http
Authorization: Bearer <access_token>
```

## Note sullo sviluppo

Il progetto è in evoluzione e alcune scelte architetturali potranno cambiare durante lo sviluppo.

Le priorità attuali sono:

1. Consolidare autenticazione e autorizzazione.
2. Completare e verificare gli endpoint del backend.
3. Sviluppare il frontend React.
4. Aggiungere recensioni e annotazioni.
5. Migliorare test, documentazione e gestione degli errori.

## Licenza

Progetto personale a scopo educativo e di sperimentazione.
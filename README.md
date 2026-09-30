# My Media Portal

Un portale web per annotare e gestire i tuoi film e serie TV preferiti, utilizzando i dati di The Movie Database (TMDB).

## Tecnologie Utilizzate

- **Backend**: Python FastAPI
- **Frontend**: React + TypeScript + Material-UI
- **Database**: PostgreSQL
- **Cache**: Redis (per utilizzo futuro)
- **Containerizzazione**: Podman/Docker

## Struttura del Progetto

```
my-media-portal/
├── backend/              # API FastAPI
│   ├── app/             # Codice applicazione
│   ├── requirements.txt # Dipendenze Python
│   └── Containerfile   # Container per backend
├── frontend/            # App React
│   ├── src/            # Codice applicazione
│   ├── package.json    # Dipendenze Node.js
│   └── Containerfile   # Container per frontend
├── infra/              # Infrastruttura
│   ├── docker-compose.yml
│   └── init-db/        # Script SQL iniziali
├── .env                # Variabili d'ambiente
└── README.md
```

## Prerequisiti

1. **Podman** (o Docker) installato
2. **Podman Compose** (o Docker Compose) installato
3. **Account TMDB**: Crea un account su [TMDB](https://www.themoviedb.org/) e ottieni una API key

## Configurazione Iniziale

1. **Clona/Scarica il progetto**
2. **Configura le variabili d'ambiente**:
   ```bash
   cp .env.example .env
   ```
   Modifica il file `.env` inserendo:
   - La tua TMDB API key
   - Una password sicura per PostgreSQL
   - Una chiave segreta per JWT

3. **Ottieni la TMDB API Key**:
   - Vai su https://www.themoviedb.org/settings/api
   - Registrati se non hai un account
   - Richiedi una API key
   - Inseriscila nel file `.env`

## Avvio del Progetto

### Con Podman Compose

```bash
cd infra
podman-compose up --build
```

### Con Docker Compose

```bash
cd infra  
docker-compose up --build
```

## Accesso ai Servizi

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Database**: localhost:5432

## Funzionalità Principali

### ✅ Implementate
- Struttura completa del progetto
- Database PostgreSQL con schema completo
- API FastAPI con endpoint per TMDB
- Frontend React con routing e UI
- Containerizzazione con Podman/Docker
- Docker Compose per orchestrazione

### 🚧 Da Implementare
- Autenticazione utenti (JWT)
- CRUD completo per ratings e annotations
- Integrazione completa con TMDB
- Sistema di caching con Redis
- Upload immagini utente
- Notifiche real-time
- Sistema di raccomandazioni

## Database Schema

Il database include le seguenti tabelle principali:

- **users**: Gestione utenti
- **media**: Film e serie TV da TMDB
- **user_ratings**: Valutazioni degli utenti
- **user_annotations**: Note e recensioni
- **watchlists**: Liste di film/serie da guardare

## Sviluppo

### Backend (FastAPI)
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend (React)
```bash
cd frontend
npm install
npm start
```

### Database
Il database viene inizializzato automaticamente con:
- Schema delle tabelle
- Trigger per updated_at
- Dati di esempio per testing

## Configurazione Produzione

Per la produzione, assicurati di:

1. **Cambiare le password** nel file `.env`
2. **Utilizzare HTTPS** per tutti i servizi
3. **Configurare backup** del database
4. **Limitare l'accesso** alle porte dei servizi
5. **Monitorare** i log e le performance

## Troubleshooting

### Errori comuni:

1. **TMDB API non funziona**: Verifica che la API key sia corretta nel file `.env`
2. **Database connection error**: Assicurati che PostgreSQL sia avviato
3. **CORS errors**: Verifica le impostazioni CORS nel backend
4. **Port già in uso**: Cambia le porte nel docker-compose.yml

## Contributi

1. Fork del progetto
2. Crea un branch per le tue modifiche
3. Commit delle modifiche
4. Push al branch
5. Apri una Pull Request

## Licenza

Questo progetto è per uso personale e educativo.
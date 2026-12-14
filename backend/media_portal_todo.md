# Media Portal --- TODO

## 1. Autenticazione e autorizzazione-
TODO: migro db con alembic, vado avanti con jwt, testo login, verifica jwt e get_current_user
Partiamo con jwt token e poi affianchiamo OIDC ?

- SHARED STORE OPPURE STICKY SESSION ??? come si fa la prima ?
-   [ ] Implementare registrazione e login.
-   [ ] Scegliere il meccanismo di autenticazione (ad esempio JWT con
    scadenza e refresh, se necessario).
    hashing  password ? 
-   [ ] Proteggere gli endpoint che richiedono un utente autenticato.
-   [ ] Introdurre `get_current_user`.
-   [ ] Ricavare `user_id` dall'utente autenticato invece di accettarlo
    dal client.
-   [ ] Rimuovere `user_id` dai body/query/path dove non deve essere
    scelto dal client.
-   [ ] Verificare che un utente possa modificare o leggere soltanto le
    proprie risorse private.
-   [ ] Aggiungere test per autenticazione, permessi e accessi non
    autorizzati.
-   [ ] Rivedere hashing delle password, segreti e configurazione delle
    credenziali.
    ownership di rating e watchlist

La dividerei in piccoli passaggi:
1. Capire il flusso di autenticazione e le differenze tra autenticazione e autorizzazione.
2. Implementare registrazione e hashing delle password.
3. Implementare login e generazione JWT.
4. Implementare get_current_user come dependency FastAPI.
5. Proteggere un endpoint di prova.
6. Integrare l'autenticazione con Rating e Watchlist.
7. Verificare che un utente non possa accedere ai dati privati di un altro.


## 2. Frontend React

-   [ ] Inizializzare l'app React e configurare la comunicazione con il
    backend.
-   [ ] Implementare registrazione e login.
-   [ ] Creare la ricerca media tramite provider esterno.
-   [ ] Mostrare i risultati di ricerca e permettere di selezionarne
    uno.
-   [ ] Collegare la selezione alla POST di importazione nel catalogo
    locale.
-   [ ] Creare la pagina catalogo e il dettaglio di un media.
-   [ ] Implementare rating, watchlist .
-   [ ] Creare la pagina profilo e le viste personali (watchlist, rating
    e ).
-   [ ] Gestire loading, errori, stati vuoti e validazione dei form.
-   [ ] Aggiungere test frontend essenziali.
login localStorage, SessionStorage o Cookeie HTTPOnly ??
## 3. Completamento e qualità del backend

-   [ ] Aggiungere `GET /watchlist/{item_id}` visibile solo da utente per i suoi.
-   [ ] Rivedere i codici HTTP e la gestione degli errori: evitare
    `except Exception` che trasformano qualsiasi errore in `400`.
-   [ ] Verificare i casi di risorsa inesistente, input non valido,
    duplicati e vincoli del database.
-   [ ] Completare i test unitari e di integrazione per User, Media,
    Rating, Watchlist e Review.
-   [ ] Testare gli endpoint HTTP, non soltanto i service.
-   [ ] Verificare paginazione e limiti per gli endpoint di lista.
-   [ ] Verificare le relazioni SQLAlchemy e il caricamento dei dati
    associati.
-   [ ] Controllare che tutti i modelli siano inclusi correttamente nei
    metadata di Alembic.
-   [ ] Eseguire le migration su un database pulito e verificare
    upgrade/downgrade.
-   [ ] Aggiornare README e istruzioni per avvio, configurazione e test.
Completamento e qualità del backend
- Test completi
- Error handling
- Migration
- Paginazione
- Documentazione

### 4. Review / Annotation

-   [ ] Decidere il nome definitivo: `Review` oppure `Annotation`.
-   [ ] Definire i campi del modello e le regole di dominio (testo,
    titolo opzionale, spoiler, timestamp, ecc.).
-   [ ] Definire le regole di unicità: una review per coppia
    utente/media oppure più review nel tempo.
-   [ ] Implementare model e migration.
-   [ ] Implementare schemi Pydantic.
-   [ ] Implementare service ed endpoint.
-   [ ] Aggiungere test.


## 5. Deploy 
Deployment e infrastruttura
- Pubblicazione online
- Reverse proxy e HTTPS
- Backup
- Monitoraggio
- Eventuale Kubernetes nel laboratorio Proxmox

## 6. Funzionalità successive

-   [ ] Valutare dove Redis porterebbe un beneficio concreto prima di
    introdurlo.
-   [ ] Se utile, usare Redis per cache di ricerche/provider o altri
    dati temporanei, definendo TTL e invalidazione.
-   [ ] Aggiungere rate limiting agli endpoint esposti, se necessario.
-   [ ] Aggiungere logging strutturato e request ID.
-   [ ] Aggiungere health check per backend e database.
-   [ ] Valutare metriche e osservabilità (ad esempio
    Prometheus/Grafana) quando il progetto lo richiede.
-   [ ] Migliorare timeout, gestione degli errori e retry controllati
    nelle chiamate ai provider esterni.
-   [ ] Valutare un job periodico per aggiornare i metadati esterni, se
    necessario.
-   [ ] Preparare configurazione e deployment per un ambiente non
    locale.
-   [ ] Verificare backup e ripristino del database.
-   [ ] Rivedere sicurezza, CORS, gestione dei segreti e configurazioni
    di produzione.





per deploy: rendered per static frontend + vps per db e backend containerizzati (piu valuto google cloud run o oracle cloud always free e Railway, Render e Fly.io)

valutare constraint tipo 'watched o dropped' per review
?? recensione assieme a rating ??











1. Implementare get_current_user
   
   È il passaggio più importante adesso: il backend deve saper riconoscere l'utente che presenta un JWT valido.
2. Implementare GET /users/me
   
   Restituisce il profilo dell'utente autenticato, senza accettare un ID dal frontend.
3. Proteggere rating e watchlist
   
   Eliminiamo la necessità di passare user_id nel payload: sarà il backend a ricavarlo dall'utente autenticato.
4. Gestire gli errori di registrazione
   
   Email e username duplicati, password non valida e risposte HTTP appropriate.
5. Integrare React
   
   Login, gestione del token e richieste agli endpoint protetti.
6. Email verification e login esterni
   
   Li aggiungiamo quando avremo consolidato il flusso principale.
# Media Portal --- TODO

## 1. Funzionalità in corso

### Watchlist

-   [ ] Completare le modifiche al model `WatchlistItem` e agli schemi
    Pydantic.
-   [ ] Validare `status` con un insieme chiuso di valori
    (`want_to_watch`, `watching`, `completed`, `dropped`).
-   [ ] Validare `priority` nell'intervallo `0..3`, con default `0`.
-   [ ] Verificare il vincolo univoco `(user_id, media_id)` e il
    `CheckConstraint` sullo status.
-   [ ] Generare e controllare la migration Alembic.
-   [ ] Applicare la migration e testare gli endpoint Watchlist.
-  (futuro) [ ] Verificare come caricare `media` nelle risposte (`selectinload`
    / eager loading), se necessario.

### Rating

-   [x] Aggiungere `GET /ratings/{rating_id}`.
-   [ ] Testare il recupero per ID e il comportamento quando il rating
    non esiste.
-   [ ] Verificare che il rating sia validato nell'intervallo `0..10`.
-   [ ] Verificare che un secondo rating dello stesso utente per lo
    stesso media aggiorni quello esistente.

### Review / Annotation
(futuro)
-   [ ] Decidere il nome definitivo: `Review` oppure `Annotation`.
-   [ ] Definire i campi del modello e le regole di dominio (testo,
    titolo opzionale, spoiler, timestamp, ecc.).
-   [ ] Definire le regole di unicità: una review per coppia
    utente/media oppure più review nel tempo.
-   [ ] Implementare model e migration.
-   [ ] Implementare schemi Pydantic.
-   [ ] Implementare service ed endpoint.
-   [ ] Aggiungere test.

## 2. Completamento e qualità del backend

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

## 3. Autenticazione e autorizzazione

-   [ ] Implementare registrazione e login.
-   [ ] Scegliere il meccanismo di autenticazione (ad esempio JWT con
    scadenza e refresh, se necessario).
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

## 4. Frontend React

-   [ ] Inizializzare l'app React e configurare la comunicazione con il
    backend.
-   [ ] Implementare registrazione e login.
-   [ ] Creare la ricerca media tramite provider esterno.
-   [ ] Mostrare i risultati di ricerca e permettere di selezionarne
    uno.
-   [ ] Collegare la selezione alla POST di importazione nel catalogo
    locale.
-   [ ] Creare la pagina catalogo e il dettaglio di un media.
-   [ ] Implementare rating, watchlist e review.
-   [ ] Creare la pagina profilo e le viste personali (watchlist, rating
    e review).
-   [ ] Gestire loading, errori, stati vuoti e validazione dei form.
-   [ ] Aggiungere test frontend essenziali.

## 5. Infrastruttura e funzionalità successive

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

## 6. Ordine di lavoro suggerito

1.  [ ] Finire e testare Watchlist.
2.  [ ] Aggiungere `get by id` a Rating e Watchlist.
3.  [ ] Implementare Review / Annotation.
4.  [ ] Completare e testare tutto il backend.
5.  [ ] Implementare autenticazione e autorizzazione; poi rimuovere gli
    `user_id` forniti dal client dove appropriato.
6.  [ ] Sviluppare il frontend React.
7.  [ ] Introdurre Redis e osservabilità solo quando c'è un caso d'uso
    chiaro.
8.  [ ] Preparare deployment, backup e controlli di produzione.


per deploy: rendered per static frontend + vps per db e backend containerizzati (piu valuto google cloud run o oracle cloud always free e Railway, Render e Fly.io)
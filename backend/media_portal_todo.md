1. Autenticazione e autorizzazione
In corso — priorità attuale
La base è già presente: hashing password, login, JWT, get_current_user, GET /users/me e protezione di rating e watchlist.
1.1 Consolidamento autenticazione
- [x] Implementare hashing e verifica delle password.
- [x] Implementare login tramite email e password.
- [x] Generare JWT con scadenza.
- [x] Implementare get_current_user.
- [x] Proteggere gli endpoint che richiedono autenticazione.
- [x] Implementare GET /users/me.
- [ ] Verificare gestione token scaduti, malformati e utenti disattivati.
- [ ] Rivedere gestione dei segreti e configurazione delle credenziali.
- [ ] Gestire correttamente gli errori di registrazione: email e username duplicati, password non valida.
- [ ] Recupero password, email autentica
1.2 Ownership e autorizzazioni
- [x] Ricavare user_id da current_user invece di fidarsi del client per rating e watchlist.
- [x] Limitare la lettura delle risorse personali al proprietario.
- [x] Aggiungere endpoint amministrativi per ottenere tutti i rating e tutte le watchlist.
- [x] Sostituire il controllo temporaneo current_user.id == 3 con un vero campo role nel modello User.
- [x] Creare una dependency get_admin_user.
- [x] Verificare che ogni operazione di modifica/eliminazione rispetti l'ownership.
- [x] Decidere le regole di visibilità dei profili e delle risorse degli altri utenti.
1.3 Evoluzione autenticazione
- [ ] Valutare access token e refresh token.
- [ ] Valutare logout e revoca dei token, se necessario.
- [ ] Valutare verifica email.
- [ ] Valutare OIDC / login esterni (Google, ecc.).
- [ ] Valutare gestione delle sessioni condivise in caso di più istanze backend.
Nota architetturale: per ora JWT stateless è sufficiente. Non serve introdurre shared store o sticky session. Se in futuro servirà revocare refresh token o gestire sessioni condivise, potremo valutare database o Redis. Lo sticky session non è necessario per il normale funzionamento di JWT stateless.
2. Completamento del backend
Prossima fase backend
Prima di iniziare il frontend, completerei alcune funzionalità e sistemerei le principali criticità.
2.1 Endpoint e funzionalità mancanti
- [ ] Implementare GET /watchlist/{item_id} per recuperare un elemento della propria watchlist.
- [ ] Verificare gli endpoint di modifica ed eliminazione della watchlist.
- [ ] Verificare gli endpoint di modifica ed eliminazione dei rating.
- [ ] Verificare che gli endpoint amministrativi siano accessibili solo agli admin.
- [ ] Valutare se gli endpoint di lista debbano supportare filtri e ordinamento.
2.2 Gestione errori e validazione
- [ ] Rivedere codici HTTP e gestione degli errori.
- [ ] Eliminare i except Exception che trasformano qualsiasi errore in 400.
- [ ] Gestire correttamente risorse inesistenti (404), permessi insufficienti (403) e input non validi (422).
- [ ] Gestire duplicati e violazioni dei vincoli database.
- [ ] Verificare timeout, errori e retry delle chiamate ai provider esterni.
2.3 Database e SQLAlchemy
- [ ] Verificare relazioni e caricamento dei dati associati (selectinload, ecc.).
- [ ] Controllare che tutti i modelli siano inclusi nei metadata di Alembic.
- [ ] Verificare migrazioni su database pulito.
- [ ] Verificare upgrade e downgrade delle migration.
- [ ] Valutare indici e constraint mancanti.
- [ ] Valutare paginazione per gli endpoint di lista.
2.4 Testing e documentazione
- [ ] Test unitari dei service.
- [ ] Test di integrazione degli endpoint HTTP.
- [ ] Test autenticazione, autorizzazione e ownership.
- [ ] Test User, Media, Rating e Watchlist.
- [ ] Aggiornare README e istruzioni di avvio.
- [ ] Documentare configurazione delle variabili d'ambiente.
3. Frontend React
Dopo il consolidamento del backend
3.1 Setup e autenticazione
- [ ] Inizializzare l'app React.
- [ ] Configurare la comunicazione con FastAPI.
- [ ] Implementare registrazione e login.
- [ ] Implementare gestione dello stato dell'utente autenticato.
- [ ] Implementare gestione del token e delle richieste protette.
- [ ] Implementare logout e gestione delle sessioni scadute.
3.2 Catalogo e ricerca
- [ ] Creare layout e navigazione principale.
- [ ] Implementare ricerca media tramite provider esterno.
- [ ] Mostrare i risultati di ricerca.
- [ ] Permettere la selezione di un risultato.
- [ ] Collegare la selezione alla POST di importazione nel catalogo locale.
- [ ] Creare pagina catalogo.
- [ ] Creare pagina dettaglio media.
3.3 Funzionalità personali
- [ ] Implementare inserimento e modifica rating.
- [ ] Implementare gestione watchlist.
- [ ] Creare pagina profilo.
- [ ] Creare viste personali: rating e watchlist.
- [ ] Implementare viste amministrative, se necessarie.
3.4 UX e qualità
- [ ] Gestire loading, errori e stati vuoti.
- [ ] Implementare validazione dei form.
- [ ] Rendere l'interfaccia responsive.
- [ ] Aggiungere test frontend essenziali.
Decisione: dove conservare il token?
Non sceglierei ancora definitivamente, ma terrei queste alternative:
Soluzione	Considerazioni
localStorage	Persistente, ma accessibile a JavaScript e quindi esposto in caso di XSS.
sessionStorage	Si perde alla chiusura della scheda, ma è comunque accessibile a JavaScript.
Cookie HttpOnly	Non accessibile a JavaScript; richiede attenzione a CSRF, SameSite, Secure e configurazione CORS.
Per una versione più solida in produzione valuterei cookie HttpOnly Secure con adeguata protezione CSRF. Per il primo frontend possiamo scegliere una soluzione semplice senza vincolarci all'architettura definitiva.
4. Review / Annotation
Da progettare dopo il frontend
Questa parte la terrei volutamente aperta: prima vorrei capire come si inserisce nell'esperienza utente.
4.1 Progettazione
- [ ] Decidere il nome definitivo: Review oppure Annotation.
- [ ] Decidere se una recensione è associata a un media e a un utente.
- [ ] Definire i campi: testo, titolo opzionale, spoiler, timestamp, ecc.
- [ ] Decidere se consentire una sola recensione per media o più recensioni nel tempo.
- [ ] Decidere se recensione e rating debbano essere associati o indipendenti.
- [ ] Valutare se una recensione sia consentita solo per media completed o dropped.
4.2 Implementazione
- [ ] Implementare modello SQLAlchemy.
- [ ] Creare migration Alembic.
- [ ] Implementare schemi Pydantic.
- [ ] Implementare service.
- [ ] Implementare endpoint CRUD.
- [ ] Applicare controlli di ownership.
- [ ] Aggiungere test.
Una distinzione importante: il rating è un valore numerico, mentre la review è un contenuto testuale. Possono essere due risorse separate, anche se vengono mostrate insieme nella stessa schermata. Non le accorperei automaticamente.
5. Deploy e infrastruttura
Fase successiva al prodotto funzionante
5.1 Scelta hosting
La tua idea di separare frontend statico e backend containerizzato è sensata.
- [ ] Pubblicare il frontend React su Render Static Sites.
- [ ] Valutare VPS per backend e PostgreSQL containerizzati.
- [ ] Confrontare Google Cloud Run, Oracle Cloud Always Free, Railway, Render e Fly.io.
- [ ] Valutare costi, limiti gratuiti, persistenza e gestione del database.
- [ ] Scegliere una soluzione di deployment definitiva.
5.2 Produzione
- [ ] Configurare reverse proxy.
- [ ] Configurare HTTPS.
- [ ] Separare configurazione development e production.
- [ ] Gestire segreti e variabili d'ambiente.
- [ ] Configurare backup automatici del database.
- [ ] Verificare procedure di ripristino.
- [ ] Configurare health check.
- [ ] Configurare logging e monitoraggio.
5.3 Laboratorio e infrastruttura avanzata
- [ ] Valutare deployment Kubernetes nel laboratorio Proxmox.
- [ ] Valutare gestione dei container e aggiornamenti.
- [ ] Valutare CI/CD.
- [ ] Valutare osservabilità con Prometheus e Grafana.
6. Miglioramenti e funzionalità future
Questa sezione raccoglie ciò che non è necessario per completare la prima versione.
- [ ] Valutare Redis per cache delle ricerche e dei provider.
- [ ] Definire TTL e invalidazione della cache.
- [ ] Aggiungere rate limiting agli endpoint esposti.
- [ ] Implementare logging strutturato e request ID.
- [ ] Valutare metriche e osservabilità.
- [ ] Valutare job periodici per aggiornare i metadati dei media.
- [ ] Migliorare resilienza delle chiamate ai provider esterni.
- [ ] Valutare amicizie e condivisione delle watchlist.
- [ ] Implementare privacy delle risorse: private, friends, public.
- [ ] Valutare notifiche e altre funzionalità social.




Ordine di lavoro che seguirei adesso
Per non disperderci, questa sarebbe la sequenza pratica:
1. Chiudere autenticazione e autorizzazione
   
   Sostituire l'ID admin temporaneo con role, creare get_admin_user e verificare ownership.
   Prossimo obiettivo
2. Completare gli endpoint mancanti
   
   In particolare GET /watchlist/{item_id} e verifica degli endpoint CRUD.
3. Fare un piccolo controllo del backend
   
   Errori HTTP, query, relazioni e migration principali.
4. Iniziare React
   
   Prima autenticazione e navigazione, poi ricerca e catalogo.
5. Progettare Review
   
   Quando avrai un'interfaccia concreta sarà più facile decidere come deve funzionare.
6. Testing completo e deploy
   
   Consolidamento, pubblicazione e infrastruttura.
Due decisioni che terrei aperte
1. Review e rating: li terrei separati a livello di database e API, ma potenzialmente collegati nell'interfaccia. Una review può esistere senza rating e viceversa, a meno che tu non decida diversamente.
2. Stato completed o dropped: può essere una regola utile per abilitare la scrittura di una review, ma non la imporrei ora. Un utente potrebbe voler scrivere un commento anche mentre sta guardando una serie.
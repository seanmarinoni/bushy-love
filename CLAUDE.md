# Guida al progetto

App web installabile (PWA) per una coppia, solo due utenti. In italiano, usata su due telefoni Android.
**Il repository è pubblico: qui non vanno mai nomi, email, chiavi, messaggi o altri dati personali.** I nomi arrivano dal database al momento dell'accesso.

## File
- `index.html`: tutta l'app (stili, HTML e JavaScript). È il sorgente, non c'è un passaggio di compilazione.
- `sw.js`: apertura con rete lenta e notifiche push. `manifest.webmanifest`, icone.
- `supabase.js`: libreria supabase-js 2.49.4, copiata qui.
- `prove/prova.py`: prova con due telefoni simulati e database finto (`prove/mock.js`).

Ogni push su `main` va online da solo con GitHub Pages in un paio di minuti.

## Regole decise con chi la usa
- Semplice e minima. Una funzione in più solo se serve davvero.
- Colori con un significato: blu (`s`) è una persona, arancione (`e`) l'altra, i due insieme sono "noi". Pulsanti, menu e sfondi restano neutri.
- Ordine delle pagine: Chat (iniziale), Noi, Calendario, Crescita, Ricordi.
- Tutto è modificabile. Ognuno modifica solo ciò che ha scritto e solo i propri turni (imposto anche dal server).
- Trasparenza: ciò che si scrive in Noi lo leggono entrambi, subito.
- Le notifiche di Noi non mostrano il contenuto.
- Scartati: Dialogo con l'AI (tolto su richiesta), chiamate, vocali, turni automatici, promemoria, copertura di foto e GIF, collegamento a conti veri, lettura dei turni da foto (provata, non affidabile), catalogo di GIF per adulti.

## Pagine
- **Chat**: testo, emoji, foto, fotocamera, GIF (raccolta "Le nostre", 30 animazioni "Pronte"), risposte, reazioni, spunte, preferiti, copia, link apribili, foto ingrandibili, esportazione. Se si è in fondo si resta in fondo (`fondo`), altrimenti compare "Nuovo messaggio". Fotocamera fuori dalla casella; mentre si scrive, più, GIF e fotocamera si nascondono (`compri`). Ultimi 300 messaggi, gli altri a richiesta.
- **Noi**: "Mi è piaciuto", "Vorrei di più", "Mi ha pesato"; numerino sulle cose dell'altro non ancora viste, che sparisce aprendo la sezione (`vistoNoi`, per entrambi); "Ne abbiamo parlato"; proposta del primo giorno libero insieme; Intimità con commenti, in alto. Tolti su richiesta: tasti "Ti ho letto" e "Parlane con l'AI" sulle frasi.
- **Calendario**: turni (1, 2, 3 per `s`; M, P per `e`; L libero; ? non lo so) e impegni. Nei dati mattino e pomeriggio sono sempre `1` e `2`, libero è `R` (i vecchi `F` valgono uguale). Sotto il mese: tasto dei turni (resta visibile mentre si inseriscono), impegni del mese, legenda apribile. Pallini dei giorni passati più chiari.
- **Crescita**: obiettivi per anno (3 a testa e 3 insieme) con passi e "Proponi i passi"; due salvadanai virtuali, quello d'investimento ha Versa, Guadagno, Perdita; materiali.
- **Ricordi**: album con una descrizione facoltativa a testa.

## Dati (Supabase, progetto indicato in `index.html`)
- `voci(id, tipo, dati jsonb, creato, aggiornato, da)`: ogni elemento è una riga, con id `tipo-<id>`. Tipi: msgs, turni, ev, foto, ob, mat, belle, mig, inti, salv, letto, gif. Restano righe di tipo `ai` del vecchio Dialogo: l'app le ignora, non vanno cancellate senza una richiesta esplicita. Un tipo nuovo va aggiunto al vincolo `voci_tipo_check` e a `LISTE`.
- `membri(user_id, ruolo s|e, nome)`: chi può entrare. `iscrizioni_push`: telefoni con notifiche. `config_server`: solo server.
- Accesso ai soli membri con RLS (`privato.e_membro()`). Il trigger `privato.turni_propri()` lascia cambiare a ognuno solo la propria metà di un turno.
- File nell'archivio privato `file`, mostrati con indirizzi temporanei (`data-file`).
- Sincronizzazione: `save()` confronta lo stato `S` con `salvati` e invia solo le differenze, le righe mancanti vengono eliminate. Le modifiche dell'altro arrivano in tempo reale. **Non svuotare mai le liste di `S` prima del caricamento completo.**
- Prima di cambiare il database: solo migrazioni che aggiungono, mai cancellare dati esistenti.

## Funzioni server (Edge Functions, il codice sta su Supabase)
- `ai`: era del Dialogo, non più usata dall'app.
- `passi`: passi per un obiettivo, modello `openai/gpt-oss-120b` su Groq.
- `notifica`: notifiche push, prova e registro degli esiti.
- `gif`: chiave GIPHY per una ricerca ora non visibile nell'app.
- `turni`: spenta, si può eliminare dal pannello.

Tutte controllano da sé che chi chiama sia un membro. Le chiavi stanno nei segreti di Supabase e le inserisce il proprietario.

## Come lavorare
1. Leggi la parte di codice interessata, modifica `index.html`.
2. `python3 prove/prova.py`: deve finire con `errori []`. Guarda le schermate a 360 e 390 px.
3. Commit e push su `main`. Chi usa l'app chiude e riapre.
4. Niente password, chiavi o testo dei messaggi in codice e registri.

## In sospeso
- Ricordi, da rivedere: "Un anno fa oggi" e caricamento di più foto insieme.
- Backup completo in un file: rimandato.
- Collegare il salvadanaio della casa al suo obiettivo: proposto, non deciso.

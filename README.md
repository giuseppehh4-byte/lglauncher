# Sito Ufficiale LGLauncher (Firebase Hosting)

Questo pacchetto contiene il sito web ufficiale di **LGLauncher** pronto per essere pubblicato su **Firebase Hosting**.

## Struttura delle cartelle

- `public/index.html` — Pagina principale del sito con presentazione delle funzionalità 3D del launcher, sezione **Download** e **Sezione Versioni**.
- `public/logo.svg` e `public/icon.png` — Logo ufficiale di LGLauncher.
- `public/releases/` — **Cartella dove inserire i tuoi file `.exe`** (es. `LGLauncher-Setup-1.0.0.exe`).
- `public/releases/versions.json` — Elenco delle versioni visualizzate automaticamente sul sito.
- `AGGIORNA_E_DEPLOY.bat` — Script rapido per Windows che rileva automaticamente tutti i file `.exe` messi in `public/releases/`, aggiorna `versions.json` e lancia `firebase deploy`.
- `firebase.json` e `.firebaserc` — Configurazione Firebase Hosting (con header di download automatico per i file `.exe`).

## Prima configurazione (solo la prima volta)

1. Installa Firebase CLI (se non lo hai già):
   ```bash
   npm install -g firebase-tools
   ```
2. Accedi al tuo account Google:
   ```bash
   firebase login
   ```
3. Apri `.firebaserc` e sostituisci `IL-TUO-PROJECT-ID-FIREBASE` con l'ID del tuo progetto creato nella console Firebase (oppure esegui `firebase use --add`).

## Come aggiungere una nuova versione `.exe` e pubblicarla

1. Copia il file `.exe` compilato dentro la cartella:
   `public/releases/`
2. Fai doppio click su **`AGGIORNA_E_DEPLOY.bat`** (oppure esegui `python aggiorna_versioni.py` e poi `firebase deploy`).
3. Il sito online si aggiornerà subito mostrando il nuovo file `.exe` nella sezione **Download** e nella **Sezione Versioni**.

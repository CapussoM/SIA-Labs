# Lab 7 · Una notifica quando Claude ti aspetta

**Obiettivo:** un hook utente che mostra una notifica desktop quando Claude attende un tuo permesso.

## Passi

1. Apri `~/.claude/settings.json` e aggiungi l'oggetto `hooks` di `soluzione/settings-macos.json`
   o `soluzione/settings-linux.json`. Se `hooks` esiste già, aggiungi solo la chiave `Notification` al suo interno.
2. In Claude Code controlla che l'hook sia registrato:
   ```text
   /hooks
   ```
3. Premi Shift+Tab finché compare "manual mode on", chiedi una modifica a un file e passa a un'altra finestra.

## Cosa osservare

La notifica arriva dopo qualche secondo di attesa sulla richiesta di permesso, non a ogni risposta.

## Se non compare nulla

- macOS: Script Editor deve avere il permesso per le notifiche (Impostazioni di sistema › Notifiche).
- Linux: serve `notify-send` (pacchetto libnotify).
- Con matcher vuoto l'hook scatta per tutti i tipi di notifica, compreso `idle_prompt`.

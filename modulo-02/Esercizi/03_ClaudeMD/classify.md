# Cosa va nel CLAUDE.md?

Il CLAUDE.md dà a Claude un contesto stabile sul progetto, ma va tenuto corto: un post-it, non un manuale. Ricorda che viene caricato in **ogni** richiesta.

Per ognuna di queste voci decidi, da solo o con il vicino di banco: **dentro** il CLAUDE.md o **fuori**? Se fuori, dove la metteresti?

| Voce | Dentro o fuori? | Perché |
|---|---|---|
| Tutto il codice sorgente di `routes.py` | | |
| La documentazione completa delle API, con esempi | | |
| Il comando per lanciare i test del progetto | | |
| Nome e scopo del progetto, in una riga | | |
| Le convenzioni di codice principali | | |
| Le firme delle funzioni, che Claude può leggere dai file | | |
| «I commenti nel codice vanno scritti in italiano» | | |
| «Non modificare mai il file `.env`» | | |

**Cosa osservare:** la domanda giusta è «Claude può ricavarlo da solo leggendo il progetto?». Se sì, nel CLAUDE.md è solo peso. E una regola che non deve avere eccezioni (l'ultima voce) è meglio affidarla a qualcosa che la *applica*, non a una riga che Claude *decide* di seguire: lo vedrai con gli hook in `11_Estensioni/hook.md`.

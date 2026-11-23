# Riformula, non rincorrere

Quando Claude prende una strada sbagliata, correggerlo nella stessa conversazione lascia il tentativo sbagliato nel contesto. Il rewind lo toglie.

Start Claude Code with `claude` in una copia del progetto (`cp -R music-analytics-api music-lab-riformula`).

1. `migliora questo progetto` e premi **Esc** appena vedi che va fuori strada.
2. A prompt vuoto **Esc Esc**, scegli `migliora questo progetto`, ripristina codice e conversazione.
3. Riscrivi con più contesto: `proponi 3 miglioramenti di leggibilità per @routes.py, senza modificare nulla`
4. Prova **Riassumi da qui**: Esc Esc, scegli un messaggio a metà conversazione, scegli l'opzione di riassunto. Poi `/context`.

When done, type `/exit` to exit Claude Code.

**Cosa osservare:** Esc (interrompere) ed Esc Esc (tornare indietro) sono due gesti diversi. «Riassumi da qui» è un `/compact` mirato su una parte della conversazione.

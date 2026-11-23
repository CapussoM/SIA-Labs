#!/usr/bin/env node
// Server MCP "segnalazioni": soluzione di riferimento del progetto finale.
// Stdio, senza dipendenze. I dati sono nel file indicato da SEGNALAZIONI_FILE.

import { createInterface } from 'node:readline';
import { readFileSync, writeFileSync } from 'node:fs';

const FILE = process.env.SEGNALAZIONI_FILE || new URL('./segnalazioni.json', import.meta.url).pathname;
const STATI = ['aperta', 'in_corso', 'chiusa'];
const PRIORITA = ['alta', 'media', 'bassa'];

const carica = () => JSON.parse(readFileSync(FILE, 'utf8'));
const salva = dati => writeFileSync(FILE, JSON.stringify(dati, null, 2) + '\n');
const testo = (t, isError = false) => ({ content: [{ type: 'text', text: t }], isError });

const TOOLS = [
  {
    name: 'cerca_segnalazioni',
    description: 'Cerca le segnalazioni del supporto clienti, filtrando per stato, priorità o area. Usalo per domande su cosa è urgente, cosa è aperto o cosa riguarda una parte del sito.',
    inputSchema: {
      type: 'object',
      properties: {
        stato: { type: 'string', enum: STATI },
        priorita: { type: 'string', enum: PRIORITA },
        area: { type: 'string', description: 'Per esempio checkout, carrello, catalogo' }
      }
    }
  },
  {
    name: 'aggiorna_stato',
    description: 'Cambia lo stato di una segnalazione. Modifica i dati: usalo solo quando l\'utente chiede esplicitamente di aggiornare o chiudere una segnalazione.',
    inputSchema: {
      type: 'object',
      properties: {
        id: { type: 'integer' },
        stato: { type: 'string', enum: STATI }
      },
      required: ['id', 'stato']
    }
  }
];

function chiamaTool(nome, args = {}) {
  if (nome === 'cerca_segnalazioni') {
    const trovate = carica().filter(s =>
      (!args.stato || s.stato === args.stato) &&
      (!args.priorita || s.priorita === args.priorita) &&
      (!args.area || s.area === args.area));
    if (trovate.length === 0) return testo('Nessuna segnalazione con questi filtri.');
    return testo(trovate.map(s => `#${s.id} [${s.priorita}] [${s.stato}] ${s.area}: ${s.titolo}`).join('\n'));
  }
  if (nome === 'aggiorna_stato') {
    if (!STATI.includes(args.stato)) return testo(`Stato non valido. Valori ammessi: ${STATI.join(', ')}.`, true);
    const dati = carica();
    const s = dati.find(x => x.id === args.id);
    if (!s) return testo(`La segnalazione #${args.id} non esiste. Usa cerca_segnalazioni per trovare l'id giusto.`, true);
    const prima = s.stato;
    s.stato = args.stato;
    salva(dati);
    return testo(`Segnalazione #${s.id}: stato da "${prima}" a "${s.stato}".`);
  }
  throw { code: -32602, message: `Strumento sconosciuto: ${nome}` };
}

const RESOURCES = [{ uri: 'segnalazioni://aperte', name: 'Segnalazioni aperte', mimeType: 'application/json' }];

const PROMPTS = [{
  name: 'riepilogo_settimana',
  description: 'Prepara il riepilogo settimanale delle segnalazioni per il team',
  arguments: [{ name: 'area', description: 'Area da riassumere (facoltativa)', required: false }]
}];

function gestisci({ method, params = {} }) {
  switch (method) {
    case 'initialize':
      return {
        protocolVersion: params.protocolVersion,
        capabilities: { tools: {}, resources: {}, prompts: {} },
        serverInfo: { name: 'segnalazioni', version: '1.0.0' },
        instructions: 'Segnalazioni del supporto clienti del negozio online: cercale per stato, priorità o area; aggiorna lo stato solo su richiesta esplicita.'
      };
    case 'ping': return {};
    case 'tools/list': return { tools: TOOLS };
    case 'tools/call': return chiamaTool(params.name, params.arguments);
    case 'resources/list': return { resources: RESOURCES };
    case 'resources/read':
      if (params.uri !== 'segnalazioni://aperte') throw { code: -32002, message: `Risorsa non trovata: ${params.uri}` };
      return { contents: [{ uri: params.uri, mimeType: 'application/json', text: JSON.stringify(carica().filter(s => s.stato !== 'chiusa'), null, 2) }] };
    case 'prompts/list': return { prompts: PROMPTS };
    case 'prompts/get': {
      if (params.name !== 'riepilogo_settimana') throw { code: -32602, message: `Prompt sconosciuto: ${params.name}` };
      const area = params.arguments?.area;
      return {
        messages: [{
          role: 'user',
          content: { type: 'text', text: `Usa cerca_segnalazioni${area ? ` per l'area ${area}` : ''} e scrivi il riepilogo settimanale per il team: numeri per stato e priorità, le tre più urgenti, una proposta di priorità per la prossima settimana.` }
        }]
      };
    }
    default: throw { code: -32601, message: `Metodo non supportato: ${method}` };
  }
}

const invia = obj => process.stdout.write(JSON.stringify(obj) + '\n');

createInterface({ input: process.stdin }).on('line', riga => {
  if (!riga.trim()) return;
  let msg;
  try { msg = JSON.parse(riga); } catch { return invia({ jsonrpc: '2.0', id: null, error: { code: -32700, message: 'JSON non valido' } }); }
  console.error(`[segnalazioni] ${msg.method}`);
  if (msg.id === undefined) return;
  try { invia({ jsonrpc: '2.0', id: msg.id, result: gestisci(msg) }); }
  catch (e) { invia({ jsonrpc: '2.0', id: msg.id, error: { code: e.code ?? -32603, message: e.message ?? String(e) } }); }
});

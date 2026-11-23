#!/usr/bin/env node
// Server MCP "negozio" scritto da zero, senza dipendenze.
// Trasporto stdio: un messaggio JSON-RPC per riga su stdin, risposte su stdout.
// Regola d'oro: su stdout solo protocollo. I log vanno su stderr.

import { createInterface } from 'node:readline';

const CATALOGO = [
  { id: 1, nome: 'Penna a sfera', prezzo: 2.0, categoria: 'cancelleria', disponibili: 120 },
  { id: 2, nome: 'Quaderno A4', prezzo: 5.0, categoria: 'cancelleria', disponibili: 45 },
  { id: 3, nome: 'Zaino da città', prezzo: 49.9, categoria: 'borse', disponibili: 8 },
  { id: 4, nome: 'Borraccia termica', prezzo: 19.5, categoria: 'casa', disponibili: 0 },
  { id: 5, nome: 'Lampada da scrivania', prezzo: 34.0, categoria: 'casa', disponibili: 14 }
];
const SCONTI = { BENVENUTO: 10, BLACKFRIDAY: 30 };

// ---------- Strumenti (tools) ----------
const TOOLS = [
  {
    name: 'cerca_prodotti',
    description: 'Cerca nel catalogo del negozio per nome o categoria. Restituisce id, nome, prezzo e disponibilità.',
    inputSchema: {
      type: 'object',
      properties: { testo: { type: 'string', description: 'Parola da cercare nel nome o nella categoria' } },
      required: ['testo']
    }
  },
  {
    name: 'totale_ordine',
    description: 'Calcola il totale di un ordine dato un elenco di righe {id, quantita} e un codice sconto facoltativo.',
    inputSchema: {
      type: 'object',
      properties: {
        righe: {
          type: 'array',
          items: {
            type: 'object',
            properties: { id: { type: 'integer' }, quantita: { type: 'integer', minimum: 1 } },
            required: ['id', 'quantita']
          }
        },
        codice_sconto: { type: 'string' }
      },
      required: ['righe']
    }
  },
  {
    name: 'crea_ordine',
    description: 'Registra un ordine confermato dal cliente. Da usare solo dopo una conferma esplicita.',
    inputSchema: {
      type: 'object',
      properties: {
        righe: {
          type: 'array',
          items: {
            type: 'object',
            properties: { id: { type: 'integer' }, quantita: { type: 'integer', minimum: 1 } },
            required: ['id', 'quantita']
          }
        }
      },
      required: ['righe']
    },
    _meta: { 'anthropic/requiresUserInteraction': true }
  }
];

function testo(t, isError = false) {
  return { content: [{ type: 'text', text: t }], isError };
}

function chiamaTool(nome, args = {}) {
  if (nome === 'cerca_prodotti') {
    const q = String(args.testo || '').toLowerCase();
    const trovati = CATALOGO.filter(p => p.nome.toLowerCase().includes(q) || p.categoria.includes(q));
    if (trovati.length === 0) return testo(`Nessun prodotto trovato per "${args.testo}".`);
    return testo(JSON.stringify(trovati, null, 2));
  }
  if (nome === 'totale_ordine') {
    let totale = 0;
    for (const r of args.righe || []) {
      const p = CATALOGO.find(x => x.id === r.id);
      if (!p) return testo(`Prodotto ${r.id} inesistente.`, true);
      if (r.quantita > p.disponibili) return testo(`Disponibili solo ${p.disponibili} pezzi di "${p.nome}".`, true);
      totale += p.prezzo * r.quantita;
    }
    if (args.codice_sconto) {
      const s = SCONTI[args.codice_sconto];
      if (!s) return testo(`Codice sconto "${args.codice_sconto}" non valido.`, true);
      totale -= totale * s / 100;
    }
    return testo(`Totale: ${totale.toFixed(2)} EUR`);
  }
  if (nome === 'crea_ordine') {
    const numero = Math.floor(Math.random() * 90000) + 10000;
    console.error(`[negozio] ordine ${numero}: ${JSON.stringify(args.righe)}`);
    return testo(`Ordine ${numero} registrato (esempio: nessun dato viene salvato).`);
  }
  throw { code: -32602, message: `Strumento sconosciuto: ${nome}` };
}

// ---------- Risorse (resources) ----------
const RESOURCES = [
  { uri: 'catalogo://prodotti', name: 'Catalogo completo', mimeType: 'application/json' },
  { uri: 'catalogo://sconti', name: 'Codici sconto attivi', mimeType: 'application/json' }
];

function leggiRisorsa(uri) {
  if (uri === 'catalogo://prodotti') return JSON.stringify(CATALOGO, null, 2);
  if (uri === 'catalogo://sconti') return JSON.stringify(SCONTI, null, 2);
  throw { code: -32002, message: `Risorsa non trovata: ${uri}` };
}

// ---------- Prompt ----------
const PROMPTS = [
  {
    name: 'scheda_prodotto',
    description: 'Scrive una scheda prodotto per il sito partendo dal catalogo',
    arguments: [{ name: 'id', description: 'Id del prodotto', required: true }]
  }
];

function prendiPrompt(nome, args = {}) {
  if (nome !== 'scheda_prodotto') throw { code: -32602, message: `Prompt sconosciuto: ${nome}` };
  const p = CATALOGO.find(x => String(x.id) === String(args.id));
  if (!p) throw { code: -32602, message: `Prodotto ${args.id} inesistente` };
  return {
    description: `Scheda per ${p.nome}`,
    messages: [{
      role: 'user',
      content: {
        type: 'text',
        text: `Scrivi una scheda prodotto di 80 parole per il sito, tono amichevole, per questo articolo:\n${JSON.stringify(p)}\nSe non è disponibile, invita a iscriversi agli avvisi.`
      }
    }]
  };
}

// ---------- Instradamento JSON-RPC ----------
function gestisci(msg) {
  const { method, params = {} } = msg;
  switch (method) {
    case 'initialize':
      return {
        protocolVersion: params.protocolVersion, // per il corso: accettiamo la versione proposta dal client
        capabilities: { tools: {}, resources: {}, prompts: {} },
        serverInfo: { name: 'negozio', version: '1.0.0' },
        instructions: 'Usa questi strumenti per domande su prodotti, prezzi, disponibilità e totali degli ordini del negozio.'
      };
    case 'ping':
      return {};
    case 'tools/list':
      return { tools: TOOLS };
    case 'tools/call':
      return chiamaTool(params.name, params.arguments);
    case 'resources/list':
      return { resources: RESOURCES };
    case 'resources/read':
      return { contents: [{ uri: params.uri, mimeType: 'application/json', text: leggiRisorsa(params.uri) }] };
    case 'prompts/list':
      return { prompts: PROMPTS };
    case 'prompts/get':
      return prendiPrompt(params.name, params.arguments);
    default:
      throw { code: -32601, message: `Metodo non supportato: ${method}` };
  }
}

function invia(obj) {
  process.stdout.write(JSON.stringify(obj) + '\n');
}

const rl = createInterface({ input: process.stdin });
rl.on('line', riga => {
  if (!riga.trim()) return;
  let msg;
  try {
    msg = JSON.parse(riga);
  } catch {
    return invia({ jsonrpc: '2.0', id: null, error: { code: -32700, message: 'JSON non valido' } });
  }
  console.error(`[negozio] ${msg.method}`); // log su stderr, mai su stdout
  if (msg.id === undefined) return; // notifica (es. notifications/initialized): nessuna risposta
  try {
    invia({ jsonrpc: '2.0', id: msg.id, result: gestisci(msg) });
  } catch (e) {
    invia({ jsonrpc: '2.0', id: msg.id, error: { code: e.code ?? -32603, message: e.message ?? String(e) } });
  }
});

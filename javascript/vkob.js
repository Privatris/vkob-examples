// A small client for the Vkob API, shared by the examples. No package to install.
import { readFile } from 'node:fs/promises'
import { extname } from 'node:path'
import { loadEnvFile } from 'node:process'
import { fileURLToPath } from 'node:url'

try { loadEnvFile(fileURLToPath(new URL('../.env', import.meta.url))) } catch { /* the key can also come from the shell */ }
const URL_ = process.env.VKOB_URL ?? 'https://portal.vkob.com'
export const sample = name => fileURLToPath(new URL(`../samples/${name}`, import.meta.url))

// Vkob recognises PDF, Office files and pictures from their content. These need their type.
const TYPES = { '.csv': 'text/csv', '.json': 'application/json', '.xml': 'application/xml', '.html': 'text/html', '.eml': 'message/rfc822' }

async function send(route, headers, body, tries = 4) {
  if (!process.env.VKOB_KEY) throw new Error('VKOB_KEY is not set. Copy .env.example to .env and paste your key.')
  for (let n = 1; ; n++) {
    const r = await fetch(`${URL_}/v1/${route}`, {
      method: 'POST', body, headers: { Authorization: `Bearer ${process.env.VKOB_KEY}`, ...headers },
    })
    if (r.ok) return r
    // Busy, or too many requests this minute: the answer says how long to wait.
    // The daily limit has no Retry-After, so the program stops at once.
    const wait = Number(r.headers.get('Retry-After'))
    if (!wait || n === tries) {
      const answer = await r.json().catch(() => null)
      throw new Error(`${r.status} ${answer?.error?.message ?? r.statusText}`)
    }
    await new Promise(done => setTimeout(done, wait * 1000))
  }
}

// call('redact', { text: '...', replace: 'number' })
export const call = async (route, body) =>
  (await send(route, { 'Content-Type': 'application/json' }, JSON.stringify(body))).json()

// sendFile('redact', 'clients.csv', { replace: 'fake' }) returns the response
export async function sendFile(route, path, options) {
  const headers = { 'Content-Type': TYPES[extname(path).toLowerCase()] ?? 'application/octet-stream' }
  // A header takes plain ASCII only
  if (options) headers['X-VKOB-Options'] = JSON.stringify(options).replace(/[^\x20-\x7e]/g, c => `\\u${c.charCodeAt(0).toString(16).padStart(4, '0')}`)
  return send(`file/${route}`, headers, await readFile(path))
}

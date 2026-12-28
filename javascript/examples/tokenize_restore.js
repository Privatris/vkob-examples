// Hide values from an assistant, then put them back in its answer
import { call } from '../vkob.js'

const ask = async prompt => `Reply to send: ${prompt}` // your assistant goes here

const masked = await call('tokenize', { text: 'Write to nadia.ferreira@example.com or call 902-555-0147.' })
console.log('Masked:  ', masked.text)

// The vault holds the real values: keep it on your side
const answer = await ask(masked.text)
console.log('Restored:', (await call('restore', { text: answer, vault: masked.vault })).text)

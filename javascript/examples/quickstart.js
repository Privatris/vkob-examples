// Mask a text
import { call } from '../vkob.js'

console.log((await call('redact', { text: 'Hi, Nadia Ferreira here. Call me at 902-555-0147.' })).text)

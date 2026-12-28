// The ways to replace a value
import { call } from '../vkob.js'

const text = 'Nadia Ferreira (nadia.ferreira@example.com) paid with 4111 1111 1111 1111.'
for (const way of ['label', 'number', 'mask', 'fake', 'remove']) {
  console.log(way.padEnd(8), (await call('redact', { text, replace: way })).text)
}

// One way for each type, and "default" for the others
const mixed = { default: 'label', email: 'fake', payment_card: { as: 'mask', keep_last: 4 } }
console.log('mixed'.padEnd(8), (await call('redact', { text, replace: mixed, locale: 'en_CA' })).text)

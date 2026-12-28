// Encrypt values with your own key, then read them again
import { call } from '../vkob.js'

const key = 'keep-this-key-on-your-side' // made up for the example: use a long random one, outside your code

const hidden = await call('redact', { text: 'Write to nadia.ferreira@example.com.', replace: 'encrypt', key })
console.log(hidden.text)
console.log((await call('decrypt', { text: hidden.text, key })).text)

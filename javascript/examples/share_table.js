// Give a table made-up names and numbers, so that it can be shown or used in a test
import { sample, sendFile } from '../vkob.js'

const r = await sendFile('redact', sample('clients.csv'), { replace: 'fake', locale: 'en_CA' })
console.log(await r.text())

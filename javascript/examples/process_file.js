// Mask a file: node examples/process_file.js FILE [OUTPUT]
import { mkdir, writeFile } from 'node:fs/promises'
import { basename, dirname, join } from 'node:path'
import { sample, sendFile } from '../vkob.js'

const source = process.argv[2] ?? sample('referral.docx')
const output = process.argv[3] ?? join('output', basename(source)) // give a .png name for a picture: it comes back as PNG

const r = await sendFile('redact', source)
await mkdir(dirname(output), { recursive: true })
await writeFile(output, Buffer.from(await r.arrayBuffer()))
console.log('Written:', output)

// What could not be read. Look at every masked scan or photo before you share it.
for (const [header, value] of r.headers) if (header.startsWith('x-vkob-')) console.log(`${header}: ${value || 'none'}`)

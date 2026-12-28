// List what was found in a text, with its place, type and score
import { readFile } from 'node:fs/promises'
import { call, sample } from '../vkob.js'

const text = await readFile(sample('ticket.txt'), 'utf8')

// The answer holds no value unless you ask for it with show_values: true.
// Positions count characters as Python does: use [...text].slice(start, end) if the text may hold emoji.
const { entities } = await call('detect', { text })
console.table(entities.map(e => ({ start: e.start, end: e.end, type: e.label, score: e.score, name: e.name_en })))

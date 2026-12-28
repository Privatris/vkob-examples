// Choose what to look for: some types, a ready list, values to leave alone, a minimum score
import { call } from '../vkob.js'

const text = 'Nadia Ferreira paid with 4111 1111 1111 1111. Write to support@example.com or nadia.ferreira@example.com.'
const show = async (title, settings) => console.log(title, (await call('redact', { text, ...settings })).text)

await show('Only cards:     ', { labels: ['payment_card'] })
await show('PCI list:       ', { profile: 'pci' })
await show('Allowed address:', { allow: ['support@example.com'] })
await show('Minimum score:  ', { min_score: { default: 0.5, person_name: 0.8 } })

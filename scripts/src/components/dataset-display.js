import {queryByHook} from '../util'

export default class {
  constructor (opts) {
    // Resource details links: shown only when the resource has details to show
    for (const item of queryByHook('resource-item', opts.el)) {
      const table = item.querySelector(':scope > [data-hook~=resource-details]')
      const link = queryByHook('show-resource-details', item)[0]
      if (!table || !link || !table.querySelector('tr')) continue
      link.hidden = false
      link.addEventListener('click', (e) => {
        e.preventDefault()
        table.hidden = !table.hidden
        link.setAttribute('aria-expanded', String(!table.hidden))
      })
    }
  }
}

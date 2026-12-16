import $ from 'jquery'

import {queryByHook} from '../util'
import {portolanDetails} from './dataset-preview'

export default class {
  constructor (opts) {
    const elements = {
      resourceItem: queryByHook('resource-item', opts.el)
    }

    // Resource details links: shown when there are details, or for Portolan files (filled in on first open)
    elements.resourceItem.each((index, item) => {
      if ($('table tr', item).length || item.dataset.portolan) {
        queryByHook('show-resource-details', item).show()
      }
    })
    elements.resourceItem.on('click', '[data-hook~=show-resource-details]', (e) => {
      const item = $(e.currentTarget).closest('[data-hook~=resource-item]')
      const table = item.children('[data-hook~=resource-details]')
      table.toggle()
      if (item[0].dataset.portolan && !table.data('loaded')) {
        table.data('loaded', true)
        fillPortolanDetails(table[0], item[0].dataset.portolan, item.find('[property="dcat:accessURL"]').attr('href'))
      }
      e.preventDefault()
    })
  }
}

async function fillPortolanDetails (table, collectionUrl, fileUrl) {
  const status = table.insertRow()
  status.insertCell().textContent = 'Loading details…'
  try {
    const rows = await portolanDetails(collectionUrl, fileUrl)
    status.remove()
    for (const [label, text, href] of rows) {
      const tr = table.insertRow()
      const th = document.createElement('th')
      th.textContent = label
      tr.append(th)
      const td = tr.insertCell()
      if (href) {
        const a = document.createElement('a')
        a.href = href
        a.textContent = text
        td.append(a)
      } else {
        td.textContent = text
      }
    }
  } catch (err) {
    console.error(err)
    status.cells[0].textContent = 'Details could not load.'
  }
}

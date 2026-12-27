/**
 * Usage:
 * <div data-component="datasets-list">
 *   <div class="datasets-count" data-hook="datasets-count"></div>
 *   <input type="search" data-hook="search-query" placeholder="Search..." class="form-control">
 *   <div data-hook="datasets-items"></div>
 * </div>
 *
 * Optionally, add filters to the component element such as
 *   data-organization="sample-department"
 *   data-category="education"
 */
import TmplDatasetItem from '../templates/dataset-item'
import {queryByHook, setContent, createDatasetFilters} from '../util'

// Fuse.js loads from jsDelivr on first search, pinned to an exact version, so the bundle has no dependencies
const FUSE_URL = 'https://cdn.jsdelivr.net/npm/fuse.js@7.5.0/dist/fuse.mjs'
const load = (url) => import(/* webpackIgnore: true */ url)

const EMPTY_STATE_HTML = '<p class="text-muted mt-3">No datasets match your search. Try a broader term.</p>'

function countLabel (n) {
  return n + ' dataset' + (n === 1 ? '' : 's')
}

function debounce (fn, ms) {
  let timer
  return (...args) => {
    clearTimeout(timer)
    timer = setTimeout(() => fn(...args), ms)
  }
}

export default class {
  constructor (opts) {
    const hook = (name) => queryByHook(name, opts.el)[0]
    const elements = {
      datasetsItems: hook('datasets-items'),
      datasetsCount: hook('datasets-count'),
      searchQuery: hook('search-query')
    }

    // Filter datasets and render in items container
    const filters = createDatasetFilters({
      organization: opts.params.organization ?? opts.el.dataset.organization,
      category: opts.params.category ?? opts.el.dataset.category
    })
    const filteredDatasets = opts.datasets.filter(filters)
    this._render(elements, filteredDatasets)

    // Search datasets listener
    if (!elements.searchQuery) return
    const searchFunction = this._createSearchFunction(filteredDatasets)
    let latest = 0
    const handleSearch = debounce(async (query) => {
      const ticket = ++latest
      const results = await searchFunction(query)
      if (ticket === latest) this._render(elements, results) // a slower, older search must not overwrite a newer one
    }, 150)
    elements.searchQuery.addEventListener('input', (e) => handleSearch(e.currentTarget.value))
  }

  _render (elements, datasets) {
    setContent(elements.datasetsItems, datasets.length ? datasets.map(TmplDatasetItem) : EMPTY_STATE_HTML)
    setContent(elements.datasetsCount, countLabel(datasets.length))
  }

  // Returns an async function that searches an array of datasets and resolves to the matches, best first
  _createSearchFunction (datasets) {
    let fuse
    const getFuse = () => {
      fuse = fuse || load(FUSE_URL).then(({default: Fuse}) => new Fuse(datasets, {
        keys: [
          {name: 'title', weight: 0.5},
          {name: 'tags', weight: 0.25},
          {name: 'notes', weight: 0.15},
          {name: 'resource_names', weight: 0.1}
        ],
        // Tuned on the catalog: catches typos ("campain finance") without matching most long descriptions
        threshold: 0.2,
        ignoreLocation: true, // a match anywhere in a long description counts
        minMatchCharLength: 2,
        shouldSort: true
      }))
      return fuse
    }
    return async function (query) {
      if (!query || query.trim().length === 0) return datasets
      try {
        return (await getFuse()).search(query).map((result) => datasets[result.refIndex])
      } catch (err) {
        // CDN unreachable: fall back to plain substring search
        console.error(err)
        fuse = null
        const q = query.toLowerCase()
        return datasets.filter((d) => ['title', 'notes', 'tags', 'resource_names']
          .some((key) => d[key] && String(d[key]).toLowerCase().includes(q)))
      }
    }
  }
}

export function queryByHook (hook, container = document) {
  return [...container.querySelectorAll(`[data-hook~=${hook}]`)]
}

export function queryByComponent (component, container = document) {
  return [...container.querySelectorAll(`[data-component~=${component}]`)]
}

// content: an HTML string or an array of them (from the templates)
export function setContent (container, content) {
  container.innerHTML = [].concat(content).join('')
}

// Meant to mimic Jekyll's slugify function
// https://github.com/jekyll/jekyll/blob/master/lib/jekyll/utils.rb#L142
export function slugify (text) {
  return text.toString().toLowerCase().trim()
    .replace(/[^ÆØÅæøåa-zA-Z0-9]/g, '-')  // Replace non-alphanumeric chars with -
    .replace(/\-\-+/g, '-')         // Replace multiple - with single -
    .replace(/^\-|\-$/i, '')        // Remove leading/trailing hyphen
}

// Groups an array by a given key or iteratee function
export function groupBy (items, iteratee) {
  const keyFn = typeof iteratee === 'function' ? iteratee : (item) => item[iteratee]
  return items.reduce((result, item) => {
    const key = keyFn(item)
    result[key] = result[key] || []
    result[key].push(item)
    return result
  }, {})
}

// Given an object of filters to use, returns a function to be used by filter()
export function createDatasetFilters (filters) {
  return function (dataset) {
    const conditions = []
    if (filters.organization) {
      conditions.push(dataset.organization && slugify(dataset.organization) === filters.organization)
    }
    if (filters.category) {
      conditions.push(dataset.category && slugify(dataset.category).indexOf(filters.category) !== -1)
    }
    return conditions.every(function (value) { return !!value })
  }
}

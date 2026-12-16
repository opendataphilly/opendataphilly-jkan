// Map and table preview of a dataset's Portolan (Source Cooperative) collections.
// Libraries load from jsDelivr only on pages that have a preview, so the site bundle stays small.
const CDN = 'https://cdn.jsdelivr.net/npm'
const MAPLIBRE = `${CDN}/maplibre-gl@6.22.0/dist/maplibre-gl`
const PMTILES = `${CDN}/pmtiles@4.5.0/+esm`
const HYPARQUET = `${CDN}/hyparquet@1.35.1/+esm`
const COMPRESSORS = `${CDN}/hyparquet-compressors@1.1.5/+esm` // Portolan files use ZSTD
const TABLE_ROWS = 100
// Protomaps basemap served by Portolan Tiles. Other styles: protomaps-light, protomaps-white, protomaps-dark
const BASEMAP_STYLE = 'https://tiles.portolan-sdi.org/basemaps/styles/protomaps-grayscale.json'

const load = (url) => import(/* webpackIgnore: true */ url)
const memo = (fn, cache = new Map()) => (key) => {
  if (!cache.has(key)) cache.set(key, fn(key))
  return cache.get(key)
}
const getJSON = memo((url) => fetch(url).then((r) => {
  if (!r.ok) throw new Error(`${r.status} ${url}`)
  return r.json()
}))

// [label, text, href?] rows describing one Portolan file, for its resource's Details table
export async function portolanDetails (collectionUrl, fileUrl) {
  const collection = await getJSON(collectionUrl)
  const asset = Object.values(collection.assets || {})
    .find((a) => new URL(a.href, collectionUrl).href === fileUrl) || {}
  const isTiles = asset.type === 'application/vnd.pmtiles'
  const date = (v) => v && String(v).slice(0, 10)
  const rows = [
    ['Rows', !isTiles && asset['table:row_count'] != null && Number(asset['table:row_count']).toLocaleString()],
    ['Projection', isTiles ? 'Web Mercator (EPSG:3857) vector tiles' : await parquetCrs(fileUrl).catch(() => null)],
    ['File size', asset['file:size'] && formatBytes(asset['file:size'])],
    ['Source last updated', date(asset['odp:source_updated'] || collection['odp:source_updated'])],
    ['Copy made', date(asset.created || asset.version || collection.updated)],
    ['Portolan collection', collection.title || collection.id, collectionUrl]
  ]
  return rows.filter((r) => r[1])
}

// GeoParquet keeps its CRS in the file's "geo" metadata; absent means OGC:CRS84 (WGS 84 lon/lat)
async function parquetCrs (url) {
  const hyparquet = await load(HYPARQUET)
  const metadata = await hyparquet.parquetMetadataAsync(await hyparquet.asyncBufferFromUrl({url}))
  const geo = (metadata.key_value_metadata || []).find((kv) => kv.key === 'geo')
  if (!geo) return 'None (table without geometry)'
  const {columns, primary_column: primary} = JSON.parse(geo.value)
  const crs = columns[primary].crs
  if (crs === undefined) return 'WGS 84 longitude/latitude (OGC:CRS84)'
  if (crs === null) return 'Not specified'
  if (typeof crs === 'string') return crs
  const id = crs.id ? `${crs.id.authority}:${crs.id.code}` : ''
  return [crs.name, id && `(${id})`].filter(Boolean).join(' ') || 'Custom'
}

function formatBytes (bytes) {
  const units = ['bytes', 'KB', 'MB', 'GB']
  let i = 0
  for (; bytes >= 1024 && i < units.length - 1; i++) bytes /= 1024
  return `${i ? bytes.toFixed(1) : bytes} ${units[i]}`
}

export default class {
  constructor (opts) {
    this.el = opts.el[0]
    this.select = this.el.querySelector('[data-hook=preview-select]')
    this.mapTab = this.el.querySelector('[data-hook=preview-map-tab]')
    this.tableTab = this.el.querySelector('[data-hook=preview-table-tab]')
    this.mapEl = this.el.querySelector('[data-hook=preview-map]')
    this.tableEl = this.el.querySelector('[data-hook=preview-table]')
    this.summary = this.el.querySelector('[data-hook=preview-summary]')
    this.tables = new Map()

    this.select.addEventListener('change', () => this.update())
    this.mapTab.addEventListener('shown.bs.tab', () => {
      if (!this.map) return
      this.map.resize() // fitting while the tab was hidden used a zero-size map
      this.map.fitBounds(this.bounds, {padding: 20, animate: false})
    })
    this.tableTab.addEventListener('shown.bs.tab', () => this.showTable())
    this.update()
  }

  get option () {
    return this.select.selectedOptions[0]
  }

  async update () {
    const option = this.option
    this.summary.textContent = 'Loading…'
    document.querySelectorAll('details[data-group]').forEach((d) => {
      if (d.dataset.group === option.textContent.trim()) d.open = true
    })
    try {
      const collection = await getJSON(option.value)
      if (option !== this.option) return // user switched again while loading
      const rows = collection['table:row_count']
      const updated = collection['odp:source_updated'] || collection.updated
      this.summary.textContent = [
        rows != null && `${rows.toLocaleString()} rows`,
        updated && `source updated ${updated.slice(0, 10)}`
      ].filter(Boolean).join(' · ')

      const hasMap = Boolean(option.dataset.pmtiles && styleHref(collection))
      this.mapTab.parentElement.hidden = !hasMap
      if (!hasMap) {
        window.bootstrap.Tab.getOrCreateInstance(this.tableTab).show()
      } else {
        await this.showMap(option, collection)
      }
      if (this.tableTab.classList.contains('active')) await this.showTable()
    } catch (err) {
      console.error(err)
      this.summary.textContent = 'The preview could not load. You can still download the files listed under Resources.'
    }
  }

  async showMap (option, collection) {
    const styleUrl = new URL(styleHref(collection), option.value).href
    const [style, basemap, maplibre, pmtiles] = await Promise.all([
      getJSON(styleUrl), getJSON(BASEMAP_STYLE), loadMaplibre(), load(PMTILES)])
    if (!this.protocol) {
      this.protocol = new pmtiles.Protocol()
      maplibre.addProtocol('pmtiles', this.protocol.tile)
    }
    const mapStyle = withBasemap(style, styleUrl, basemap)
    this.bounds = collection.extent.spatial.bbox[0]
    if (!this.map) {
      this.map = new maplibre.Map({container: this.mapEl, style: mapStyle, bounds: this.bounds, fitBoundsOptions: {padding: 20}})
      this.map.addControl(new maplibre.NavigationControl({showCompass: false}))
    } else {
      this.map.setStyle(mapStyle)
      this.map.fitBounds(this.bounds, {padding: 20, animate: false})
    }
    this.mapEl.setAttribute('aria-label', `Map of ${option.textContent.trim()}. The Table tab lists the same records.`)
  }

  async showTable () {
    const option = this.option
    const url = option.dataset.parquet
    if (!url) return
    if (!this.tables.has(url)) {
      this.tableEl.textContent = 'Loading table…'
      this.tables.set(url, renderTable(url).catch((err) => {
        this.tables.delete(url)
        throw err
      }))
    }
    try {
      const table = await this.tables.get(url)
      if (option === this.option) this.tableEl.replaceChildren(table)
    } catch (err) {
      console.error(err)
      this.tableEl.textContent = 'The table could not load. You can still download the file listed under Resources.'
    }
  }
}

let maplibrePromise
function loadMaplibre () {
  if (!maplibrePromise) {
    const css = document.createElement('link')
    css.rel = 'stylesheet'
    css.href = `${MAPLIBRE}.css`
    document.head.append(css)
    maplibrePromise = load(`${MAPLIBRE}.mjs`).then((m) => m.default || m)
  }
  return maplibrePromise
}

function styleHref (collection) {
  const styles = Object.values(collection.assets || {}).filter((a) => (a.roles || []).includes('style'))
  const style = styles.find((a) => a.roles.includes('default')) || styles[0]
  return style && style.href
}

// Portolan styles have no basemap and point at their PMTiles with a relative URL.
// Data layers go under the basemap's labels so street names stay readable.
function withBasemap (style, styleUrl, basemap) {
  const sources = {...basemap.sources}
  for (const [id, source] of Object.entries(style.sources)) {
    const url = source.url && source.url.replace(/^pmtiles:\/\/(?!https?:)(.*)$/,
      (m, path) => `pmtiles://${new URL(path, styleUrl).href}`)
    sources[id] = {...source, ...(url && {url})}
  }
  const layers = [...basemap.layers]
  const firstLabel = layers.findIndex((l) => l.type === 'symbol')
  layers.splice(firstLabel < 0 ? layers.length : firstLabel, 0, ...style.layers)
  return {...basemap, sources, layers}
}

async function renderTable (url) {
  const [hyparquet, {compressors}] = await Promise.all([load(HYPARQUET), load(COMPRESSORS)])
  const file = await hyparquet.asyncBufferFromUrl({url})
  const metadata = await hyparquet.parquetMetadataAsync(file)
  // Skip geometry and nested columns (e.g. bbox): they don't read well as text.
  const columns = hyparquet.parquetSchema(metadata).children
    .filter((c) => !c.children.length && !['GEOMETRY', 'GEOGRAPHY'].includes(c.element.logical_type && c.element.logical_type.type))
    .map((c) => c.element.name)
    .filter((name) => name !== 'geometry')
  const rows = await hyparquet.parquetReadObjects({file, metadata, columns, rowEnd: TABLE_ROWS, compressors})

  const table = document.createElement('table')
  table.className = 'table table-sm table-striped mb-0'
  const total = Number(metadata.num_rows)
  table.createCaption().textContent = `First ${rows.length.toLocaleString()} of ${total.toLocaleString()} rows`
  const head = table.createTHead().insertRow()
  for (const name of columns) {
    const th = document.createElement('th')
    th.scope = 'col'
    th.textContent = name
    head.append(th)
  }
  const body = table.createTBody()
  for (const row of rows) {
    const tr = body.insertRow()
    for (const name of columns) tr.insertCell().textContent = formatValue(row[name])
  }
  return table
}

function formatValue (value) {
  if (value == null) return ''
  if (value instanceof Date) return value.toISOString().replace('T00:00:00.000Z', '').replace('.000Z', 'Z')
  if (typeof value === 'object') return JSON.stringify(value, (k, v) => typeof v === 'bigint' ? v.toString() : v)
  const text = String(value)
  return text.length > 200 ? `${text.slice(0, 200)}…` : text
}

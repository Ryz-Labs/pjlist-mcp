/** Server-side only. Pass an Enterprise API key from your secret store. */
export async function get<T = unknown>(key: string, segments: string[], query: Record<string,string> = {}): Promise<T> {
  if (!key || !segments.length || segments.some(s => !s || s === '.' || s === '..')) throw Error('Invalid input')
  const url = new URL('https://www.pjlist.com/api/v1/' + segments.map(encodeURIComponent).join('/'))
  url.search = new URLSearchParams(query).toString()
  const response = await fetch(url, {headers:{Authorization:'Bearer '+key}, redirect:'error', signal:AbortSignal.timeout(15000)})
  if (!response.ok) throw Error('PJ List HTTP '+response.status)
  return await response.json() as T
}

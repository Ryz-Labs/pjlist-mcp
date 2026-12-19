/** Server-side only. Pass an Enterprise API key from your secret store. */
export async function get<T = unknown>(key: string, segments: string[], query: Record<string,string> = {}): Promise<T> {
  if (!key || !segments.length || segments.some(s => !s || s === '.' || s === '..')) throw Error('Invalid input')
  const url = new URL('https://www.pjlist.com/api/v1/' + segments.map(encodeURIComponent).join('/'))
  url.search = new URLSearchParams(query).toString()
  const response = await fetch(url, {headers:{Authorization:'Bearer '+key}, redirect:'error', signal:AbortSignal.timeout(15000)})
  if (!response.ok) throw Error('PJ List HTTP '+response.status)
  return await response.json() as T
}

/** PJ List uses stateless Streamable HTTP with JSON responses. */
export async function callTool<T = unknown>(key: string, name: string, args: Record<string,unknown>): Promise<T> {
  if (!key) throw Error('Missing PJ List API key')
  const version = '2025-11-25'
  const headers = new Headers({Authorization:'Bearer '+key, 'Content-Type':'application/json', Accept:'application/json, text/event-stream'})
  async function rpc(method: string, params: object, id?: number) {
    const response = await fetch('https://www.pjlist.com/api/mcp', {
      method:'POST', headers, redirect:'error', signal:AbortSignal.timeout(30000),
      body: JSON.stringify({jsonrpc:'2.0', method, params, id})
    })
    if (!response.ok) throw Error('PJ List HTTP '+response.status)
    if (id === undefined) return
    const body = await response.json()
    if (body.id !== id || body.error) throw Error('PJ List RPC error in '+method)
    return body.result
  }
  const hello = await rpc('initialize', {protocolVersion:version, capabilities:{}, clientInfo:{name:'pjlist-ts', version:'1.0.0'}}, 1)
  if (hello.protocolVersion !== version) throw Error('Unsupported MCP version')
  headers.set('MCP-Protocol-Version', version)
  await rpc('notifications/initialized', {})
  const result = await rpc('tools/call', {name, arguments:args}, 2)
  if (result.isError) throw Error('PJ List tool call failed')
  return result.structuredContent as T
}

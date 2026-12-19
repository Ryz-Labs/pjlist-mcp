import {get} from './pjlist.ts'
import assert from 'node:assert/strict'
globalThis.fetch=async (url,init)=>{
 assert.equal(url.toString(),'https://www.pjlist.com/api/v1/airports/KTEB')
 assert.equal(init.headers.Authorization,'Bearer test')
 return Response.json({icao:'KTEB'})
}
assert.equal((await get('test',['airports','KTEB'])).icao,'KTEB')
await assert.rejects(get('test',['..']))
import {callTool} from './pjlist.ts'
const calls=[]
globalThis.fetch=async (url,init)=>{
 assert.equal(url,'https://www.pjlist.com/api/mcp')
 const request=JSON.parse(init.body)
 calls.push(request.method)
 if(!request.id) return new Response(null,{status:202})
 if(request.id===1)return Response.json({id:1,result:{protocolVersion:request.params.protocolVersion}})
 assert.equal(request.params.arguments.icao,'KTEB')
 return Response.json({id:2,result:{structuredContent:{ok:true}}})
}
assert.ok((await callTool('test','get_airport',{icao:'KTEB'})).ok)
assert.deepEqual(calls,['initialize','notifications/initialized','tools/call'])

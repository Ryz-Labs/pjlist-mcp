import {get} from './pjlist.ts'
import assert from 'node:assert/strict'
globalThis.fetch=async (url,init)=>{
 assert.equal(url.toString(),'https://www.pjlist.com/api/v1/airports/KTEB')
 assert.equal(init.headers.Authorization,'Bearer test')
 return Response.json({icao:'KTEB'})
}
assert.equal((await get('test',['airports','KTEB'])).icao,'KTEB')
await assert.rejects(get('test',['..']))

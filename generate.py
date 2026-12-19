"""Build reference material and a tool selection benchmark from the public schema."""
import json
from pathlib import Path

def save(path, obj):
    Path(path).write_text(json.dumps(obj, indent=2, ensure_ascii=False)+'\n')

data=json.loads(Path('tools.json').read_text())
url=data['server']
for client,key in [('vscode','servers'),('cursor','mcpServers'),('claude-code','mcpServers')]:
    save('examples/'+client+'/mcp.json',{key:{'pjlist':{'type':'http','url':url}}})
prompts="""Find Gulfstream G700 across PJ List
Which five jets does Gulfstream make?
Show tech specs for the Gulfstream G700
Compare the G650 with the Global 7500
Which jets can carry eight from Teterboro to Farnborough?
How large is the Citation XLS fleet?
Show historical safety data for the Learjet 35
Break down the Gulfstream fleet
Look up registration N604WB
Find up to five G650s registered in Texas
List five operators in the ownership directory
Which Challenger 350s are under Wheels Up?
Which five fleets changed most over twelve months?
Show five deliveries registered in the past month
List five deregistrations from the past year
Find five Canadian Challenger 350 registrations
Give me a profile of Teterboro airport
What FBOs serve Van Nuys?
Find airports by the words Van Nuys
Summarize the last 30 days of activity at KTEB
What are the ten busiest airports this week?
Estimate a Challenger 350 landing fee at Teterboro
What customs information is available for Naples KAPF?
List the facilities at KTEB
Show reported conditions at Teterboro
Show the fuel benchmark series
What posted fuel prices are available at KMVY?
Find the ten cheapest reported fuel offers in California
Show a year of fuel history at KMVY
How many business jets are airborne now?
Show the Van Nuys flight board
Show seven days of G700 airborne history
What indices does PJ List track?
Pull the business aviation activity index
Show the used light jet market
Show a one-year preowned heatmap
What does the G550 market look like?
Compare Challenger 350, Praetor 600 and G280 markets
List Gulfstream deliveries
Find Miami empty legs by price
Summarize 90 days of empty legs from KOPF, KFLL and KMIA
Rank super midsize jet cards by rate
Find the three most recent research reports
Read the latest research report
Give me this week’s airport rankings""".splitlines()
docs=['# PJ List MCP tool reference',url,'Authenticate with PJ List through OAuth. All tools are read-only. Respect plan limits and check source dates.']
tests=[]
for i,t in enumerate(data['tools']):
    name=t['name']
    args=t['example']
    doc=['## '+name,t['title'],t['description'],'Plan requirement: '+t['plan'],*(f"- {p['name']} ({p['type']}, {'required' if p['required'] else 'optional'}) {p['description']}" for p in t['params']),'Example arguments','```json\n'+json.dumps(args,indent=2)+'\n```','[Connection guide](https://www.pjlist.com/mcp)']
    Path('docs/'+name+'.md').write_text('\n\n'.join(doc)+'\n')
    docs+=doc
    for q in [t['title']+' using '+json.dumps(args)]+([prompts[i]] if i<len(prompts) else []):
        tests.append(dict(id=len(tests)+1,prompt=q,tool=name,arguments=args))
assert len(tests)==100
save('cases.json',tests)
Path('llms-full.txt').write_text('\n\n'.join(docs)+'\n')

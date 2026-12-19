import json,sys
cases=json.load(open('cases.json'))
answers=json.load(open(sys.argv[1]))
by_id={item['id']:item for item in answers}
assert len(by_id)==len(answers) and set(by_id)<=set(c['id'] for c in cases)
for field in ['tool','arguments']:
    correct=sum(all(by_id[c['id']].get(k)==c[k] for k in (['tool'] if field=='tool' else ['tool','arguments'])) for c in cases if c['id'] in by_id)
    print(field, correct,'matches out of',len(answers),'submitted,',len(cases)-len(answers),'untested')

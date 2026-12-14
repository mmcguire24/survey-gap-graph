import json, sys
p = '/mnt/project-files/list-idea-agents/round5/refute/r1/verdicts.json'
v = json.load(open(p)); new = json.load(open(sys.argv[1]))
v['ideas'] = [i for i in v['ideas'] if i['id'] != new['id']] + [new]
json.dump(v, open(p, 'w'), indent=1)

from pathlib import Path as P
import json
data=[]
for e in ('ultra','max'):
 events=[json.loads(l) for l in P(e+'.jsonl').read_text(encoding='utf8').splitlines()]
 u=events[-1]['usage']
 t=json.loads(P(e+'.time').read_text())
 data.append([e,round(t['elapsed'],1),u['input_tokens'],u.get('cached_input_tokens',0),u['output_tokens']])
 P(e+'-usage.json').write_text(json.dumps(dict(**t,**events[0],usage=u,model="gpt-6.3-astra",provider="openai",effort=e),indent=2))
print(data)
P('index.html').write_text(P('template.txt').read_text(encoding='utf-8-sig').replace('DATA',json.dumps(data)),encoding='utf8')

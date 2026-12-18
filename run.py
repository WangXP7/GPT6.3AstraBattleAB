import subprocess,time,pathlib,json,sys,datetime
p=pathlib.Path
e=sys.argv[1]
a=['codex.exe','exec','--ephemeral','--skip-git-repo-check','-s','read-only','--json','-m','gpt-6.3-astra','-c','model_provider="openai"','-c','model_reasoning_effort="'+e+'"','-o',e+'.txt','-']
start=datetime.datetime.now().isoformat()
t=time.monotonic()
with open(e+'.jsonl','wb') as out,open(e+'.err','wb') as err:
 r=subprocess.run(a,input=p('brief.txt').read_text(encoding='utf-8-sig').encode(),stdout=out,stderr=err)
s=dict(start=start,elapsed=time.monotonic()-t,exit=r.returncode)
p(e+'.time').write_text(json.dumps(s))
print(s)
if r.returncode==0:
 h=p(e+'.txt').read_text(encoding='utf8')
 if '<html' in h.lower():p(e+'.html').write_text(h[h.lower().find('<!doctype'):h.lower().rfind('</html>')+7],encoding='utf8')

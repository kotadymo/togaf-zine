"""Structural checks for planning files; not a syllabus or manuscript accuracy audit."""
import csv, re
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(file):
    with (ROOT/file).open(encoding='utf-8',newline='') as f: return list(csv.DictReader(f))
def unique(vals): assert len(vals)==len(set(vals)), vals
eps={f'{i:03}' for i in range(1,61)}
lo=read('docs/syllabus-mapping.csv')
expected={'F':[12,1,26,9,6,5,3,1],'P':[11,4,4,9,15,3,3,19]}
assert {r['lo_id'] for r in lo}=={f'{level}{i}.{j}' for level,counts in expected.items() for i,n in enumerate(counts,1) for j in range(1,n+1)}
unique([r['lo_id'] for r in lo])
for r in lo:
    assert r['primary_episode'] in eps
    assert not r['supporting_episodes'] or set(r['supporting_episodes'].split(';'))<=eps
    assert r['klp'] and r['planned_evidence'] and r['status'] in {'planned','drafted','verified'}
    if r['status'] != 'planned': assert r['actual_evidence'], r['lo_id']
subs=read('docs/syllabus-subitems.csv')
unique([r['subitem_id'] for r in subs])
for r in subs:
    assert r['parent_lo'] in {a['lo_id'] for a in lo} and r['episode'] in eps
counts=Counter(r['parent_lo'] for r in subs)
assert counts['F2.1']==21 and counts['F7.3']==16 and counts['P8.5']==7
outline=(ROOT/'docs/article-outline.md').read_text()
assert set(re.findall(r'^## 第(\d{3})話 ',outline,re.M))==eps
assert len(re.findall(r'^## 第(\d{3})話 ',outline,re.M))==60
questions=read('docs/question-ledger.csv')
unique([r['question_id'] for r in questions])
assert len(questions)==222
assert Counter(r['episode'] for r in questions)=={e:40 if e=='058' else 8 if e=='059' else 3 for e in eps}
assert Counter(r['focus'] for r in questions if r['episode']=='058')=={'基礎概念':8,'ADM概要':14,'ADM技法':6,'ADM適用':4,'ガバナンス':3,'アーキテクチャ内容':5}
assert all(r['scoring']=='5/3/1/0' for r in questions if r['episode']=='059')
names=['stakeholders','sites','objectives','requirements','principles','capabilities','value-streams','data-assets','applications','technology','gaps','risks','work-packages','transition-states','decisions','artifacts','change-requests']
tables={n:read('data/'+n+'.csv') for n in names}
allids=set()
for n,rows in tables.items():
    ids=[r['id'] for r in rows]
    if n=='value-streams':
        unique([(r['id'],r['stage_no']) for r in rows])
        assert sorted(int(r['stage_no']) for r in rows)==list(range(1,6))
    else: unique(ids)
    assert set(ids).isdisjoint(allids)
    allids.update(ids)
# Semicolon lists in every declared FK field. No fuzzy name matches.
refs={'stakeholders':{},'sites':{},'objectives':{'owner':'ST'},'requirements':{'source':'ST','objective':'OBJ'},'principles':{'approver':'ST'},'capabilities':{'owner':'ST','objectives':'OBJ'},'value-streams':{'capabilities':'CAP'},'data-assets':{'owner':'ST','capabilities':'CAP'},'applications':{'capabilities':'CAP','data':'DAT','interfaces':'APP','owner':'ST'},'technology':{'applications':'APP'},'gaps':{'objects':None,'requirements':'REQ'},'risks':{'objects':'GAP','owner':'ST'},'work-packages':{'gaps':'GAP','dependencies':'WP','transition':'TA','owner':'ST'},'transition-states':{'scope':'SITE','new_packages':'WP','prerequisite':'TA'},'decisions':{'decision_maker':'ST','requirements':'REQ'},'artifacts':{'owner':'ST','approver':'ST','related':None},'change-requests':{'affected_requirements':'REQ','affected_gaps':'GAP','affected_packages':'WP','owner':'ST'}}
for n,fields in refs.items():
    for r in tables[n]:
        for f,prefix in fields.items():
            for x in filter(None,r[f].split(';')):
                assert x in allids and (prefix is None or x.startswith(prefix+'-')), (n,r['id'],f,x)
for ident in re.findall(r'\b(?:ST|SITE|OBJ|REQ|PR|CAP|VS|DAT|APP|TEC|GAP|RISK|WP|TA|DEC|ART|CR)-\d{2}\b',outline):
    assert ident in allids,ident
wps={r['id']:r for r in tables['work-packages']}
def visit(w,trail):
    assert w not in trail, f'cycle: {trail} -> {w}'
    for dep in filter(None,wps[w]['dependencies'].split(';')): visit(dep,trail+[w])
for w in wps: visit(w,[])
assert sum(int(r['cost_KC']) for r in wps.values())==500
states={r['id']:r for r in tables['transition-states']}
assert sum(int(wps[w]['cost_KC']) for w in states['TA-01']['new_packages'].split(';'))==310
assert sum(int(wps[w]['cost_KC']) for w in states['TA-02']['new_packages'].split(';'))==190
for w,r in wps.items():
    assert w in states[r['transition']]['new_packages'].split(';')
    assert all(int(wps[d]['transition'][-2:])<=int(r['transition'][-2:]) for d in filter(None,r['dependencies'].split(';')))
assert set(wps)==set(states['TA-01']['new_packages'].split(';')+states['TA-02']['new_packages'].split(';'))
reqs={r['id'] for r in tables['requirements'] if r['state']=='approved'}
assert reqs=={x for r in tables['gaps'] for x in r['requirements'].split(';')}
assert {r['id'] for r in tables['gaps']}=={x for r in wps.values() for x in r['gaps'].split(';')}
assert sum(int(r['requests_month']) for r in tables['sites'])==1000
for r in tables['risks']:
    assert int(r['score'])==int(r['probability'])*int(r['impact'])
    assert int(r['residual_score'])==int(r['residual_p'])*int(r['residual_i'])
    assert int(r['residual_score'])<=int(r['score'])
for r in tables['objectives']:
    b,t,a=map(float,[r['baseline'],r['target'],r['final_simulated']])
    assert (b>=t>=a) if r['id']!='OBJ-04' else (b<=t<=a)
for r in tables['artifacts']:
    assert r['draft_episode'] in eps
    if r['approval_episode']: assert r['approval_episode'] in eps and r['draft_episode']<=r['approval_episode']
assert len(tables['artifacts'])==16
assert tables['requirements'][-1]['state']=='proposed' and tables['requirements'][-1]['first_episode']=='052'
print(f'PASS: {len(lo)} numbered LOs, {len(subs)} subitems, {len(eps)} episodes, {len(questions)} tracked questions; {len(tables)} case CSVs, {sum(len(v) for v in tables.values())} rows; foreign keys, WP cycles, transition costs, indicators and risk arithmetic checked.')
print('NOTE: official current syllabus text/KLP, article technical accuracy and actual Blogger appearance require separate verification.')

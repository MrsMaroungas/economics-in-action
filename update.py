"""Generate a new weekly edition. On failure leave the published edition untouched."""
import json, os, re, datetime, pathlib
from zoneinfo import ZoneInfo
from openai import OpenAI
p=pathlib.Path('index.html'); original=p.read_text(); pattern=r'(<script id="edition-data" type="application/json">)(.*?)(</script>)'; match=re.search(pattern,original,re.S); editions=json.loads(match[2]); today=datetime.datetime.now(ZoneInfo('Australia/Sydney')).date().isoformat()
if editions[0]['date']==today and not editions[0].get('seed'): print('Already updated'); raise SystemExit(0)
example=editions[0].copy();example['date']=today;example['seed']=False
prompt=f'''Create a student-friendly NSW HSC Year 12 economics weekly edition for {today} (Sydney). Search current primary sources: ABS, RBA, Australian Treasury, IMF, OECD, Fed, Westpac/NAB as appropriate. Read actual dated releases and compare with prior edition. Return ONLY one valid JSON object, no markdown, matching the structure and indicator IDs of this example: {json.dumps(example,ensure_ascii=False)}. Use verified figures, dates and direct HTTPS source URLs; no invented values. If unavailable, mark explicitly as unavailable or carry forward with original period and label. Compare each indicator with previous edition, quarter and year where comparable, otherwise say unavailable. Distinguish monthly/quarterly/annual rates, revisions and forecasts. Include at least one recent global and domestic development, 3–5 takeaways and 2 HSC questions with model answers. Inflation history should contain comparable actual monthly observations with month, cpi, trim numeric values (do not mix old quarterly methodology). Preserve verified historical data when no new release. Do not treat forecasts as actuals. Keep concise. Use plain text only, no HTML or citation markup inside values.'''
client=OpenAI(); resp=client.responses.create(model=os.environ.get('OPENAI_MODEL','gpt-5'),tools=[{'type':'web_search'}],tool_choice='required',input=prompt); raw=resp.output_text.strip(); raw=re.sub(r'^```(?:json)?\s*|\s*```$','',raw); d=json.loads(raw)
assert d['date']==today and d['seed'] is False
assert all(isinstance(d[k],str) and d[k] for k in ['headline','summary'])
assert {r['id'] for r in d['indicators']}=={r['id'] for r in example['indicators']}
for r in d['indicators']:
 assert all(isinstance(r[k],str) and r[k] for k in ['id','name','value','period','week','quarter','year','meaning','source']) and r['source'].startswith('https://')
for k in ['global','domestic']:
 assert d[k]
 for n in d[k]:
  assert all(isinstance(n[j],str) and n[j] for j in ['title','topic','text','impact','source']) and n['source'].startswith('https://')
assert 3<=len(d['takeaways'])<=5 and all(isinstance(t,str) for t in d['takeaways']) and len(d['questions'])==2
for q in d['questions']: assert isinstance(q['marks'],int) and isinstance(q['question'],str) and isinstance(q['answer'],str)
assert d['inflation'] and all(isinstance(i['month'],str) and all(isinstance(i[k],(int,float)) and -5<=i[k]<=30 for k in ['cpi','trim']) for i in d['inflation'])
# Shape validation is not independent fact-checking; primary sources remain visible for review.
new=[d]+[e for e in editions if e['date']!=today]; data=json.dumps(new,ensure_ascii=False,allow_nan=False).replace('<','\\u003c');p.write_text(original[:match.start(2)]+data+original[match.end(2):]); print('Updated',today)

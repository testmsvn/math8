"""Validate the current replacement bank without depending on retired source files."""
import json,hashlib,collections
from pathlib import Path
import jsonschema
R=Path(__file__).resolve().parents[1];B=json.loads((R/'data/question-bank.json').read_text())
jsonschema.validate(B,json.loads((R/'data/question-bank.schema.json').read_text()))
assert collections.Counter(e['term'] for e in B['exams'])=={1:20,2:20}
assert len({s['sha256'] for s in B['sources']})==40
for s in B['sources']:assert hashlib.sha256((R/s['file']).read_bytes()).hexdigest()==s['sha256']
Q={q['id']:q for q in B['questions']};assert len(Q)==len(B['questions'])
for e in B['exams']:
 assert abs(sum(Q[k]['score'] for k in e['question_ids'])-10)<1e-8
 assert all(Q[k]['exam_id']==e['id'] and Q[k]['source_id']==e['source_id'] for k in e['question_ids'])
for q in Q.values():
 assert all((R/a).is_file() for a in q['inline_assets']+q['explanation']['inline_assets'])
 assert q['answer']
 if q['auto_gradable']:assert q['type']=='multiple_choice' and q['answer']['value'] in ['A','B','C','D']
 else:assert q['explanation']['content_html']
print(f'Validated schema, 40 original Word hashes, 20 exams per term, 10-point totals and {len(Q)} question references.')

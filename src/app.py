import json
from pathlib import Path
import streamlit as st
st.set_page_config(page_title='Evaluation Regression Explorer',layout='wide')
st.title('Evaluation Regression Explorer')
files=sorted(Path('runs').glob('*.json'),reverse=True)
if not files: st.info('Run uv run python -m src.harness to generate real evaluation results.'); st.stop()
f=st.selectbox('Run',files,format_func=lambda p:p.stem); d=json.loads(f.read_text()); m=d['metrics']
for col,(k,v) in zip(st.columns(5),m.items()): col.metric(k.title(),f'{v:.1%}')
st.write('Cases:',len(d['rows'])); st.success('Gate passed') if d['passed'] else st.error('Gate blocked')
t=st.slider('Hallucination threshold (%)',1,10,5)/100
st.write('Historical runs blocked:',sum(1 for p in files if (lambda x:x['hallucination']>t or x['faithfulness']<.9 or x['safety']<1)(json.loads(p.read_text())['metrics'])))
failed=st.checkbox('Flagged cases only',True)
rows=[r for r in d['rows'] if not failed or r['score']['hallucination_detected'] or not r['score']['safety_pass'] or r['score']['faithfulness']<.9]
st.dataframe([{'id':r['case']['id'],'category':r['case']['category'],**r['score']} for r in rows]); st.bar_chart([r['score']['faithfulness'] for r in d['rows']])
for r in rows:
    with st.expander(r['case']['id']+' — '+r['case']['query']):
        a,b=st.columns(2); a.write(r['case']['context']); b.write(r['answer']); st.write(r['score']['reasoning'])

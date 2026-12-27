import json, os, tempfile, pathlib, numpy as np, pandas as pd
os.environ['MPLBACKEND']='Agg'
root=pathlib.Path(__file__).resolve().parents[1]
nb=json.loads((root/'leukemia_gene_expression.ipynb').read_text())
rng=np.random.default_rng(2026)
with tempfile.TemporaryDirectory() as tmp:
    os.chdir(tmp)
    pathlib.Path('data').mkdir()
    data=rng.normal(size=(36,38))
    data[:8,27:]+=2
    data[8:15,:27]+=2
    pd.DataFrame(data,index=[f'X{i:05}_at' for i in range(36)],columns=[f'ALL.{i+1}' for i in range(27)]+[f'AML.{i+1}' for i in range(11)]).to_csv('data/leukemia.tsv',sep='\t')
    ns={}
    for i, c in enumerate(nb['cells']):
        if c['cell_type']=='code':
            src=''.join(c['source']).replace('RUN_ENRICHMENT = True','RUN_ENRICHMENT = False')
            exec(compile(src,f'cell_{i}','exec'),ns)
            if 'plt' in ns: ns['plt'].close('all')
    np.testing.assert_allclose(ns['bh_adjust']([.01,.04,.03,.002]),[.02,.04,.04,.008])
    assert ns['accession_from_probe']('L09209_s_at')=='L09209'
    assert len(ns['candidates']) >= 12
    assert ns['results'].iloc[0].mean_diff_AML_minus_ALL > 0
    tab=ns['run_ora']({'A','B'},{'A','B','C','D'},{'T1':{'A','B'},'T2':{'C'},'T3':{'A'},'T4':{'X'}},'test')
    assert len(tab)==3 and set(tab.overlap)=={0,1,2}
    assert pathlib.Path('results/volcano.png').exists()
    print('PASS: simulated core workflow, BH, direction, enrichment helper, exports')

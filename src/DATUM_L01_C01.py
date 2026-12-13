#!/usr/bin/env python3
"""L01-C01 v0.1: prospective synthetic test / ensayo prospectivo simulado."""
import argparse, hashlib, json, math, platform, tempfile
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import pandas as pd
import scipy
from scipy.stats import t

SEED, R, Z = 20261214, 10000, 1.959963984540054
SPECS = [(d,c,b) for d in ('lognormal','gamma') for c in (.10,.15,.20,.25,.30,.40) for b in (-.03,0.,.03,.07)]
METHODS = ('adaptive','fixed100','fixed200')
CRIT = t.ppf(.975, np.arange(49,350))
def check(ok,msg):
    if not ok: raise RuntimeError(msg)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def wilson(k):
    p=k/R; den=1+Z**2/R; center=(p+Z**2/(2*R))/den
    half=Z*math.sqrt(p*(1-p)/R+Z**2/(4*R**2))/den
    return max(0.,center-half),min(1.,center+half)
def draw(rng,d,c,b,shape):
    if d=='gamma': x=rng.gamma(1/c**2,c**2,size=shape)
    else:
        v=np.log1p(c*c); x=rng.lognormal(-v/2,np.sqrt(v),size=shape)
    return x*(1+b)
def scenario(spec,ss):
    d,c,b=spec; p,f=ss.spawn(2)
    pilot=draw(np.random.Generator(np.random.PCG64(p)),d,c,b,(R,50))
    final=draw(np.random.Generator(np.random.PCG64(f)),d,c,b,(R,350))
    check(np.isfinite(pilot).all() and (pilot>0).all() and np.isfinite(final).all() and (final>0).all(),'invalid weights')
    expected=1+b; sd=expected*c
    z=abs(final.mean()-expected)/(sd/np.sqrt(final.size)); sdrel=abs(final.std(ddof=1)/sd-1)
    check(z<=6 and sdrel<=.01,'moment check failed')
    cv=pilot.std(axis=1,ddof=1)/pilot.mean(axis=1)
    target=np.ceil((1.96*1.15*cv/.03)**2).astype('int64'); n=np.clip(target,50,350)
    cs=np.cumsum(final,axis=1); sq=np.cumsum(final**2,axis=1); i=np.arange(R)
    a={'pilot_cv':cv,'target':target,'cap_hit':target>350}
    for m,nn in zip(METHODS,(n,np.full(R,100),np.full(R,200))):
        mean=cs[i,nn-1]/nn; s=np.sqrt(np.maximum(0,(sq[i,nn-1]-nn*mean**2)/(nn-1)))
        h=CRIT[nn-50]*s/np.sqrt(nn)
        a.update({m+'_n':nn,m+'_effort':nn+(50 if m=='adaptive' else 0),m+'_mean':mean,m+'_lo':mean-h,m+'_hi':mean+h})
    check(np.all((a['adaptive_effort']>=100)&(a['adaptive_effort']<=400)),'effort bounds')
    check(np.all(a['fixed100_n']==100) and np.all(a['fixed200_n']==200),'fixed sizes')
    return a,{'mean_z':float(z),'sd_relative_error':float(sdrel)}
def digest(a):
    h=hashlib.sha256()
    for k,v in sorted(a.items()): h.update(k.encode());h.update(str(v.dtype).encode());h.update(v.tobytes())
    return h.hexdigest()
def summarize(a,spec):
    d,c,b=spec; rows=[]; pairs=[]
    for m in METHODS:
        e=100*(a[m+'_mean']-1); effort=a[m+'_effort'];lo=a[m+'_lo'];hi=a[m+'_hi']
        k=int(np.sum(np.abs(e)<=3)); cover=int(np.sum((lo<=1)&(hi>=1)))
        w=wilson(k);cw=wilson(cover); apass=w[0]>=.94 and cw[0]>=.94
        rows.append(dict(distribution=d,cv_pct=100*c,bias_pct=100*b,method=m,reps=R,mean_effort=effort.mean(),median_effort=np.median(effort),p95_effort=np.quantile(effort,.95),signed_error_pct=e.mean(),mae_pct=np.abs(e).mean(),rmse_pct=np.sqrt(np.mean(e**2)),p95_error_pct=np.quantile(np.abs(e),.95),attainment=k/R,attain_lo=w[0],attain_hi=w[1],coverage=cover/R,cover_lo=cw[0],cover_hi=cw[1],cap_rate=np.mean(a['cap_hit']) if m=='adaptive' else np.nan,c01a=('PASS' if apass else 'FAIL') if b==0 and m=='adaptive' else 'NA',c01b=('PASS' if apass and effort.mean()<200 else 'FAIL') if b==0 and c in (.10,.15) and m=='adaptive' else 'NA'))
    for m in METHODS[1:]:
        e=100*(a['adaptive_mean']-1);f=100*(a[m+'_mean']-1)
        pairs.append(dict(distribution=d,cv_pct=100*c,bias_pct=100*b,comparison='adaptive_vs_'+m,mean_effort_difference=np.mean(a['adaptive_effort']-a[m+'_effort']),mean_absolute_error_difference_pct=np.mean(np.abs(e)-np.abs(f))))
    return rows,pairs
def parquet_check(df,path):
    import pyarrow as pa, pyarrow.parquet as pq, duckdb
    table=pa.Table.from_pandas(df,preserve_index=False);pq.write_table(table,path,compression='zstd')
    check(table.equals(pq.read_table(path)),'Arrow mismatch')
    with duckdb.connect(':memory:') as con:
        con.register('expected',table);con.read_parquet(str(path)).create_view('actual')
        for a,b in [('expected','actual'),('actual','expected')]:
            check(con.execute(f'SELECT count(*) FROM (SELECT * FROM {a} EXCEPT ALL SELECT * FROM {b})').fetchone()[0]==0,'DuckDB mismatch')
    return {'rows':len(df),'sha256':sha(path),'arrow':True,'duckdb':True}
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output-root',type=Path,default=Path('/home/jovyan/informes') if Path('/home/jovyan/informes').is_dir() else Path.cwd());args=parser.parse_args()
    out=Path(tempfile.mkdtemp(prefix='L01-C01-v01-',dir=args.output_root));print('RUN / EJECUCIÓN:',out,flush=True)
    meta={'status':'incomplete','utc':datetime.now(timezone.utc).isoformat(),'seed':SEED,'reps':R,'code_sha256':sha(__file__),'versions':{'python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__,'scipy':scipy.__version__},'moment_checks':[],'parquet':{},'protocol_blob':'d54a8c3a1bfa7a8f449e74ff06a48d6f186d1a9f','authorization_commit':'52f6463fe4992314a04c445a240068088594f69c'}
    try:
        try:
            import pyarrow, duckdb
            available=True;meta['versions'].update(pyarrow=pyarrow.__version__,duckdb=duckdb.__version__)
        except ImportError: available=False
        check(abs(wilson(0)[1]-Z**2/(R+Z**2))<1e-14 and abs(wilson(R)[0]-R/(R+Z**2))<1e-14,'Wilson endpoints')
        check(abs(t.ppf(.975,49)-2.0095752371292397)<1e-10,'t reference')
        seeds=np.random.SeedSequence(SEED).spawn(len(SPECS));repeat=np.random.SeedSequence(SEED).spawn(len(SPECS))
        allrows=[];allpairs=[];rawdir=out/'replicates';rawdir.mkdir()
        for j,spec in enumerate(SPECS):
            a,mom=scenario(spec,seeds[j]);a2,_=scenario(spec,repeat[j]);h=digest(a)
            check(h==digest(a2),'deterministic rerun mismatch');del a2
            rows,pairs=summarize(a,spec);allrows.extend(rows);allpairs.extend(pairs)
            meta['moment_checks'].append({'scenario':list(spec),'id':j,'derived_digest':h,**mom})
            if available: meta['parquet'][f'replicates/{j:02}.parquet']=parquet_check(pd.DataFrame(a),rawdir/f'{j:02}.parquet')
            else: np.savez_compressed(rawdir/f'{j:02}.npz',**a)
        summary=pd.DataFrame(allrows);paired=pd.DataFrame(allpairs)
        check(len(summary)==144 and len(paired)==96 and not summary.duplicated(['distribution','cv_pct','bias_pct','method']).any(),'scenario completeness')
        for name,df in [('summary',summary),('paired',paired)]:
            df.to_csv(out/f'{name}.csv',index=False,float_format='%.12g')
            if available: meta['parquet'][name+'.parquet']=parquet_check(df,out/f'{name}.parquet')
        meta['status']='technical_checks_passed' if available else 'partial_computational_checks_passed_parquet_pending'
        meta['criteria']={'c01a_pass':int((summary.c01a=='PASS').sum()),'c01a_fail':int((summary.c01a=='FAIL').sum()),'c01b_pass':int((summary.c01b=='PASS').sum()),'c01b_fail':int((summary.c01b=='FAIL').sum())}
        meta['limits']='Synthetic iid performance only; no field validation / Solo simulación iid; sin validación de campo.'
    except Exception as exc:
        meta['status']='failed';meta['error']=repr(exc);raise
    finally:
        meta['files_sha256']={str(p.relative_to(out)):sha(p) for p in sorted(out.rglob('*')) if p.is_file()}
        (out/'evidence.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n')
        print('STATUS / ESTADO:',meta['status'],flush=True)
    print('CRITERIA / CRITERIOS:',meta['criteria']);print(summary[(summary.bias_pct==0)&(summary.method=='adaptive')].to_string(index=False));print('EVIDENCE / EVIDENCIA:',out/'evidence.json')
if __name__=='__main__': main()

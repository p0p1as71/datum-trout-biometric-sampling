#!/usr/bin/env python3
"""L01 | Acquire public research sources / Adquirir fuentes científicas públicas.
Creates an isolated run; no installation, farm data, Git writes or dataset overwrites.
"""
from pathlib import Path
from datetime import datetime, timezone
from urllib.request import urlopen, Request
import argparse, csv, hashlib, io, json, math, platform, tempfile, zipfile

REV = '78d3e885839751c4bce40dfe87111a5e227300c9'
BASE = f'https://raw.githubusercontent.com/matteobolzonella/IBM-PD/{REV}/'
SOURCES = {
    'bolzonella_calibration.zip': (BASE+'calibration.zip', 'git-sha1', 'd748b974058ceaa8056449a03638b47efd822051'),
    'bolzonella_validation.zip': (BASE+'validation.zip', 'git-sha1', '46484f88a17a7a6f5f18fd5012b7ac06c4273979'),
    'bolzonella_ideal_cycle.zip': (BASE+'Simulation_ideal_cycle.zip', 'git-sha1', 'a796188dda14a2ac60186179202e21f889e61866'),
    'royer_7309038.zip': ('https://zenodo.org/records/7309038/files/ROYER%20%26%20Pastres%2C%20Kalman%20Filter%20applied%20to%20Land-based%20Aquaculture.zip?download=1', 'md5', 'f7571e6edc47bb8421205ce2161b0f20')
}
LIMIT = 16*1024*1024

def digest(data): return hashlib.sha256(data).hexdigest()

def check_download(data, method, expected):
    actual = (hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest() if method=='git-sha1' else hashlib.md5(data).hexdigest())
    if actual != expected: raise ValueError(f'Origin checksum mismatch / Huella distinta: {actual}')
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        if sum(x.file_size for x in z.infolist()) > 64*1024*1024: raise ValueError('Expanded archive too large')
        if z.testzip() is not None: raise ValueError('ZIP CRC error')
        return [{'member':x.filename,'bytes':x.file_size,'crc32':f'{x.CRC:08x}'} for x in z.infolist() if not x.is_dir()]

def write_new(p, data):
    with p.open('xb') as f: f.write(data)
    if digest(p.read_bytes()) != digest(data): raise IOError('Persistence error')

def download(url):
    with urlopen(Request(url,headers={'User-Agent':'DATUM-LAB-L01 research acquisition'}),timeout=60) as r:
        data=r.read(LIMIT+1)
    if len(data)>LIMIT: raise ValueError('Archive too large')
    return data

def sensor_rows(data):
    # Header contains 4 metadata lines followed by Time;Weight (g);;
    rows=csv.reader(io.StringIO(data.decode('utf-8-sig')),delimiter=';')
    for _ in range(4): next(rows)
    if next(rows)[:2] != ['Time','Weight (g)']: raise ValueError('Unexpected sensor header')
    out=[]
    for idx,r in enumerate(rows,1):
        if len(r)!=4 or r[2:]!=['','']: raise ValueError(f'Unexpected record {idx}')
        t=datetime.strptime(r[0],'%d/%m/%Y %H:%M')
        w=float(r[1])
        if not math.isfinite(w) or w<=0: raise ValueError(f'Invalid weight {idx}')
        out.append((idx,t,w))
    return out

def save_parquet(frame, path, duckdb, pa, pq):
    table=pa.Table.from_pandas(frame,preserve_index=False)
    with path.open('xb') as f: pq.write_table(table,f,compression='zstd')
    if not table.equals(pq.read_table(path)): raise ValueError('Arrow mismatch')
    with duckdb.connect(':memory:') as con:
        con.register('expected',table)
        con.read_parquet(str(path)).create_view('observed')
        for a,b in [('expected','observed'),('observed','expected')]:
            if con.execute(f'SELECT count(*) FROM (SELECT * FROM {a} EXCEPT ALL SELECT * FROM {b})').fetchone()[0]: raise ValueError('DuckDB multiset mismatch')
    return {'rows':len(frame),'sha256':digest(path.read_bytes()),'arrow_roundtrip':True,'duckdb_multiset':True}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--output-root',type=Path,default=Path('/home/jovyan/informes')); args=p.parse_args()
    import pandas as pd, pyarrow as pa, pyarrow.parquet as pq, duckdb
    root=args.output_root.resolve(strict=True)
    run=Path(tempfile.mkdtemp(prefix='L01-fuentes-',dir=root)); orig=run/'originales'; orig.mkdir(); derived=run/'derivados'; derived.mkdir()
    evidence={'status':'in_progress','utc':datetime.now(timezone.utc).isoformat(),'source_commit':REV,'versions':{'python':platform.python_version(),'pandas':pd.__version__,'pyarrow':pa.__version__,'duckdb':duckdb.__version__},'sources':{},'derived':{},'limits':{'es':'Lecturas del sensor, no peces únicos ni censo. Royer: inspección estructural, no verdad de peso. No hay datos de granja propia.','en':'Sensor readings, not unique fish or a census. Royer: structural inspection, not weight ground truth. No private farm data.'}}
    print('RUN / EJECUCIÓN:',run,flush=True)
    for name,(url,method,expected) in SOURCES.items():
        item={'url':url,'checksum_type':method,'expected':expected}; evidence['sources'][name]=item
        try:
            data=download(url); members=check_download(data,method,expected); write_new(orig/name,data)
            item.update(status='verified',bytes=len(data),sha256=digest(data),members=members)
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                if 'calibration' in name or 'validation' in name:
                    member=[x['member'] for x in members if x['member'].endswith('/Biomass_daily_original_data.CSV')]
                    if len(member)!=1: raise ValueError('Ambiguous sensor CSV')
                    rows=sensor_rows(z.read(member[0])); expected_n=147226 if 'calibration' in name else 9469
                    if len(rows)!=expected_n: raise ValueError(f'Unexpected record count {len(rows)}')
                    frame=pd.DataFrame(rows,columns=['source_row','timestamp','weight_g']); frame['date']=frame.timestamp.dt.strftime('%Y-%m-%d')
                    daily=frame.groupby('date',sort=True).weight_g.agg(n='count',mean_g='mean',sd_g='std').reset_index(); daily['cv_pct']=100*daily.sd_g/daily.mean_g
                    prefix=name.removesuffix('.zip')
                    evidence['derived'][prefix+'_readings']=save_parquet(frame,derived/(prefix+'_readings.parquet'),duckdb,pa,pq)
                    evidence['derived'][prefix+'_daily']=save_parquet(daily,derived/(prefix+'_daily.parquet'),duckdb,pa,pq)
                    csv_bytes=daily.to_csv(index=False).encode(); write_new(derived/(prefix+'_daily.csv'),csv_bytes)
                    elig=daily[daily.n>=200]; item['sensor_summary']={'readings':len(frame),'days':len(daily),'days_ge_200':len(elig),'cv_median':float(elig.cv_pct.median()),'cv_p10':float(elig.cv_pct.quantile(.1)),'cv_p90':float(elig.cv_pct.quantile(.9)),'repeat_timestamp_weight':int(frame.duplicated(['timestamp','weight_g']).sum())}
                elif name.startswith('royer'):
                    schemas={}
                    for entry in members:
                        m=entry['member']
                        if m.lower().endswith('.csv'):
                            df=pd.read_csv(io.BytesIO(z.read(m)),sep=None,engine='python'); schemas[m]={'rows':len(df),'columns':list(map(str,df.columns)),'dtypes':{str(k):str(v) for k,v in df.dtypes.items()},'null_counts':{str(k):int(v) for k,v in df.isna().sum().items()}}
                    item['csv_inventory']=schemas
                    if len(schemas)!=2 or not all(v['rows']==696 and {'TIME','ODO.mg.L','Temp.C','VAKI_WEIGHT_g','LEO_BIOMASS_kg'}.issubset(v['columns']) for v in schemas.values()): item['schema_note']='Differs from November report; manual review required / Revisar manualmente'
            if digest((orig/name).read_bytes())!=item['sha256']: raise ValueError('Original changed')
            print(name,'OK',item.get('sensor_summary',item.get('csv_inventory','archive only')),flush=True)
        except Exception as exc:
            item.update(status='failed',error=f'{type(exc).__name__}: {exc}'); print(name,'ERROR:',item['error'],flush=True)
    evidence['status']='complete' if all(x['status']=='verified' for x in evidence['sources'].values()) else 'partial'
    evidence['script_sha256']=digest(Path(__file__).read_bytes())
    write_new(run/'evidence.json',(json.dumps(evidence,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode())
    print('STATUS / ESTADO:',evidence['status'],'\nEVIDENCE / EVIDENCIA:',run/'evidence.json',flush=True)
    if evidence['status']!='complete': raise SystemExit(1)

if __name__=='__main__': main()

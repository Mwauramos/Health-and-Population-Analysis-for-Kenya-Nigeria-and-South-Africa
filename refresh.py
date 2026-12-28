"""Run manually. Inspect changes and rerun tests before publishing the snapshot."""
import json, csv, math, subprocess
from concurrent.futures import ThreadPoolExecutor
from data import INDICATORS, ISO3_REV, ROOT, YEARS, url

def download(code):
    raw = subprocess.check_output(['curl','-fsSL','--retry','2','--max-time','25',url(code)])
    meta, rows = json.loads(raw)
    data = {}
    assert meta['pages']==1 and str(meta['sourceid'])=='2'
    for r in rows:
        key = (r['countryiso3code'], int(r['date']))
        assert r['indicator']['id']==code and key not in data
        v=r['value']
        assert v is None or math.isfinite(v)
        data[key] = [code, r['indicator']['value'], *key, v, meta['lastupdated']]
    assert set(data)=={(iso,y) for iso in ISO3_REV for y in YEARS}
    assert any(v[4] is not None for v in data.values())
    print(code,len(data),flush=True)
    return list(data.values())

if __name__=='__main__':
    with ThreadPoolExecutor(4) as pool:
        series=list(pool.map(download, INDICATORS.values()))
    out=ROOT/'world_bank.csv'
    with out.with_suffix('.tmp').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['code','indicator','iso','year','value','source_updated'])
        for group in series:
            w.writerows(group)
    out.with_suffix('.tmp').replace(out)

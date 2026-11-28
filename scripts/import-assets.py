import gzip
import concurrent.futures, hashlib, json, pathlib, time, urllib.request, urllib.parse
ROOT=pathlib.Path(__file__).resolve().parent.parent
if not (ROOT/'index.html').exists():
    source=json.loads(gzip.decompress(b''.join(p.read_bytes() for p in sorted((ROOT/'scripts').glob('site-source.part*')))))
    for name,content in source.items():
        target=ROOT/name
        if ROOT not in target.resolve().parents: raise ValueError('Unsafe export path')
        target.parent.mkdir(parents=True,exist_ok=True);target.write_text(content,encoding='utf-8')
manifest=json.loads((ROOT/'scripts/assets.json').read_text())
def acquire(item):
    target=ROOT/item['path']
    def valid(data): return len(data)==item['size'] and hashlib.sha256(data).hexdigest()==item['sha256']
    if target.is_file() and valid(target.read_bytes()): return None
    errors=[]
    for origin in ['https://www.xwasu.com','https://xwasu.com']:
        for attempt in range(2):
            try:
                url=origin+'/'+urllib.parse.quote(item['path'],safe='/@,()-._~')
                request=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; XwasuPortfolioMigration/1.0)'})
                with urllib.request.urlopen(request,timeout=45) as response: data=response.read()
                if not valid(data): raise ValueError('File differs from verified local copy')
                target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data);return None
            except Exception as e: errors.append(str(e))
    return {'path':item['path'],'errors':errors}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
    failures=[]
    for index,result in enumerate(pool.map(acquire,manifest),1):
        if result: failures.append(result)
        if index%100==0: print(f'Checked {index}/{len(manifest)} assets',flush=True)
(ROOT/'asset-import-failures.json').write_text(json.dumps(failures,ensure_ascii=False,indent=2))
print(f'Checked {len(manifest)} assets; {len(failures)} failures',flush=True)
if failures: raise SystemExit('Asset verification failed. Nothing will be deployed.')

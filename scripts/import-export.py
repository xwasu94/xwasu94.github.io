import hashlib, json, os, pathlib, sys, tempfile, urllib.request, zipfile
ROOT=pathlib.Path(__file__).resolve().parent.parent
archive_url='https://github.com/xwasu94/xwasu94.github.io/releases/download/static-export-20261128/xwasu-static.zip'
expected=(ROOT/'scripts/archive.sha256').read_text().strip().lower()
marker=ROOT/'scripts/imported.sha256'
if (ROOT/'index.html').is_file() and marker.is_file() and marker.read_text().strip()==expected:
    print('Static export is already imported');sys.exit(0)
with tempfile.TemporaryDirectory() as directory:
    archive=pathlib.Path(directory)/'site.zip'
    print('Downloading verified local export',flush=True)
    request=urllib.request.Request(archive_url,headers={'User-Agent':'XwasuStaticMigration/1.0'})
    digest=hashlib.sha256()
    with urllib.request.urlopen(request,timeout=60) as response,archive.open('wb') as output:
        while block:=response.read(1024*1024):
            output.write(block);digest.update(block)
    if digest.hexdigest()!=expected: raise SystemExit('Archive checksum mismatch')
    with zipfile.ZipFile(archive) as bundle:
        for item in bundle.infolist():
            target=ROOT/item.filename
            if ROOT not in target.resolve().parents: raise SystemExit('Unsafe archive entry')
            if target.suffix.lower()=='.php': raise SystemExit('Unexpected PHP file')
        bundle.extractall(ROOT)
    if not (ROOT/'index.html').is_file(): raise SystemExit('Missing homepage')
    marker.write_text(expected+'\n')
    print('Local export downloaded and verified',flush=True)


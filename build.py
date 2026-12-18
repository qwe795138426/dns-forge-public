#!/usr/bin/env python3
"""GPL-3.0 builder. Generated rules retain their upstream terms."""
import gzip
import concurrent.futures, hashlib, json, pathlib, subprocess, tempfile

ROOT = pathlib.Path(__file__).resolve().parent

def digest(data):
    return hashlib.sha256(data).hexdigest()

def fetch(item):
    with tempfile.TemporaryDirectory() as tmp:
        path = pathlib.Path(tmp) / 'source'
        subprocess.run(['curl', '--proto', '=https', '--fail', '--silent', '--show-error',
                        '--location', '--retry', '3', '--max-time', '90', '--max-filesize',
                        '67108864', '-o', path, item['url']], check=True)
        return path.read_bytes()

def rules(data, minimum):
    if len(data) < minimum or b'\0' in data or b'<html' in data[:4096].lower() or b'<!doctype' in data[:4096].lower():
        raise ValueError('invalid source or excessive shrinkage')
    for line in data.decode('utf-8-sig').split('\n'):
        line = line.rstrip('\r'); stripped = line.strip()
        if stripped.startswith('!#'):
            raise ValueError('unsupported preprocessor directive')
        if not stripped or stripped.startswith(('!', '#', '[Adblock', '[AdGuard')):
            continue
        yield line

def build(sources, inputs, out):
    out.mkdir(exist_ok=True); seen = {}; report = []
    with (out/'adguard.txt').open('w', encoding='utf-8', newline='\n') as dest:
        dest.write('! Title: DNS Forge · DNS List\n! License: Inherits upstream licenses; see individual notices. Includes non-commercial material.\n! Upstream Sources: https://github.com/qwe795138426/dns-forge-public/blob/main/Source.md\n! Homepage: https://github.com/qwe795138426/dns-forge-public\n! Expires: 6 hours\n! Modified: comments removed, exact lines deduplicated. Registry: https://github.com/AdguardTeam/HostlistsRegistry\n')
        for notice in ['Source.md','LICENSE','anti-AD-LICENSE.txt','MPL-2.0.txt']:
            dest.write('! Reference for applicable upstream portions only: '+notice+'\n')
            for line in (ROOT/notice).read_text().splitlines():
                dest.write('! '+line+'\n')
        for index, (item, data) in enumerate(zip(sources, inputs, strict=True),1):
            start = len(seen); count = 0
            dest.write(f'! Source {index}: {item["name"]}\n')
            if 'url' in item:
                dest.write('! Download: '+item['url']+'\n')
            for rule in rules(data, item['min_bytes']):
                count += 1
                if rule not in seen:
                    dest.write(rule + '\n')
                seen[rule] = seen.get(rule,0) | (1 << (index-1))
            if not count: raise ValueError('empty list')
            if count < item['min_bytes']//60: raise ValueError('too few rule lines')
            report.append(dict(item,id=index,sha256=digest(data),lines=count,added=len(seen)-start))
    encoded={mask:(','.join(str(i+1) for i in range(len(report)) if mask & (1<<i))+'\n').encode() for mask in set(seen.values())}
    mapping=gzip.compress(b''.join(encoded[m] for m in seen.values()),mtime=0)
    (out/'provenance.tsv.gz').write_bytes(mapping)
    content = (out/'adguard.txt').read_bytes()
    stats = dict(sources=report, original=sum(s['lines'] for s in report), unique=len(seen),sha256=digest(content),mapping_sha256=digest(mapping))
    (out/'manifest.json').write_text(json.dumps(stats, ensure_ascii=False, indent=2)+'\n')
    (out/'SHA256SUMS').write_text(''.join(f'{digest((out/name).read_bytes())}  {name}\n' for name in ['adguard.txt','manifest.json','provenance.tsv.gz']))
    print(stats['original'], '->',stats['unique'])
    return stats

if __name__ == '__main__':
    sources = json.loads((ROOT/'sources.json').read_text())
    if len(sources)!=12 or not all(x.get('terms') and x.get('author') and x.get('homepage') for x in sources): raise ValueError('review source changes before publishing')
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        stats = build(sources, list(pool.map(fetch, sources)), ROOT/'dist')
    if stats['unique'] < 200000: raise ValueError('abnormal total; release blocked')

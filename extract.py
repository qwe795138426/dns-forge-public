#!/usr/bin/env python3
"""Extract editable rules attributed to one upstream, retaining all notices."""
import gzip, hashlib, json, pathlib, sys

def extract(folder, number):
    meta=json.loads((folder/'manifest.json').read_bytes())
    if not 1<=number<=len(meta['sources']):raise ValueError('invalid source number')
    data=(folder/'adguard.txt').read_bytes();mapping=(folder/'provenance.tsv.gz').read_bytes()
    if hashlib.sha256(data).hexdigest()!=meta['sha256'] or hashlib.sha256(mapping).hexdigest()!=meta['mapping_sha256']:
        raise ValueError('release mismatch')
    ids=iter(gzip.decompress(mapping).splitlines());key=str(number).encode()
    for line in data.split(b'\n'):
        if line.startswith(b'!') or not line or key in next(ids).split(b','):
            yield line
    if next(ids,None) is not None:raise ValueError('excess mapping rows')

if __name__=='__main__':
    sys.stdout.buffer.write(b'\n'.join(extract(pathlib.Path(sys.argv[1]),int(sys.argv[2]))))

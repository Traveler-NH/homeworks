"""Teaching model.pull; trusted size/SHA, serial sources, no production guarantees."""
import argparse,hashlib,json
from pathlib import Path
from urllib.request import Request,urlopen
from policy import range_headers,write_mode

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(65536),b''):h.update(chunk)
    return h.hexdigest()

def pull(urls,output,size,sha,stop_after=None):
    if size<=0 or (stop_after is not None and stop_after<=0):raise ValueError('positive sizes required')
    out=Path(output);part=Path(str(out)+'.part');out.parent.mkdir(parents=True,exist_ok=True)
    def log(**v):print(json.dumps(v,ensure_ascii=False),flush=True)
    if out.exists():
        if out.stat().st_size==size and digest(out)==sha:
            log(event='cached',size=size,sha256=sha);return 'cached'
        raise ValueError('untrusted final file exists; rename or remove before retry')
    if part.exists() and part.stat().st_size>=size:
        if part.stat().st_size==size and digest(part)==sha:
            part.replace(out);log(event='verified-existing-part',size=size);return 'verified'
        part.unlink();log(event='discarded',reason='invalid complete partial')
    errors=[]
    for url in urls:
        offset=part.stat().st_size if part.exists() else 0
        try:
            with urlopen(Request(url,headers=range_headers(offset)),timeout=5) as r:
                h=dict(r.headers);mode=write_mode(r.status,h,offset)
                if h.get('Content-Encoding','identity')!='identity':raise ValueError('content encoding unsupported')
                if r.status==200 and int(h.get('Content-Length','-1'))!=size:raise ValueError('untrusted full size')
                if r.status==206 and int(h['Content-Range'].split('/')[-1])!=size:raise ValueError('untrusted total')
                log(event='response',url=url,offset=offset,status=r.status,mode=mode,content_range=h.get('Content-Range'))
                written=0
                with part.open(mode) as f:
                    while True:
                        cap=min(65536,size-f.tell()+1)
                        if stop_after is not None:cap=min(cap,stop_after-written)
                        if cap<=0:log(event='paused',part_size=f.tell());return 'paused'
                        chunk=r.read(cap)
                        if not chunk:break
                        f.write(chunk);written+=len(chunk)
                        if f.tell()>size:raise ValueError('oversize body')
                        if stop_after is not None and written>=stop_after:
                            log(event='paused',part_size=f.tell());return 'paused'
            if part.stat().st_size!=size:raise ValueError('short body')
            actual=digest(part)
            if actual!=sha:
                part.unlink();log(event='discarded',reason='SHA mismatch',actual_sha256=actual);raise ValueError('SHA mismatch')
            part.replace(out);log(event='verified',size=size,sha256=actual);return 'verified'
        except Exception as e:
            errors.append(str(e));log(event='source_failed',url=url,error=type(e).__name__,reason=str(e))
    raise RuntimeError('all sources failed: '+'; '.join(errors))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--url',action='append',required=True)
    p.add_argument('--out',default='downloads/model.bin');p.add_argument('--size',type=int,required=True)
    p.add_argument('--sha256',required=True);p.add_argument('--stop-after',type=int);a=p.parse_args()
    print(pull(a.url,a.out,a.size,a.sha256,a.stop_after))

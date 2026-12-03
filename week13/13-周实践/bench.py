"""仅允许 127.0.0.1，小规模有界并发；不要用于外网压测。"""
import argparse, json, time
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request, build_opener, ProxyHandler
import student_metrics

def run(port, total, concurrency):
    if not (1 <= total <= 20 and 1 <= concurrency <= 4 and 1 <= port <= 65535): raise ValueError('allowed: total 1..20, concurrency 1..4, valid port')
    def one(_):
        start=time.perf_counter()
        try:
            with build_opener(ProxyHandler({})).open(Request(f'http://127.0.0.1:{port}/work'),timeout=5) as r:
                obj=json.loads(r.read().decode()); ok=r.status==200 and obj.get('result')==14
            return (time.perf_counter()-start)*1000 if ok else None
        except (OSError,ValueError): return None
    start=time.perf_counter()
    with ThreadPoolExecutor(max_workers=concurrency) as pool: results=list(pool.map(one,range(total)))
    elapsed=time.perf_counter()-start; values=[x for x in results if x is not None]; failures=total-len(values)
    if not values: raise ValueError(f'all {total} requests failed; no metrics')
    return student_metrics.summarize(values,elapsed,failures)

def main():
    p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8130);p.add_argument('--total',type=int,default=12);p.add_argument('--concurrency',type=int,default=4);a=p.parse_args()
    try: print(json.dumps(run(a.port,a.total,a.concurrency),indent=2)); return 0
    except (ValueError,NotImplementedError) as e: print('ERROR:',e); return 2
if __name__=='__main__': raise SystemExit(main())

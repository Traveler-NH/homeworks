"""课程固定本机请求，不能用于外网。"""
import argparse
import json
from urllib.request import Request, build_opener, ProxyHandler
from urllib.error import HTTPError

def main():
    p=argparse.ArgumentParser(); p.add_argument('--port',type=int,default=8120); p.add_argument('--case',choices=['health','good','bad'],default='good'); a=p.parse_args()
    base=f'http://127.0.0.1:{a.port}'
    if a.case == 'health': req=Request(base+'/health')
    else:
        body={'values':[1,2,3]} if a.case=='good' else {'values':[True,2]}
        req=Request(base+'/predict',data=json.dumps(body).encode('utf-8'),headers={'Content-Type':'application/json'})
    try: r=build_opener(ProxyHandler({})).open(req,timeout=3)
    except HTTPError as e: r=e
    with r: print('HTTP',r.status, r.read().decode('utf-8'))
    return 0
if __name__ == '__main__': main()

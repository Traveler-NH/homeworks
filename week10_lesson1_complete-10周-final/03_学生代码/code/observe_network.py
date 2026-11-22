import socket,json
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from policy import parse_target,classify_response
print('target:',parse_target('http://127.0.0.1:8765/model'))
print('localhost lookup:',[(v[0],v[4]) for v in socket.getaddrinfo('localhost',8765,type=socket.SOCK_STREAM)])
for path,h in [('/model',{}),('/model',{'Range':'bytes=400000-'}),('/missing',{}),('/fail',{})]:
    try:
        with urlopen(Request('http://127.0.0.1:8765'+path,headers=h),timeout=5) as r:
            headers=dict(r.headers)
            print(json.dumps({'path':path,'http_version':r.version,'status':r.status,'headers':headers,'classification':classify_response(r.status,headers)}))
    except HTTPError as e:
        print(json.dumps({'path':path,'status':e.code,'classification':classify_response(e.code,dict(e.headers))}))

import hashlib
for x in [b'ABCDEF',b'ABCXEF']:print(x,len(x),hashlib.sha256(x).hexdigest())

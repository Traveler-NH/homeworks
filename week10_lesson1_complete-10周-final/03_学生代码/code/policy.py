import urllib.parse

def parse_target(url):
    """TASK-1A: http URL:str -> (host:str, port:int, request_target:str).
    Default port=80, path=/; keep query; omit fragment. Reject non-http
    scheme or missing hostname with ValueError. No network I/O here.
    """
    result = urllib.parse.urlsplit(url)
    if result.scheme != "http":
        raise ValueError("only http is supported")
    if not result.hostname:
        raise ValueError("missing hostname")
    host = result.hostname
    port = result.port or 80
    path = result.path or "/"
    if result.query:
        path += "?" + result.query
    return (host, port, path)

def classify_response(status, headers):
    """TASK-1B: int, dict[str,str] -> full/partial/error.
    200 full; 206 + Content-Range partial; all other cases error.
    This is a teaching classifier, not complete integrity validation.
    """
    if status == 200:
        return "full"
    if (status == 206) and ("Content-Range" in headers):
        return "partial"
    return "error"
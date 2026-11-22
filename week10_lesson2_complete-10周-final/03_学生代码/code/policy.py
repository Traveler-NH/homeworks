def range_headers(offset):
    """TASK-2A: offset:int >=0 in bytes -> dict[str,str].
    Always identity. At zero omit Range; otherwise bytes=n-.
    Negative offset raises ValueError. See 学生任务书.
    """
    if offset < 0:
        raise ValueError('offset不能为负')
    output = {'Accept-Encoding': 'identity'}
    if offset > 0:
        output['Range'] = f'bytes={offset}-'
    return output

import re
def write_mode(status,headers,offset):
    """TASK-2B: status:int, standard-case headers:dict, offset:int -> wb/ab.
    Malformed/unsafe/negative -> ValueError. Single suffix range only.
    Legal 206 at offset=0 -> wb; at positive offset -> ab.
    All range checks are specified in 学生任务书.
    """
    if offset < 0:
        raise ValueError('offset不能为负')
    if status==200:
        return 'wb'
    if status!=206:
        raise ValueError('非206拒绝')
    content_range = headers.get('Content-Range', '')
    content_length = headers.get('Content-Length', '')
    match = re.fullmatch(r'bytes ([0-9]+)-([0-9]+)/([0-9]+)',content_range)
    if match is None:
        raise ValueError('Content-Range 缺失或格式错误')

    if re.fullmatch(r'[0-9]+', content_length) is None:
        raise ValueError('Content-Length 缺失或格式错误')
    a, b, total = map(int, match.groups())
    length = int(content_length)
    if a != offset:
        raise ValueError('响应起点与请求偏移量不一致')

    if not (0 <= a <= b < total):
        raise ValueError('响应范围不合法')

    if b != total - 1:
        raise ValueError('响应范围没有到达文件末尾')

    if length != b - a + 1:
        raise ValueError('Content-Length 与范围长度不一致')

    return 'ab' if offset > 0 else 'wb'
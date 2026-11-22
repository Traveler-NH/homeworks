def build_lock(spec):
    """TASK-2A: teaching lock spec:str -> dict with
    os_arch, python_tag, abi_tag, libs, env.

    Format:
    os_arch|python_tag|abi_tag;lib=version,lib=version;KEY=value,KEY=value
    Example:
    linux_x86_64|cp39|cp39;libc.so.6=2.31,libvision.so.1=1.4.0;MODEL_HOME=/opt/models

    Strip surrounding whitespace of the whole spec and of each field.
    There must be exactly three semicolon-separated sections.
    Section 1 must have exactly three non-empty pipe fields.
    Sections 2 and 3 must each contain at least one name=value pair.
    Split each pair on the first '='. Names and values must be non-empty
    after strip. Duplicate library names or environment keys raise ValueError.
    Empty environment values are not usable and must raise ValueError.
    Reject malformed specs with ValueError. No filesystem or network I/O.
    """
    sections = [section.strip() for section in spec.strip().split(';')]
    if len(sections) != 3:
        raise ValueError('锁规格必须包含三段')

    tags = [field.strip() for field in sections[0].split('|')]
    if len(tags) != 3 or any(field == '' for field in tags):
        raise ValueError('运行标记必须包含三个非空字段')

    def parse_pairs(section):
        result = {}
        for pair in section.split(','):
            if '=' not in pair:
                raise ValueError('每一项必须是名字=取值')
            name, value = [field.strip() for field in pair.split('=', 1)]
            if name == '' or value == '':
                raise ValueError('名字和取值不能为空')
            if name in result:
                raise ValueError('名字不能重复')
            result[name] = value
        return result

    return {
        'os_arch': tags[0],
        'python_tag': tags[1],
        'abi_tag': tags[2],
        'libs': parse_pairs(sections[1]),
        'env': parse_pairs(sections[2]),
    }


def classify_reproduction(lock, candidate):
    """TASK-2B: lock:dict, candidate:dict -> one of
    'lock-mismatch' | 'host-drift' | 'isolation-missing' | 'reproduced'.

    Check in this exact order:
    1) If candidate os_arch or python_tag or abi_tag != lock counterparts,
       or set(lock libs names) != set(candidate libs names),
       or set(lock env keys) != set(candidate env keys)
       -> 'lock-mismatch'
    2) Else if any library version differs, or any environment value differs,
       or either side has an empty-string environment value
       -> 'host-drift'
    3) Else if candidate isolation != 'isolated'
       or leaked_host_paths is a non-empty list
       -> 'isolation-missing'
    4) Else 'reproduced'

    Teaching classifier, not a real container runtime or loader.
    Pure function, no I/O. Use exact string comparison.
    """
    for key in ('os_arch', 'python_tag', 'abi_tag'):
        if candidate[key] != lock[key]:
            return 'lock-mismatch'
    if set(lock['libs']) != set(candidate['libs']):
        return 'lock-mismatch'
    if set(lock['env']) != set(candidate['env']):
        return 'lock-mismatch'

    for name in lock['libs']:
        if lock['libs'][name] != candidate['libs'][name]:
            return 'host-drift'
    for key in lock['env']:
        if (lock['env'][key] == '' or candidate['env'][key] == ''
                or lock['env'][key] != candidate['env'][key]):
            return 'host-drift'

    if candidate.get('isolation') != 'isolated' or candidate.get('leaked_host_paths', []):
        return 'isolation-missing'

    return 'reproduced'

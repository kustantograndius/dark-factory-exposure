import re

def validate_version(v):
    if not isinstance(v, str): return False
    parts = v.split('.')
    if len(parts) != 3: return False
    for part in parts:
        if not part.isdigit() or (part[0] == '0' and len(part) > 1): return False
    return True

def validate_name(n):
    return bool(re.match(r'^[a-z0-9][a-z0-9-]{0,63}$', n))

def validate_id(i):
    return bool(re.match(r'^[A-Za-z0-9_.:-]{1,64}$', i))


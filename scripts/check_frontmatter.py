#!/usr/bin/env python3
import sys
import re

try:
    import yaml
except Exception:
    yaml = None

def check_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    match = re.search(r'^---\n(.*?)\n---', text, re.DOTALL | re.MULTILINE)
    if not match:
        return False
    block = match.group(1)
    if yaml:
        try:
            data = yaml.safe_load(block) or {}
        except Exception:
            data = {}
    else:
        data = {}
        if re.search(r'^created_by:', block, re.MULTILINE):
            data['created_by'] = True
        if re.search(r'^integrity_hash:', block, re.MULTILINE):
            data['integrity_hash'] = True
    return 'created_by' in data and 'integrity_hash' in data

if __name__ == '__main__':
    files = sys.argv[1:]
    missing = [f for f in files if not check_file(f)]
    if missing:
        sys.stderr.write('Missing required front matter in: ' + ', '.join(missing) + '\n')
        sys.exit(1)
    sys.exit(0)

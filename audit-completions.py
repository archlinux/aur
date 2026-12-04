"""Compare the target CLI's documented commands and flags with Bash completion."""

import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


HERE = Path(__file__).resolve().parent
BASH_PROBE = '''source "$1"; shift
COMP_WORDS=(qodercli "$@")
COMP_CWORD=$((${#COMP_WORDS[@]} - 1))
_qodercli
printf '%s\\n' "${COMPREPLY[@]}"
'''


def suggestions(path, prefix):
    result = subprocess.run(['bash', '-c', BASH_PROBE, 'bash', HERE / 'qodercli.bash',
                             *path, prefix], check=True, capture_output=True, text=True)
    return set(result.stdout.splitlines())


def check_help(binary, path):
    label = ' '.join(('qodercli', *path))
    try:
        help_text = subprocess.run([binary, *path, '--help'], timeout=8, check=True,
                                   capture_output=True, text=True).stdout
    except (OSError, subprocess.SubprocessError) as error:
        print(f'SKIPPED {label} help: {error}', flush=True)
        return []
    flags = set(re.findall(r'^  (?:-\w, )?(--[\w-]+)', help_text, re.M))
    missing = flags - suggestions(path, '--')
    children = []
    commands = re.search(r'^Commands:\n((?:[^\n]+\n?)+)', help_text, re.M)
    if commands:
        words = suggestions(path, '')
        for names in re.findall(r'^  ([a-z][\w|-]*)(?=\s|$)', commands[1], re.M):
            aliases = names.split('|')
            if aliases[0] in ('completion', 'help'):
                continue
            missing.update(set(aliases) - words)
            if aliases[0] == 'wiki':
                print('SKIPPED authenticated wiki help', flush=True)
            else:
                children.append((*path, aliases[0]))
    if missing:
        print(f"REVIEW {label} completion: {', '.join(sorted(missing))}", flush=True)
    return children


def audit(binary):
    paths = [()]
    with ThreadPoolExecutor(max_workers=4) as pool:
        while paths:
            groups = pool.map(lambda path: check_help(binary, path), paths)
            paths = [child for group in groups for child in group]


if __name__ == '__main__':
    audit(sys.argv[1])

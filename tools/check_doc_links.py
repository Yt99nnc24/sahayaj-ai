"""Check inline Markdown file links without making network requests.

Fenced code, inline code and HTML comments are ignored. Fragments, queries and
URL escapes are removed before checking paths. Heading anchors, reference-style
links and HTML links are outside this small checker's scope.
"""
import argparse
import os
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

IGNORED = {'.git', '.venv', 'venv', 'node_modules', 'instance', '__pycache__'}
LINK = re.compile(r'\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|([^\s)]+))\s*\)')


def prose(text):
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    output, fence = [], None
    for line in text.splitlines():
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if fence is None:
            if marker:
                fence = marker[1]
            else:
                output.append(line)
        elif re.match(r'^ {0,3}' + re.escape(fence[0]) + '{' + str(len(fence)) + r',}\s*$', line):
            fence = None
    return re.sub(r'(`+).*?\1', '', '\n'.join(output), flags=re.S)


def check_file(document, root):
    root = Path(root).resolve()
    document = Path(document).resolve()
    document.relative_to(root)
    problems = []
    for match in LINK.finditer(prose(document.read_text(encoding='utf-8'))):
        target = match[1] if match[1] is not None else match[2]
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        path = (document.parent / unquote(parsed.path)).resolve()
        try:
            path.relative_to(root)
        except ValueError:
            problems.append(f'{document.relative_to(root)}: link leaves repository: {target}')
            continue
        if not path.exists():
            problems.append(f'{document.relative_to(root)}: missing target: {target}')
    return problems


def check_repository(root):
    root = Path(root).resolve()
    problems, count = [], 0
    def traversal_error(exc):
        problems.append(f'Cannot scan directory: {exc}')
    for directory, folders, files in os.walk(root, onerror=traversal_error, followlinks=False):
        folders[:] = sorted(name for name in folders if name not in IGNORED)
        for name in sorted(files):
            if not name.endswith('.md'):
                continue
            document = Path(directory) / name
            count += 1
            try:
                problems.extend(check_file(document, root))
            except (OSError, UnicodeError, ValueError) as exc:
                problems.append(f'{document.relative_to(root)}: cannot check document: {exc}')
    return count, problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', nargs='?', default='.', type=Path)
    args = parser.parse_args(argv)
    if not args.root.is_dir():
        parser.error('root must be an existing directory')
    count, problems = check_repository(args.root)
    for problem in problems:
        print(problem)
    print(f'Checked {count} Markdown files; {len(problems)} broken or unreadable local links/documents.')
    return 1 if problems else 0


if __name__ == '__main__':
    raise SystemExit(main())

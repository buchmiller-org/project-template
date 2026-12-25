#!/usr/bin/env python3
"""
Lightweight repository validator for buchmiller-org static projects.

Checks active project files (skipping archive/, docs/, scripts/, dist/):
1. No domain-root absolute paths (except href="/" / "/#..." hub links)
2. Required metadata on index.html (<title>, viewport)
3. No CSS @import of Google Fonts

Exit code: 0 on success, 1 on any violation.
"""

import re
import sys
from pathlib import Path

IGNORED_DIRS = {'.git', '.github', 'archive', 'docs', 'scripts', 'node_modules', 'dist'}


def get_repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def check_domain_root_paths(repo_root: Path) -> list[str]:
    errors = []
    attr_pattern = re.compile(r'(href|src)\s*=\s*["\'](/[^"\']*)["\']', re.IGNORECASE)
    css_url_pattern = re.compile(r'url\(\s*["\']?(/[^"\'\)]+)["\']?\s*\)', re.IGNORECASE)
    hub_link_pattern = re.compile(r'^/(?:#[a-z0-9-]+)?$', re.IGNORECASE)

    for path in repo_root.rglob('*'):
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        if path.suffix not in ('.html', '.css', '.js'):
            continue

        content = path.read_text(encoding='utf-8', errors='ignore')
        rel_path = path.relative_to(repo_root)
        scan = re.sub(r'<!--.*?-->', '', content, flags=re.DOTALL) if path.suffix == '.html' else content

        for match in attr_pattern.finditer(scan):
            attr_name, val = match.groups()
            if attr_name.lower() == 'href' and hub_link_pattern.match(val):
                continue
            errors.append(f"{rel_path}: Domain-root path {attr_name}=\"{val}\" (use relative path)")

        for match in css_url_pattern.finditer(scan):
            errors.append(f"{rel_path}: Domain-root path url({match.group(1)}) (use relative path)")

    return errors


def check_index_metadata(repo_root: Path) -> list[str]:
    errors = []
    index_file = repo_root / 'index.html'
    if not index_file.is_file():
        return ["Missing root index.html"]

    content = index_file.read_text(encoding='utf-8', errors='ignore')
    title_match = re.search(r'<title>([^<]+)</title>', content, re.IGNORECASE)
    if not title_match or not title_match.group(1).strip():
        errors.append("index.html: Missing or empty <title>")

    if not re.search(r'<meta[^>]+name=["\']viewport["\']', content, re.IGNORECASE):
        errors.append("index.html: Missing <meta name=\"viewport\">")

    return errors


def check_no_css_font_imports(repo_root: Path) -> list[str]:
    errors = []
    pattern = re.compile(r'@import\s+[^;]*fonts\.googleapis\.com', re.IGNORECASE)
    for path in repo_root.rglob('*'):
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        if path.suffix not in ('.css', '.html'):
            continue
        if pattern.search(path.read_text(encoding='utf-8', errors='ignore')):
            errors.append(f"{path.relative_to(repo_root)}: CSS @import of Google Fonts detected; use HTML <link> instead.")
    return errors


def main() -> None:
    repo_root = get_repo_root()
    checks = [
        ("No domain-root asset paths", check_domain_root_paths),
        ("Root index.html metadata", check_index_metadata),
        ("No CSS @import for Google Fonts", check_no_css_font_imports),
    ]

    total_errors = 0
    for name, fn in checks:
        errors = fn(repo_root)
        if errors:
            print(f"[FAIL] {name}")
            for err in errors:
                print(f"  ✗ {err}")
            total_errors += len(errors)
        else:
            print(f"[PASS] {name}")

    sys.exit(1 if total_errors else 0)


if __name__ == '__main__':
    main()

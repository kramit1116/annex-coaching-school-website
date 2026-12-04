#!/usr/bin/env python3
"""Check local href/src references and #fragment targets in a static site.

Usage: python3 scripts/check_site.py [SITE_DIR]

SITE_DIR defaults to ``site``.  Every local ``href``/``src`` in
``SITE_DIR/index.html`` must point at an existing file under SITE_DIR, and every
``#id`` target must match an element id in the page.  ``http://`` and
``https://`` references are external and are ignored.

Exit status: 0 when everything resolves, 1 for broken references, and 2 when
``SITE_DIR/index.html`` is missing.
"""

from __future__ import annotations

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class ReferenceParser(HTMLParser):
    """Collect element ids and href/src references from index.html."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.references: list[tuple[str, str]] = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name == "id" and value:
                self.ids.add(value)
        for name, value in attrs:
            if name in ("href", "src"):
                self.references.append((name, value or ""))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)


def check_site(site_dir: Path) -> tuple[int, list[str], int]:
    index = site_dir / "index.html"
    if not index.is_file():
        return 2, [f"error: {index} is missing"], 0

    try:
        raw = index.read_text(encoding="utf-8")
    except UnicodeDecodeError as error:
        return 2, [f"error: cannot read {index} as UTF-8: {error}"], 0

    parser = ReferenceParser()
    parser.feed(raw)
    parser.close()

    root = site_dir.resolve()
    problems: list[str] = []
    checked = 0

    for attribute, value in parser.references:
        target_url = urlsplit(value.strip())
        if target_url.scheme in ("http", "https"):
            continue

        checked += 1
        label = f"{attribute}={value!r}"

        if target_url.scheme and target_url.scheme not in ("file",):
            problems.append(f"error: unsupported reference {label} (not a local path)")
            continue

        path_part = unquote(target_url.path)
        fragment = unquote(target_url.fragment)

        if not path_part:
            if fragment and fragment not in parser.ids:
                problems.append(
                    f"error: missing fragment target #{fragment} for {label}"
                )
            elif not fragment:
                # An empty reference points at the current document.
                continue
            continue

        destination = (index.parent / path_part).resolve()
        if destination != root and root not in destination.parents:
            problems.append(f"error: reference escapes {root}: {label}")
            continue
        if not destination.is_file():
            problems.append(f"error: missing local file {path_part!r} for {label}")
            continue
        if fragment and destination == index.resolve() and fragment not in parser.ids:
            problems.append(f"error: missing fragment target #{fragment} for {label}")

    return (1 if problems else 0), problems, checked


def main(argv: list[str]) -> int:
    if len(argv) > 2:
        print("usage: python3 scripts/check_site.py [SITE_DIR]", file=sys.stderr)
        return 2

    site_dir = Path(argv[1] if len(argv) == 2 else "site")
    status, problems, checked = check_site(site_dir)

    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return status

    print(f"OK: {checked} references checked")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

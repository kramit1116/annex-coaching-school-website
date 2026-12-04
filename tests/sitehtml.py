"""Small HTML tree helper for the site tests.

Only the Python standard library is used.  ``parse`` turns a string into a
``Node`` tree and ``load`` reads ``site/index.html`` by default.  Comments and
text nodes are kept in the tree so tests can inspect them, but ``Node.text()``
returns only visible text.
"""

from __future__ import annotations

import re
from html.parser import HTMLParser
from pathlib import Path

# Elements that never have children or an end tag.
VOID_ELEMENTS = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "param",
    "source",
    "track",
    "wbr",
}

# Tags that the browser closes automatically when the next sibling starts.
AUTO_CLOSE = {
    "li",
    "p",
    "dt",
    "dd",
    "option",
    "optgroup",
    "tr",
    "td",
    "th",
    "thead",
    "tbody",
    "tfoot",
}


class Node:
    """One element, comment or text node in a parsed document."""

    def __init__(self, tag: str, attrs=None, parent=None, text: str = ""):
        self.tag = tag
        self.attrs = {
            name: ("" if value is None else value) for name, value in (attrs or [])
        }
        self.parent = parent
        self.children: list[Node] = []
        self.text_content = text

    @property
    def is_element(self) -> bool:
        return not self.tag.startswith("#")

    def element_children(self) -> list["Node"]:
        return [child for child in self.children if child.is_element]

    def text(self) -> str:
        """Visible text with whitespace collapsed.

        Comments, ``<head>``, ``<script>`` and ``<style>`` are ignored.
        """
        parts: list[str] = []

        def walk(node: "Node") -> None:
            if node.tag == "#text":
                parts.append(node.text_content)
                return
            if node.tag in ("#comment", "#document", "#decl"):
                if node.tag == "#document":
                    for child in node.children:
                        walk(child)
                return
            if node.tag in ("head", "script", "style", "template"):
                return
            for child in node.children:
                walk(child)

        walk(self)
        return " ".join("".join(parts).split())

    def find_all(self, tag=None, **attrs) -> list["Node"]:
        found: list[Node] = []

        def walk(node: "Node") -> None:
            for child in node.children:
                wanted = child.is_element or (
                    tag is not None and child.tag == tag
                )
                if wanted and _matches(child, tag, attrs):
                    found.append(child)
                walk(child)

        walk(self)
        return found

    def find(self, tag=None, **attrs):
        matches = self.find_all(tag, **attrs)
        return matches[0] if matches else None

    def by_id(self, id_value: str):
        matches = self.find_all(id=id_value)
        return matches[0] if matches else None

    def walk(self):
        """Yield every descendant node, including comments and text nodes."""
        for child in self.children:
            yield child
            yield from child.walk()

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        label = self.tag
        if "id" in self.attrs:
            label += f"#{self.attrs['id']}"
        return f"<Node {label}>"


def _matches(node: Node, tag, attrs) -> bool:
    if tag is not None and node.tag != tag:
        return False
    for name, expected in attrs.items():
        if name == "class_":
            if not has_class(node, expected):
                return False
            continue
        if name not in node.attrs:
            return False
        if expected is True:
            continue
        if node.attrs[name] != expected:
            return False
    return True


def has_class(node: Node, name: str) -> bool:
    return name in node.attrs.get("class", "").split()


class _TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#document")
        self.stack = [self.root]
        self.doctype = ""

    def handle_decl(self, decl: str) -> None:
        self.doctype = decl

    def handle_starttag(self, tag: str, attrs) -> None:
        tag = tag.lower()
        if tag in AUTO_CLOSE and self.stack[-1].tag == tag:
            self.stack.pop()
        node = Node(tag, attrs, self.stack[-1])
        self.stack[-1].children.append(node)
        if tag not in VOID_ELEMENTS:
            self.stack.append(node)

    def handle_startendtag(self, tag: str, attrs) -> None:
        node = Node(tag.lower(), attrs, self.stack[-1])
        self.stack[-1].children.append(node)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in VOID_ELEMENTS:
            return
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                return

    def handle_data(self, data: str) -> None:
        if data:
            node = Node("#text", parent=self.stack[-1], text=data)
            self.stack[-1].children.append(node)

    def handle_comment(self, data: str) -> None:
        node = Node("#comment", parent=self.stack[-1], text=data)
        self.stack[-1].children.append(node)


def parse(html: str) -> Node:
    builder = _TreeBuilder()
    builder.feed(html)
    builder.close()
    builder.root.doctype = builder.doctype
    return builder.root


def load(path="site/index.html") -> Node:
    return parse(Path(path).read_text(encoding="utf-8"))


def css_text(path="site/css/styles.css") -> str:
    text = Path(path).read_text(encoding="utf-8")
    return re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)

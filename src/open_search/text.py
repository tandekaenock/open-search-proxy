from __future__ import annotations

from html.parser import HTMLParser


class VisibleTextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._chunks: list[str] = []
        self._skip_depth = 0

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag in {"script", "style", "noscript"}:
            self._skip_depth += 1

    def handle_endtag(self, tag: str) -> None:
        if tag in {"script", "style", "noscript"} and self._skip_depth > 0:
            self._skip_depth -= 1
        elif tag in {"p", "div", "section", "article", "main", "br", "li", "h1", "h2", "h3"}:
            self._chunks.append("\n")

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0:
            value = data.strip()
            if value:
                self._chunks.append(value)

    def get_text(self) -> str:
        lines = []
        for raw_line in "".join(self._chunks).splitlines():
            line = " ".join(raw_line.split())
            if line:
                lines.append(line)
        return "\n".join(lines)


def html_to_text(document: str) -> str:
    parser = VisibleTextExtractor()
    parser.feed(document)
    parser.close()
    return parser.get_text()

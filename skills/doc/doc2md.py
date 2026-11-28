"""Convert a doc page (ticket doc.html or a system doc) into a .md copy for AI readers. Usage: python doc2md.py path/to/page.html"""
import sys
from html.parser import HTMLParser
from pathlib import Path

SKIP = {"style", "head", "nav", "header", "footer"}
BLOCK = {"p", "div", "section", "dl", "table", "ul", "ol", "tr", "dt", "dd", "li", "h1", "h2", "h3", "h4", "wa-details"}


class Converter(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.skip = 0
        self.script = None
        self.script_buf = []
        self.pre = None
        self.heading = None
        self.href = []
        self.cell = False
        self.row = []
        self.header_row = False
        self.table_rows = []
        self.spans = []

    def w(self, text):
        if self.script is not None:
            self.script_buf.append(text)
        elif self.pre is not None:
            self.pre["text"].append(text)
        elif self.cell:
            self.row[-1] = self.row[-1] + text
        else:
            self.out.append(text)

    def nl(self, n=1):
        if self.cell or self.pre is not None or self.script is not None:
            return
        joined = "".join(self.out[-3:])
        trailing = len(joined) - len(joined.rstrip("\n"))
        if trailing < n:
            self.out.append("\n" * (n - trailing))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in SKIP or self.skip:
            if tag in SKIP:
                self.skip += 1
            return
        if tag == "script":
            kind = a.get("class", "")
            self.script = kind
            self.script_buf = []
            return
        if tag == "pre":
            self.pre = {"tpl": a.get("data-tpl"), "text": []}
            return
        if tag in ("h1", "h2", "h3", "h4"):
            self.nl(2)
            self.w("#" * int(tag[1]) + " ")
            return
        if tag == "li":
            self.nl()
            self.w("- ")
            return
        if tag == "wa-checkbox":
            self.nl()
            self.w("- [ ] ")
            return
        if tag == "dt":
            self.nl()
            self.w("- **")
            return
        if tag == "table":
            self.table_rows = []
            return
        if tag == "tr":
            self.row = []
            self.header_row = False
            return
        if tag in ("th", "td"):
            self.cell = True
            self.row.append("")
            if tag == "th":
                self.header_row = True
            return
        if tag in ("b", "strong"):
            self.w("**")
        elif tag == "code":
            self.w("`")
        elif tag == "a":
            self.href.append(a.get("href", ""))
            self.w("[")
        elif tag == "br":
            self.w("<br>" if self.cell else "\n")
        elif tag == "span":
            self.spans.append(a.get("class", ""))
        elif tag == "dd":
            pass
        elif tag in BLOCK:
            self.nl(2 if tag in ("p", "table", "dl", "ul") else 1)

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if tag == "script":
            text = "".join(self.script_buf).strip("\n")
            kind = self.script
            self.script = None
            if not {"mm", "tl"} & set(kind.split()):
                return
            self.nl(2)
            lang = "mermaid" if "mm" in kind.split() else "json"
            self.out.append(f"```{lang}\n{text}\n```\n\n")
            return
        if tag == "pre":
            text = self.pre["tpl"] if self.pre["tpl"] is not None else "".join(self.pre["text"])
            self.pre = None
            self.nl(2)
            self.out.append(f"```\n{text.strip()}\n```\n\n")
            return
        if tag in ("h1", "h2", "h3", "h4"):
            self.nl(2)
            return
        if tag == "dt":
            self.w("** ")
            return
        if tag in ("th", "td"):
            self.cell = False
            return
        if tag == "tr":
            self.table_rows.append((self.header_row, self.row))
            return
        if tag == "table":
            for i, (_, cells) in enumerate(self.table_rows):
                self.out.append("| " + " | ".join(c.strip().replace("|", "\\|") for c in cells) + " |\n")
                if i == 0:
                    self.out.append("|" + " --- |" * len(cells) + "\n")
            self.out.append("\n")
            return
        if tag in ("b", "strong"):
            self.w("**")
        elif tag == "code":
            self.w("`")
        elif tag == "a":
            self.w(f"]({self.href.pop()})")
        elif tag == "span" and self.spans:
            if self.spans.pop():
                self.w(" ")
        elif tag in ("p", "ul", "dl"):
            self.nl(2)
        elif tag in BLOCK:
            self.nl()

    def handle_data(self, data):
        if self.skip:
            return
        if self.script is not None or self.pre is not None:
            self.w(data)
            return
        text = " ".join(data.split())
        if not text:
            if data and self.out and not self.out[-1].endswith((" ", "\n")):
                self.w(" ")
            return
        if data[0].isspace() and self.out and not self.out[-1].endswith((" ", "\n")):
            text = " " + text
        if data[-1].isspace():
            text += " "
        self.w(text)


def convert(html):
    c = Converter()
    c.feed(html)
    text = "".join(c.out)
    lines = [ln.rstrip() for ln in text.splitlines()]
    result, blank = [], 0
    for ln in lines:
        blank = blank + 1 if not ln else 0
        if blank <= 1:
            result.append(ln)
    return "\n".join(result).strip() + "\n"


if __name__ == "__main__":
    src = Path(sys.argv[1])
    dst = src.with_suffix(".md")
    header = f"<!-- Generated from {src.name} by wiki/tools/doc2md.py. Edit {src.name}, not this file. -->\n\n"
    dst.write_text(header + convert(src.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
    print(dst)

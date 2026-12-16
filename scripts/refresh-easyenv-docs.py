#!/usr/bin/env python3
"""Fetch EasyEnv's documentation again into docs/easyenv/ as Markdown.

    python3 scripts/refresh-easyenv-docs.py [--check]

Each page in PAGES is downloaded, its main content converted to Markdown
(standard library only) and written to docs/easyenv/<path>.md with its
source URL on top. A page's "Saved:" date changes only when its content
does, so an unchanged site leaves the tree unchanged and `git diff` shows
exactly what EasyEnv changed.

Pages in the sections that matter to the plugin (WATCHED) that are not in
PAGES yet are listed at the end and in docs/easyenv/NEW_PAGES.md, so they
can be added. --check exits 1 when anything changed or a page is new,
without writing (for a quick look in CI or by hand).

The weekly workflow .github/workflows/refresh-easyenv-docs.yml runs this
and opens a pull request when anything changed.
"""

from __future__ import annotations

import datetime
import html as html_lib
import os
import re
import sys
import urllib.request
from html.parser import HTMLParser

SITE = "https://easyenv.io"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "easyenv")
USER_AGENT = "sshpilot-easyenv-docs/1 (+https://github.com/mfat/sshpilot-easyenv)"

#: The pages kept, as site paths. "docs/x/y" is saved as x/y.md; anything
#: else (the product pages) as product/<path>.md.
PAGES = (
    "docs/api/overview", "docs/api/authentication",
    "docs/cli/install", "docs/cli/auth", "docs/cli/config", "docs/cli/workspaces",
    "docs/cli/machines", "docs/cli/reference",
    "docs/concepts", "docs/reference/glossary",
    "docs/workspaces/overview", "docs/workspaces/create", "docs/workspaces/edit",
    "docs/workspaces/delete", "docs/workspaces/machines-recipes",
    "docs/workspaces/templates", "docs/workspaces/sharing",
    "docs/console/workspace", "docs/ai-assistants/mcp",
    "cli", "mcp",
)

#: Sections whose new pages are worth a look. Pages left out on purpose
#: (about hiring, not labs) are in IGNORED.
WATCHED = ("docs/api/", "docs/cli/", "docs/workspaces/", "docs/console/workspace",
           "docs/ai-assistants/", "docs/concepts", "docs/reference/glossary")
IGNORED = ("docs/api/ats-example", "docs/workspaces/system-design")


# --- HTML to Markdown -----------------------------------------------------------

SKIP = {"script", "style", "svg", "noscript", "nav", "header", "footer", "button", "aside"}


class _Markdown(HTMLParser):
    """The text inside <main> or <article>, as Markdown."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip, self.inmain, self.pre = [], 0, 0, 0
        self.href, self.lists = [], []
        self.cf_tag, self.cf_depth = None, 0     # an element Cloudflare coded

    def emit(self, text):
        self.out.append(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("main", "article"):
            self.inmain += 1
        if not self.inmain:
            return
        if self.cf_tag:                     # inside a coded address: its text is "[email protected]"
            if tag == self.cf_tag:
                self.cf_depth += 1
            return
        if attrs.get("data-cfemail"):
            self.emit(_cf_email(attrs["data-cfemail"]))
            self.cf_tag, self.cf_depth = tag, 1
            return
        if tag in SKIP:
            self.skip += 1
            return
        if self.skip:
            return
        if tag in ("h1", "h2", "h3", "h4", "h5"):
            self.emit("\n\n" + "#" * int(tag[1]) + " ")
        elif tag == "p":
            self.emit("\n\n")
        elif tag == "br":
            self.emit("\n")
        elif tag in ("ul", "ol"):
            self.lists.append([tag, 0])
            self.emit("\n")
        elif tag == "li":
            indent = "  " * (len(self.lists) - 1)
            if self.lists and self.lists[-1][0] == "ol":
                self.lists[-1][1] += 1
                self.emit(f"\n{indent}{self.lists[-1][1]}. ")
            else:
                self.emit(f"\n{indent}- ")
        elif tag == "pre":
            self.pre += 1
            self.emit("\n\n```\n")
        elif tag == "code" and not self.pre:
            self.emit("`")
        elif tag == "a":
            href = attrs.get("href") or ""
            if "/cdn-cgi/l/email-protection" in href:
                coded = href.partition("#")[2]
                href = f"mailto:{_cf_email(coded)}" if coded else ""
            elif href.startswith("/"):
                href = SITE + href
            self.href.append(href)
            if href and not href.startswith("#"):
                self.emit("[")
        elif tag == "tr":
            self.emit("\n|")
        elif tag in ("td", "th"):
            self.emit(" ")
        elif tag in ("strong", "b"):
            self.emit("**")
        elif tag == "em":
            self.emit("*")

    def handle_endtag(self, tag):
        if self.cf_tag:
            if tag == self.cf_tag:
                self.cf_depth -= 1
                if not self.cf_depth:
                    self.cf_tag = None
            return
        if tag in ("main", "article") and self.inmain:
            self.inmain -= 1
            return
        if not self.inmain:
            return
        if tag in SKIP and self.skip:
            self.skip -= 1
            return
        if self.skip:
            return
        if tag in ("ul", "ol") and self.lists:
            self.lists.pop()
            self.emit("\n")
        elif tag == "pre" and self.pre:
            self.pre -= 1
            self.emit("\n```\n\n")
        elif tag == "code" and not self.pre:
            self.emit("`")
        elif tag == "a" and self.href:
            href = self.href.pop()
            if href and not href.startswith("#"):
                self.emit(f"]({href})")
        elif tag in ("td", "th"):
            self.emit(" |")
        elif tag in ("strong", "b"):
            self.emit("**")
        elif tag == "em":
            self.emit("*")
        elif tag in ("h1", "h2", "h3", "h4", "h5", "p"):
            self.emit("\n")

    def handle_data(self, data):
        if not self.inmain or self.skip or self.cf_tag:
            return
        self.emit(data if self.pre else re.sub(r"\s+", " ", data))


def _fence(label):
    lang = label.strip().lower()
    return "```" + {"code": "", "shell": "sh", "terminal": "sh"}.get(lang, lang.replace(" ", ""))


def _cf_email(hexed):
    """An address Cloudflare's email protection encoded (a key byte, then
    each byte XOR the key): it changes on every request, the address not."""
    data = bytes.fromhex(hexed)
    return bytes(b ^ data[0] for b in data[1:]).decode("utf-8", "replace")


def to_markdown(page_html):
    """The page's main content as Markdown, tidied: heading anchors and the
    tables' mobile copies dropped, code-block labels turned into fences."""
    parser = _Markdown()
    parser.feed(page_html)
    md = "".join(parser.out)
    md = re.sub(r"\[\]\([^)]*\)", "", md)
    md = re.sub(r"\n[ \t]+\n", "\n\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md).strip()
    md = re.sub(r"^(#+) \[(.*?)Link to this section\][ \t]*$", r"\1 \2", md, flags=re.M)
    md = md.replace("Link to this section", "")
    label = re.compile(r"[A-Za-z+#. ]{1,20}")
    lines, out, i = md.split("\n"), [], 0
    while i < len(lines):
        line = lines[i]
        if (line.strip() and label.fullmatch(line.strip()) and i + 2 < len(lines)
                and lines[i + 1] == "" and lines[i + 2] == "```"):
            out.append(_fence(line))
            i += 3
            continue
        if (line.strip() and label.fullmatch(line.strip()) and i + 1 < len(lines)
                and lines[i + 1] == "```" and (i == 0 or lines[i - 1] == "")):
            out.append(_fence(line))
            i += 2
            continue
        if line.startswith("|"):
            if " |" in line:
                line = line[: line.rfind(" |") + 2]
            if not out or not out[-1].startswith("|"):
                out.append(line)
                out.append("|" + " --- |" * line.count(" |"))
                i += 1
                continue
        out.append(line)
        i += 1
    return "\n".join(out)


# --- files -------------------------------------------------------------------------

def dest_for(path):
    name = path[len("docs/"):] if path.startswith("docs/") else f"product/{path}"
    return os.path.join(OUT, name + ".md")


def header(url, saved):
    return f"<!-- Source: {url} -->\n<!-- Saved: {saved} -->\n\n"


def body_of(text):
    """A saved file without its two header lines."""
    return re.sub(r"\A<!-- Source: .*? -->\n<!-- Saved: .*? -->\n\n", "", text, flags=re.S)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8", "replace")


def doc_links(page_html):
    """Every /docs/... path a page links to (its sidebar lists them all)."""
    return {m.rstrip("/") for m in re.findall(r'href="/(docs/[^"#?]+)"', page_html)}


def main(argv):
    check = "--check" in argv
    today = datetime.date.today().isoformat()
    changed, failed, links = [], [], set()
    for path in PAGES:
        url = f"{SITE}/{path}"
        try:
            page_html = fetch(url)
        except Exception as exc:  # noqa: BLE001 - report every page, then fail
            failed.append(f"{path}: {exc}")
            continue
        links |= doc_links(page_html)
        body = to_markdown(page_html) + "\n"
        if len(body.strip()) < 40:
            failed.append(f"{path}: no content found (the page layout changed?)")
            continue
        dest = dest_for(path)
        old = open(dest, encoding="utf-8").read() if os.path.exists(dest) else None
        if old is not None and body_of(old) == body:
            continue
        changed.append(os.path.relpath(dest, OUT))
        if not check:
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "w", encoding="utf-8") as fh:
                fh.write(header(url, today) + body)

    kept = set(PAGES)
    new = sorted(p for p in links
                 if p.startswith(WATCHED) and p not in kept
                 and not p.startswith(IGNORED))
    new_file = os.path.join(OUT, "NEW_PAGES.md")
    if not check:
        if new:
            with open(new_file, "w", encoding="utf-8") as fh:
                fh.write("# Pages not saved yet\n\nNew on easyenv.io in the sections the "
                         "plugin watches. Add them to PAGES in "
                         "scripts/refresh-easyenv-docs.py, or to IGNORED.\n\n"
                         + "".join(f"- {SITE}/{p}\n" for p in new))
        elif os.path.exists(new_file):
            os.remove(new_file)

    for name in changed:
        print(f"changed: {name}")
    for path in new:
        print(f"new page: {SITE}/{path}")
    for line in failed:
        print(f"failed: {line}", file=sys.stderr)
    if failed:
        return 2
    return 1 if check and (changed or new) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""scripts/refresh-easyenv-docs.py: the converter, offline."""

import importlib.util
import os

from plugin_loader import REPO

_spec = importlib.util.spec_from_file_location(
    "refresh_docs", os.path.join(REPO, "scripts", "refresh-easyenv-docs.py"))
refresh = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(refresh)


def page(main):
    return f"<html><nav>menu</nav><main>{main}</main><footer>f</footer></html>"


def test_headings_lose_their_anchor_and_only_main_is_kept():
    md = refresh.to_markdown(page('<h2><a href="#x">Base URL<span>Link to this section</span></a></h2><p>Hi</p>'))
    assert md == "## Base URL\n\nHi"


def test_a_table_gets_a_header_row_and_drops_its_mobile_copy():
    md = refresh.to_markdown(page(
        "<table><tr><th>Field</th><th>What</th></tr>"
        "<tr><td>page</td><td>number</td></tr></table><div>pagenumber</div>"))
    assert md.splitlines()[:3] == ["| Field | What |", "| --- | --- |", "| page | number |"]


def test_a_code_label_becomes_the_fence():
    md = refresh.to_markdown(page("<div>JSON</div><pre>{}</pre>"))
    assert "```json\n{}\n```" in md


def _code(address, key=0x42):
    return f"{key:02x}" + "".join(f"{b ^ key:02x}" for b in address.encode())


def test_cloudflare_hidden_addresses_come_back_and_stay_the_same():
    link = refresh.to_markdown(page(
        f'<p><a href="/cdn-cgi/l/email-protection#{_code("support@easyenv.io")}">tell us</a></p>'))
    assert link == "[tell us](mailto:support@easyenv.io)"
    text = refresh.to_markdown(page(
        f'<p>as <a href="/cdn-cgi/l/email-protection"><span data-cfemail="{_code("me@x.dev", 0x17)}">'
        '[email&#160;protected]</span></a> now</p>'))
    assert text == "as me@x.dev now"


def test_unchanged_content_is_not_a_change():
    saved = refresh.header("https://easyenv.io/docs/x", "2026-01-01") + "Body\n"
    assert refresh.body_of(saved) == "Body\n"

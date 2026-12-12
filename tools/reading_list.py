#!/usr/bin/env python3
"""Write the reading lists from data/resources.yml (acc#37).

Writes the home page's "Starting materials" list to
_subfiles/_starting-materials.qmd, and one Read box per topic page to
_subfiles/_read-<page>.qmd, so the lists have one source.
Run from the repository root: python3 tools/reading_list.py
"""

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "resources.yml"
SUBFILES = ROOT / "_subfiles"
HEADER = (
    "<!-- Written by tools/reading_list.py from data/resources.yml;"
    " edit that file and rerun the script. -->\n"
)


def free_sentence(resource):
    """Say where the authors publish a free copy, if they do."""
    free = resource.get("free")
    if not free:
        return ""
    return f"\n  A free draft is on [{free['text']}]({free['url']})."


def continued(text):
    """Indent the later lines of a list item, one sentence or clause a line."""
    return text.strip().replace("\n", "\n  ")


def braced(locator):
    """Brace a locator with "and" in it, or Pandoc cuts it at the first word."""
    if " and " in locator or "&" in locator:
        return "{" + locator + "}"
    return locator


def home_item(resource):
    """One bullet of the home page's list."""
    if "key" in resource:
        title = resource.get("title")
        cite = f"[@{resource['key']}]"
        name = f"{title} {cite}" if title else f"@{resource['key']}"
        line = f"- {name},\n  {continued(resource['home'])}"
        return line + free_sentence(resource)
    return (
        f"- [{resource['title']}]({resource['url']})"
        f" ({resource['by']}),\n  {continued(resource['home'])}"
    )


def read_item(resource, entry):
    """One bullet of a page's Read box."""
    locator = entry.get("locator")
    cite = f"@{resource['key']}"
    if locator:
        cite += f" [{braced(locator)}]"
    return f"- {cite}: {entry['covers']}" + free_sentence(resource)


def main():
    resources = yaml.safe_load(DATA.read_text())["resources"]
    for resource in resources:
        if "key" not in resource and "pages" in resource:
            sys.exit(f"{resource['title']}: a page entry needs a bib key")

    home = [home_item(r) for r in resources if "home" in r]
    (SUBFILES / "_starting-materials.qmd").write_text(
        HEADER + "\n" + "\n".join(home) + "\n"
    )

    pages = {}
    for resource in resources:
        for page, entry in resource.get("pages", {}).items():
            if not (ROOT / f"{page}.qmd").exists():
                sys.exit(f"{resource['key']}: no page {page}.qmd")
            pages.setdefault(page, []).append(read_item(resource, entry))
    for page, items in sorted(pages.items()):
        (SUBFILES / f"_read-{page}.qmd").write_text(
            HEADER + "\n::: {.reading}\n" + "\n".join(items) + "\n:::\n"
        )


if __name__ == "__main__":
    main()

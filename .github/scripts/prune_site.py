#!/usr/bin/env python3
"""Remove from the built site the files that no page uses.

The theme and its plugins copy the scripts and styles of every feature they offer
(search, charts, notebooks, distill posts, ...) into the built site, whether or not
the site uses that feature, and jekyll-feed writes a feed even when there are no
posts. This script deletes those leftovers from the build output before it is
published. It never touches the source of the site.

How it decides: every file outside assets/ (the pages, the sitemap, ...) is kept.
A file under assets/ is kept when its path or its file name appears in a file that
is already kept, and so on until nothing new turns up; a script loaded by a page
keeps the files it loads in turn. Everything else under assets/ is deleted. If a
feature is switched on later, its files show up in the pages and stay.

If a page ever needs a file that this rule cannot see (a name built at run time),
add a pattern for it to ALWAYS_KEEP below.

Usage: python3 .github/scripts/prune_site.py [_site] [--dry-run]
"""

import fnmatch
import os
import re
import sys

# Paths relative to the site root, with shell-style wildcards, that are never deleted.
ALWAYS_KEEP = []

# Files whose content is searched for references to other files.
TEXT_SUFFIXES = (".html", ".xml", ".js", ".mjs", ".css", ".json", ".txt", ".svg", ".webmanifest")


def read_text(path):
    with open(path, "rb") as handle:
        return handle.read().decode("utf-8", errors="ignore")


def is_referenced(rel_path, corpus):
    """True if the file's path, or its bare file name, appears in the text."""
    if rel_path in corpus:
        return True
    name = os.path.basename(rel_path)
    # the name must stand alone: not be the tail of a longer file name
    if re.search(r"(?<![A-Za-z0-9_.\-])" + re.escape(name) + r"(?![A-Za-z0-9_\-])", corpus):
        return True
    if name.endswith(".css"):
        # a stylesheet can import another one without writing its extension
        stem = re.escape(name[: -len(".css")])
        if re.search(r"@import\s+(?:url\(\s*)?[\"']?(?:[^\"')\s;]*/)?" + stem + r"(?:\.css)?[\"')\s;]", corpus):
            return True
    return False


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry_run = "--dry-run" in sys.argv[1:]
    site = os.path.normpath(args[0] if args else "_site")
    assets = os.path.join(site, "assets")

    roots, candidates = [], []
    for folder, _dirs, files in os.walk(site):
        for name in files:
            path = os.path.join(folder, name)
            rel = os.path.relpath(path, site).replace(os.sep, "/")
            (candidates if rel.startswith("assets/") else roots).append(rel)

    pages = [r for r in roots if r.endswith(".html")]
    if not pages or not candidates:
        print("prune_site: no pages or no assets found in %r, nothing done" % site)
        return 0

    # 1. everything outside assets/ is kept and read
    corpus = "\n".join(read_text(os.path.join(site, r)) for r in roots if r.endswith(TEXT_SUFFIXES))

    # 2. keep the assets that the kept files mention, until nothing new turns up
    kept = {c for c in candidates if any(fnmatch.fnmatch(c, pattern) for pattern in ALWAYS_KEEP)}
    pending = sorted(set(candidates) - kept)
    found_new = True
    while found_new:
        found_new = False
        for rel in list(pending):
            if is_referenced(rel, corpus):
                kept.add(rel)
                pending.remove(rel)
                if rel.endswith(TEXT_SUFFIXES):
                    corpus += "\n" + read_text(os.path.join(site, rel))
                found_new = True

    if not kept:
        print("prune_site: no asset looks used, which cannot be right: nothing deleted")
        return 0

    # 3. an empty feed that no page links to
    removed = list(pending)
    feed = "feed.xml"
    if feed in roots and "<entry" not in read_text(os.path.join(site, feed)):
        pages_text = "\n".join(read_text(os.path.join(site, p)) for p in pages)
        if feed not in pages_text:
            removed.append(feed)

    freed = 0
    for rel in removed:
        path = os.path.join(site, rel)
        freed += os.path.getsize(path)
        if not dry_run:
            os.remove(path)
    if not dry_run:
        for folder, _dirs, _files in os.walk(assets, topdown=False):
            if folder != assets and not os.listdir(folder):
                os.rmdir(folder)

    print(
        "prune_site: %s%d unused files (%.1f MB), kept %d of %d files under assets/"
        % ("would remove " if dry_run else "removed ", len(removed), freed / 1e6, len(kept), len(candidates))
    )
    for rel in sorted(removed):
        print("  - " + rel)
    return 0


if __name__ == "__main__":
    sys.exit(main())

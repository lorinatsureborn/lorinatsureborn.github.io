"""Re-subset the Chinese webfont used by this site to the characters that
actually appear in index.html, and copy the Latin webfonts into fonts/.

Usage (from the site root, i.e. the folder containing index.html):
    pip install fonttools brotli
    python tools/subset_fonts.py

Notes:
- Source fonts are cached in tools/.font-cache/ on first run (one-time download,
  about 40 MB). After that the script works offline.
- If you edit the copy in index.html, re-run this script so any new characters
  are added to the Noto Sans SC subset; otherwise they fall back to system fonts.
"""
import os
import re
import string
import sys
import urllib.request

from fontTools import subset

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "tools", ".font-cache")
FONT_DIR = os.path.join(ROOT, "fonts")

NOTO_SANS_URL = "https://github.com/google/fonts/raw/main/ofl/notosanssc/NotoSansSC%5Bwght%5D.ttf"
NOTO_SANS_SRC = "NotoSansSC-VF.ttf"
NOTO_SANS_OUT = "NotoSansSC-var.woff2"

# Google Fonts families used by the page: (css2 query, cache prefix, {cache src: output name})
LATIN_FAMILIES = [
    (
        "Chakra+Petch:wght@400;500;600;700",
        "chakra",
        {
            "chakra-400-normal.woff2": "chakra-400.woff2",
            "chakra-500-normal.woff2": "chakra-500.woff2",
            "chakra-600-normal.woff2": "chakra-600.woff2",
            "chakra-700-normal.woff2": "chakra-700.woff2",
        },
    ),
    (
        "JetBrains+Mono:wght@400;500;700",
        "jbmono",
        {
            "jbmono-400-normal.woff2": "jbmono-400.woff2",
            "jbmono-500-normal.woff2": "jbmono-500.woff2",
            "jbmono-700-normal.woff2": "jbmono-700.woff2",
        },
    ),
]

EXTRA_CHARS = "，。、；：？！“”‘’（）《》〈〉【】「」『』—…·・→←↑↓▸▹▶◀●○■□▲△▼▽★☆✓✔✕✖×÷°′″№①②③④⑤⑥⑦⑧⑨⑩"

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)


def ensure_noto_source():
    os.makedirs(CACHE, exist_ok=True)
    dst = os.path.join(CACHE, NOTO_SANS_SRC)
    if not os.path.exists(dst):
        print("downloading", NOTO_SANS_SRC, "(~18 MB, one time) ...")
        urllib.request.urlretrieve(NOTO_SANS_URL, dst)
    return dst


def ensure_latin_sources():
    os.makedirs(CACHE, exist_ok=True)
    missing = {
        src
        for _query, _prefix, files in LATIN_FAMILIES
        for src in files
        if not os.path.exists(os.path.join(CACHE, src))
    }
    if not missing:
        return
    for query, prefix, files in LATIN_FAMILIES:
        if not any(src in missing for src in files):
            continue
        url = f"https://fonts.googleapis.com/css2?family={query}&display=swap"
        css = urllib.request.urlopen(
            urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30
        ).read().decode("utf-8")
        parts = re.split(r"/\*\s*([\w-]+)\s*\*/", css)
        for i in range(1, len(parts), 2):
            subset_name, block = parts[i], parts[i + 1]
            if subset_name != "latin":
                continue
            style = re.search(r"font-style:\s*(\w+)", block).group(1)
            weight = re.search(r"font-weight:\s*([\d ]+)", block).group(1).strip()
            u = re.search(r"url\((https://[^)]+\.woff2)\)", block).group(1)
            src = f"{prefix}-{weight.replace(' ', '_')}-{style}.woff2"
            if src in missing:
                data = urllib.request.urlopen(
                    urllib.request.Request(u, headers={"User-Agent": UA}), timeout=30
                ).read()
                open(os.path.join(CACHE, src), "wb").write(data)
                print("downloaded", src)


def subset_cjk(src, out, chars):
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["*"]
    opts.name_IDs = ["*"]
    opts.name_languages = ["*"]
    opts.notdef_outline = True
    opts.recalc_bounds = True
    opts.hinting = False
    opts.desubroutinize = True
    opts.drop_tables += ["DSIG"]
    font = subset.load_font(src, opts)
    sub = subset.Subsetter(options=opts)
    sub.populate(text="".join(sorted(chars)))
    sub.subset(font)
    subset.save_font(font, out, opts)
    return os.path.getsize(out)


def main():
    html_path = os.path.join(ROOT, "index.html")
    html = open(html_path, encoding="utf-8").read()
    chars = set(html) | set(string.printable) | set(EXTRA_CHARS)
    os.makedirs(FONT_DIR, exist_ok=True)

    src = ensure_noto_source()
    size = subset_cjk(src, os.path.join(FONT_DIR, NOTO_SANS_OUT), chars)
    print(f"{NOTO_SANS_OUT}: {len(chars)} chars -> {size / 1024:.0f} KB")

    ensure_latin_sources()
    for _query, _prefix, files in LATIN_FAMILIES:
        for src_name, out_name in files.items():
            src_path = os.path.join(CACHE, src_name)
            if not os.path.exists(src_path):
                print("!! missing latin source:", src_name)
                continue
            data = open(src_path, "rb").read()
            open(os.path.join(FONT_DIR, out_name), "wb").write(data)
            print(f"{out_name}: {len(data) / 1024:.0f} KB")


if __name__ == "__main__":
    sys.exit(main())
# -*- coding: utf-8 -*-
"""Page builder — reconstructed from the handover HTML (the original build/ dir was not
handed over). Same output shape as the previous agent's render.py, with three fixes:

  1. S3 (group/tile logic) is taken from an already-rendered page, so its SINGLE
     patch is already applied — do not patch it again (that would redeclare `SINGLE`).
  2. S9 mind-map key: replace `const K="<anything>";` (render.py looked for the literal
     `mm_ac` and silently left every page keyed to the first page's key).
  3. Audio: mp3s are not available in this environment. A/TM entries are kept so the
     page structure matches the rest of the book; the zero-byte stub files are removed
     right after the build.

Usage:
    python3 build_page.py content_lab82            # build lab82.html in place
    python3 build_page.py content_lab81 --out /tmp/lab81_test.html
"""
import os, re, sys, json, html, importlib, base64

sys.path.insert(0, "/workspace/build")
sys.path.insert(0, "/workspace/site/src")

B = "/workspace/build"
SRC = os.path.dirname(os.path.abspath(__file__))


def _eng(name):
    """Engine parts live in src/ so the repo carries the full source; fall back to build/."""
    p = os.path.join(SRC, name)
    if not os.path.exists(p):
        p = os.path.join(B, name)
    return open(p, encoding="utf-8").read()


CSS = open(B + "/all.css", encoding="utf-8").read()
PREFIX = _eng("engine_prefix.js")
BETWEEN = _eng("engine_between.js")
SUFFIX = _eng("engine_suffix.js")
S0 = open(B + "/s0.js", encoding="utf-8").read()
S2 = open(B + "/s2.js", encoding="utf-8").read()
S3 = open(B + "/s3.js", encoding="utf-8").read()
S4 = open(B + "/s4.js", encoding="utf-8").read()
S5 = open(B + "/s5.js", encoding="utf-8").read()
S6 = open(B + "/s6.js", encoding="utf-8").read()
S9 = open(B + "/s9.js", encoding="utf-8").read()


TAIL = re.compile(r"([A-Za-z][A-Za-z0-9 ,./%+×°'’()\-–:;]*\.)\s*$")
ISO = '<span dir="ltr" style="unicode-bidi:isolate">%s</span>'




# --- extra line icons so every home tile shows a real glyph (engine ships only 5) ---
EXTRA_ICONS = (
    "clip:'<rect x=\"5\" y=\"4\" width=\"14\" height=\"17\" rx=\"2\"/><path d=\"M9 3h6v3H9z\"/>',"
    "chart:'<path d=\"M4 20V11M10 20V5M16 20v-6M22 20H2\"/>',"
    "list:'<path d=\"M8 6h13M8 12h13M8 18h13M3.5 6h.01M3.5 12h.01M3.5 18h.01\"/>',"
    "eye:'<path d=\"M2 12s3.5-6 10-6 10 6 10 6-3.5 6-10 6S2 12 2 12z\"/><circle cx=\"12\" cy=\"12\" r=\"3\"/>',"
    "steps:'<path d=\"M3 20h5v-5h5v-5h5V5h3\"/>',"
    "check:'<path d=\"M4 12.5l5 5L20 6\"/>',"
    "warn:'<path d=\"M12 3l9 17H3z\"/><path d=\"M12 9v5M12 17h.01\"/>',"
    "monitor:'<rect x=\"3\" y=\"5\" width=\"18\" height=\"12\" rx=\"2\"/><path d=\"M8 21h8M12 17v4\"/>',"
    "clock:'<circle cx=\"12\" cy=\"12\" r=\"9\"/><path d=\"M12 7v5l4 2\"/>',"
    "bed:'<path d=\"M3 18V8M3 12h12a4 4 0 0 1 4 4v2M3 18h18\"/><circle cx=\"10\" cy=\"10\" r=\"1.6\"/>',"
    "bag:'<path d=\"M8 8V6a4 4 0 0 1 8 0v2\"/><rect x=\"5\" y=\"8\" width=\"14\" height=\"12\" rx=\"2\"/>',"
)

def _tlabel(c):
    """Short Arabic label for the home tile / mind-map leaf (the map draws .tn)."""
    lab = c.get("tile_label")
    if not lab:
        lab = c.get("title", "")
        for sep in (" — ", " – ", ":", "،"):
            if sep in lab:
                lab = lab.split(sep)[0]
                break
        lab = lab.strip()
        if len(lab) > 26:
            lab = lab[:25].rstrip() + "…"
    return lab

RANGE = re.compile(r'(?<![\d.,])(\d+(?:\.\d+)?\s*[\u2013\u2014-]\s*\d+(?:\.\d+)?)(?![\d.])')

def bidi(h):
    """Add dir=ltr to English spans, and isolate a trailing Latin sentence at the end of
    an Arabic text node (otherwise its full stop jumps to the wrong side in RTL)."""
    h = h.replace('<span class="en">', '<span class="en" dir="ltr">')
    parts = re.split(r"(<[^>]+>)", h)
    out, depth_en = [], 0
    for p in parts:
        if p.startswith("<"):
            if p.startswith('<span class="en"'):
                depth_en += 1
            elif p == "</span>" and depth_en:
                depth_en -= 1
            out.append(p)
        elif depth_en:
            out.append(p)
        else:
            q = RANGE.sub(lambda m: '<span class="nr">%s</span>' % m.group(1), p)
            out.append(TAIL.sub(lambda m: ISO % m.group(1), q))
    return "".join(out)


CH_IDX = {"الأول": "ch1.html", "الثاني": "ch2.html", "الثالث": "ch3.html", "الرابع": "ch4.html",
          "الخامس": "ch5.html", "السادس": "ch6.html", "السابع": "ch7.html", "الثامن": "ch8.html"}


def chapter_idx(spec):
    for k, v in CH_IDX.items():
        if k in spec.get("chapter", ""):
            return v
    return "ch2.html"


def strip(h):
    t = re.sub(r"<[^>]+>", " ", h)
    t = html.unescape(t)
    return re.sub(r"\s+", " ", t).strip()


def card_html(i, c, figs_b64):
    out = []
    out.append(f'<div class="card" data-g="g1"><h2><button class="back">‹ رجوع</button>'
               f'<span class="tt">{c["title"]}</span></h2>')
    if c.get("paras"):
        ps = "".join(f"<p>{p}</p>" for p in c["paras"])
        out.append(f'<div class="kx" data-k="{c["key"]}"><div class="cbtn"></div>'
                   f'<div class="pt">{ps}</div></div>')
    if c.get("rows") or c.get("rfl") or c.get("prec") or figs_b64 or c.get("alt"):
        out.append('<div class="dc">')
        if c.get("dc_head"):
            out.append(f'<div class="dch"><span>{c["dc_head"]}</span></div>')
        if c.get("rows"):
            rows = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in c["rows"])
            out.append(f'<table class="dct">{rows}</table>')
        if c.get("rfl"):
            lis = "".join(f"<li>{x}</li>" for x in c["rfl"])
            out.append(f'<div class="rfl"><b>ريد فلاج:</b><ul>{lis}</ul></div>')
        if c.get("prec"):
            lis = "".join(f"<li>{x}</li>" for x in c["prec"])
            out.append(f'<div class="prec"><div class="sh" style="margin-top:0">احتياطات</div><ul>{lis}</ul></div>')
        if c.get("flag"):
            lis = "".join(f"<li>{x}</li>" for x in c["flag"])
            out.append(f'<div class="prec"><div class="sh" style="margin-top:0">ملاحظة على الكتاب</div><ul>{lis}</ul></div>')
            if c.get("flag_src"):
                out.append(f'<div class="srcnote">{c["flag_src"]}</div>')
        if figs_b64:
            fs = "".join(f'<figure class="pf"><img loading="lazy" src="img/{b}" alt="">'
                         f'<figcaption>{cap}</figcaption></figure>' for b, cap in figs_b64)
            out.append(f'<div class="pfs">{fs}</div>')
        if c.get("alt"):
            chips = " ".join(f'<span class="chip">{a}</span>' for a in c["alt"])
            out.append(f'<div class="alt"><div class="altt">{c.get("alt_title","أسماء تانية في السوق المصري")}</div>'
                       f'<div>{chips}</div></div>')
        out.append('</div>')
    out.append('<div class="botback"><button class="back">‹ رجوع</button></div></div>')
    return "".join(out)


def page(spec, audio, out_file=None):
    cards = []
    for i, c in enumerate(spec["cards"]):
        figs = []
        for path, cap in c.get("figs", []):
            if path and os.path.exists(path):
                import shutil as _sh
                _idir = "/workspace/site/img"
                os.makedirs(_idir, exist_ok=True)
                _name = os.path.basename(path)
                _sh.copyfile(path, os.path.join(_idir, _name))
                figs.append((_name, cap))
        cards.append(bidi(card_html(i, c, figs)))
    tiles = "".join(
        f'<button class="tile" data-i="{i}" data-ico="{c.get("ico","vial")}">'
        f'<span class="tn">{_tlabel(c)}</span><span class="ts">{c["tile"]}</span></button>'
        for i, c in enumerate(spec["cards"]))
    home = (f'<div id="home"><div class="idxwrap"><a class="idxlink" href="{chapter_idx(spec)}">فهرس الفصل</a></div>'
            f'<div class="hg"><h2 class="hgt">{spec["home_title"]}</h2><div class="tiles">{tiles}</div></div></div>')

    _adir = "/workspace/site/audio"
    os.makedirs(_adir, exist_ok=True)
    stubs = []
    for _k, _v in audio.items():
        _fp = os.path.join(_adir, _k + ".mp3")
        with open(_fp, "wb") as _f:
            _f.write(base64.b64decode(_v[0]) if _v[0] else b"")
        stubs.append(_fp)
    A = {k: "audio/" + k + ".mp3" for k in audio}
    TM = {k: v[1] for k, v in audio.items()}
    engine = (PREFIX + "const A=" + json.dumps(A, ensure_ascii=False) + ";" + BETWEEN +
              "const TM=" + json.dumps(TM) + ";" + SUFFIX)

    fc = json.dumps(spec["fc"], ensure_ascii=False)
    qz = json.dumps(spec["qz"], ensure_ascii=False)
    s0 = re.sub(r"const FC=\[.*?\];\nconst QZ=\[.*?\];\n",
                lambda m: "const FC=" + fc + ";\nconst QZ=" + qz + ";\n", S0, count=1, flags=re.S)

    nurse = json.dumps({str(i): c["nurse"] for i, c in enumerate(spec["cards"]) if c.get("nurse")},
                       ensure_ascii=False)
    tips = json.dumps({str(i): c["tips"] for i, c in enumerate(spec["cards"]) if c.get("tips")},
                      ensure_ascii=False)
    s5 = re.sub(r"const N=\{.*?\};", lambda m: "const N=" + nurse + ";", S5, count=1, flags=re.S)
    s6 = re.sub(r"const TP=\{.*?\};", lambda m: "const TP=" + tips + ";", S6, count=1, flags=re.S)
    s9 = re.sub(r'const K="[^"]*";', 'const K="%s";' % spec["mm_key"], S9, count=1)

    doc = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{spec['title']}</title>
<style>{CSS}</style>
<style>.tabs,.srch,#grps,.gback{{display:none!important}}.prog{{margin-top:4px}}</style>
</head>
<body><div class="bknav"><div class="lks"><a class="lk" href="index.html">📖 فهرس الكتاب</a><a class="lk" href="ch2.html">الأدوية</a></div></div>
<button class="tg" id="tg"></button>
<div class="w">
<h1><span class="t1">THE INTENSIVIST</span><span class="t2">{spec['chapter']}</span><span class="t3 en">{spec['h1_en']}</span></h1>
<div class="sub">{spec['sub']}</div>
<div class="prog"><div class="row"><span id="pgSec"></span><span id="pgFc"></span><span id="pgQz"></span></div><div class="bar"><i id="pgBar"></i></div></div>
<div class="srch"><input id="srch" type="search" placeholder="ابحث"><span id="srchN"></span></div>
<div class="tabs"><button class="on" data-t="exp">الشرح</button><button data-t="fl">الكروت</button><button data-t="qz">الكويز</button><button data-t="ms">دفتر الغلطات</button></div>
<div class="toolbar" id="audioBar"><button id="playAll">▶▶</button>
<button class="spd" data-s="0.85">0.85x</button><button class="spd on" data-s="1">1x</button><button class="spd" data-s="1.25">1.25x</button></div>
<div class="mo on" id="exp">
{home}
{''.join(cards)}
</div>
<div class="mo" id="fl">
<div class="toolbar"><button id="flRevOnly">كروت "راجعني" بس</button><button id="flShuf">خلط</button><button id="flReset">تصفير الكروت</button></div>
<div class="fc" id="fc"></div>
<div class="fctl"><button class="know" id="flKnow">عرفتها</button><button class="rev" id="flRev">راجعني</button></div>
<div class="fctl"><button id="flPrev">السابق</button><button id="flNext">التالي</button></div>
<div class="pg"><span id="flPg"></span><div class="bar"><i id="flBar"></i></div></div>
</div>
<div class="mo" id="qz">
<div class="modes"><button class="on" data-m="all">كل الأسئلة</button><button data-m="case">حالات ICU</button><button data-m="rand">10 عشوائي</button><button data-m="due">مراجعة الغلطات</button></div>
<div id="qbox"></div>
<div class="pg"><span id="qPg"></span><div class="bar"><i id="qBar"></i></div></div>
</div>
<div class="mo" id="ms"><div id="mlist"></div></div>
</div>
<script>{s0}</script>
<script>{engine}</script>
<script>{S2}</script>
<script>{S3}</script>
<script>{S4}</script>
<script>{s5}</script>
<script>{s6}</script>
<script>{s9}</script>
<script>try{{curG=null;showG()}}catch(e){{}}</script>
<script>(function(){{const t=document.getElementById("tg"),b=document.querySelector(".bknav");if(t&&b)b.appendChild(t)}})()</script>
<script>try{{var _b=document.querySelector('[data-m=rand]'),_n=QZ.length;if(_b&&_n<10)_b.textContent=_n+' عشوائي'}}catch(e){{}}</script>
</body></html>"""
    path = out_file or ("/workspace/site/" + spec["file"])
    doc = add_icons(doc)
    open(path, "w", encoding="utf-8").write(doc)
    for fp in stubs:
        try:
            if os.path.getsize(fp) == 0:
                os.remove(fp)
        except OSError:
            pass
    return path, len(doc)


def collect_audio_texts(spec):
    items = []
    for c in spec["cards"]:
        if c.get("paras"):
            items.append((c["key"], strip(" ".join(c["paras"]))))
    items.append((spec["mm_key"], spec["mm_text"]))
    return items


def add_icons(h):
    """Inject the extra icons into the engine's IC map."""
    return h.replace("const IC={", "const IC={" + EXTRA_ICONS, 1)

def main():
    modname = sys.argv[1]
    out = None
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    mod = importlib.import_module(modname)
    spec = mod.PAGE
    items = collect_audio_texts(spec)
    audio = {k: ("", t) for k, t in items}
    path, size = page(spec, audio, out_file=out)
    print("wrote", path, size, "cards", len(spec["cards"]), "fc", len(spec["fc"]), "qz", len(spec["qz"]))


if __name__ == "__main__":
    main()

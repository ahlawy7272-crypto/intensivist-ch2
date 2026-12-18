import os, re, json, html

B = "/workspace/build"
CSS = open(B + "/all.css", encoding="utf-8").read()
PREFIX = open(B + "/engine_prefix.js", encoding="utf-8").read()
BETWEEN = open(B + "/engine_between.js", encoding="utf-8").read()
SUFFIX = open(B + "/engine_suffix.js", encoding="utf-8").read()
S0 = open(B + "/s0.js", encoding="utf-8").read()
S2 = open(B + "/s2.js", encoding="utf-8").read()
S3 = open(B + "/s3.js", encoding="utf-8").read()
S4 = open(B + "/s4.js", encoding="utf-8").read()
S5 = open(B + "/s5.js", encoding="utf-8").read()
S6 = open(B + "/s6.js", encoding="utf-8").read()
S9 = open(B + "/s9.js", encoding="utf-8").read()

# single-group pages: don't insert a group tile that repeats the page title
S3 = S3.replace(
    "const hgs=[...document.querySelectorAll('#home .hg')];",
    "const hgs=[...document.querySelectorAll('#home .hg')];\nconst SINGLE=hgs.length===1;")
S3 = S3.replace(
    "const gr=document.createElement('div');gr.id='grps';",
    "const gr=document.createElement('div');gr.id='grps';if(SINGLE)gr.style.display='none';")
S3 = S3.replace(
    "b.onclick=()=>{curG=k;showG();window.scrollTo({top:0})};gr.appendChild(b);",
    "b.onclick=()=>{curG=k;showG();window.scrollTo({top:0})};if(!SINGLE)gr.appendChild(b);")
S3 = S3.replace(
    "window.curG=null;\nwindow.showG=function(){document.body.classList.toggle('gv',curG!==null);hgs.forEach((h,k)=>h.classList.toggle('gon',k===curG));};",
    "window.curG=SINGLE?0:null;\nwindow.showG=function(){document.body.classList.toggle('gv',SINGLE||curG!==null);hgs.forEach((h,k)=>h.classList.toggle('gon',SINGLE||k===curG));};")


def strip(h):
    t = re.sub(r"<[^>]+>", " ", h)
    t = html.unescape(t)
    return re.sub(r"\s+", " ", t).strip()


def card_html(i, c, figs_b64):
    out = []
    out.append(f'<div class="card" data-g="g1"><h2><button class="back">‹ رجوع</button>'
               f'<span class="tt">{c["title"]}</span></h2>')
    # 1) explanation first
    if c.get("paras"):
        ps = "".join(f"<p>{p}</p>" for p in c["paras"])
        out.append(f'<div class="kx" data-k="{c["key"]}"><div class="cbtn"></div>'
                   f'<div class="pt">{ps}</div></div>')
    # 2) the practical part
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


def page(spec, audio):
    cards = []
    for i, c in enumerate(spec["cards"]):
        figs = []
        for path, cap in c.get("figs", []):
            if path and os.path.exists(path):
                import shutil as _sh, os as _os
                _idir = "/workspace/site/img"
                _os.makedirs(_idir, exist_ok=True)
                _name = _os.path.basename(path)
                _sh.copyfile(path, _os.path.join(_idir, _name))
                figs.append((_name, cap))
        cards.append(card_html(i, c, figs))
    tiles = "".join(
        f'<button class="tile" data-i="{i}" data-ico="{c.get("ico","vial")}">'
        f'<span class="tn">{c["tile"]}</span><span class="ts"></span></button>'
        for i, c in enumerate(spec["cards"]))
    home = (f'<div id="home"><div class="idxwrap"><a class="idxlink" href="ch2.html">فهرس الفصل</a></div>'
            f'<div class="hg"><h2 class="hgt">{spec["home_title"]}</h2><div class="tiles">{tiles}</div></div></div>')

    import base64 as _b64, os as _os
    _adir = "/workspace/site/audio"
    _os.makedirs(_adir, exist_ok=True)
    for _k, _v in audio.items():
        _fp = _os.path.join(_adir, _k + ".mp3")
        with open(_fp, "wb") as _f:
            _f.write(_b64.b64decode(_v[0]))
    A = {k: "audio/" + k + ".mp3" for k in audio}
    TM = {k: v[1] for k, v in audio.items()}
    engine = (PREFIX + "const A=" + json.dumps(A, ensure_ascii=False) + ";" + BETWEEN +
              "const TM=" + json.dumps(TM) + ";" + SUFFIX)

    fc = json.dumps(spec["fc"], ensure_ascii=False)
    qz = json.dumps(spec["qz"], ensure_ascii=False)
    s0 = S0.replace("const FC=[];", "const FC=" + fc + ";") if "const FC=[];" in S0 else S0
    # replace FC and QZ literals
    s0 = re.sub(r"const FC=\[.*?\];\nconst QZ=\[.*?\];\n",
                "const FC=" + fc + ";\nconst QZ=" + qz + ";\n", s0, count=1, flags=re.S)

    nurse = json.dumps({str(i): c["nurse"] for i, c in enumerate(spec["cards"]) if c.get("nurse")},
                       ensure_ascii=False)
    tips = json.dumps({str(i): c["tips"] for i, c in enumerate(spec["cards"]) if c.get("tips")},
                      ensure_ascii=False)
    s5 = re.sub(r"const N=\{.*?\};", "const N=" + nurse + ";", S5, count=1, flags=re.S)
    s6 = re.sub(r"const TP=\{.*?\};", "const TP=" + tips + ";", S6, count=1, flags=re.S)
    s9 = re.sub(r'const K="mm_ac";', 'const K="%s";' % spec["mm_key"], S9, count=1)
    s9 = re.sub(r'p"\)\.textContent=.*?;', '', s9)  # noop safety
    s9 = s9.replace('host.querySelector(\'p\').textContent=', 'host.querySelector(\'p\').textContent=')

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
<h1><span class="t1">THE INTENSIVIST</span><span class="t2">الفصل الثاني: الأدوية</span><span class="t3 en">{spec['h1_en']}</span></h1>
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
    path = "/workspace/site/" + spec["file"]
    open(path, "w", encoding="utf-8").write(doc)
    return path, len(doc)


def collect_audio_texts(spec):
    items = []
    for c in spec["cards"]:
        if c.get("paras"):
            items.append((c["key"], strip(" ".join(c["paras"]))))
    items.append((spec["mm_key"], spec["mm_text"]))
    return items

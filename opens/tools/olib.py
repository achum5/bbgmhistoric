# Shared parts of the broadcasts' openings (one file a broadcast): pieces and
# their moves, art drawn as pages (Chromium) and saved small, fonts off Google
# Fonts for the art. Each builder writes opens/<id>.json (`save`), which
# apply.py puts into the college networks' files and team-info.json.
import hashlib, json, os, re, sys, subprocess, urllib.parse, urllib.request
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
BB = os.path.abspath(f"{HERE}/../..")
RAW = "https://raw.githubusercontent.com/achum5/bbgmhistoric/main/"
ART = f"{BB}/opens/art"
TMP = os.environ.get("OPENS_TMP", "/tmp/a")
E = "cubic-bezier(.16,.84,.3,1)"
EIN = "cubic-bezier(.6,0,.9,.5)"
EIO = "cubic-bezier(.6,0,.3,1)"
W, H = 1920, 1080


def u(name):
    return f"{RAW}opens/art/{name}"


def font_file(css):
    """A Google font's file ("Saira:wdth,wght@112,800"), kept in TMP."""
    f = f"{TMP}/fonts/{re.sub(r'[^A-Za-z0-9]+', '-', css)}.ttf"
    if not os.path.exists(f):
        os.makedirs(os.path.dirname(f), exist_ok=True)
        q = "https://fonts.googleapis.com/css2?family=" + urllib.parse.quote(css, safe=":,@;")
        src = urllib.request.urlopen(urllib.request.Request(q, headers={"User-Agent": "curl/8"})).read().decode()
        open(f, "wb").write(urllib.request.urlopen(re.search(r"url\((https://[^)]+)\)", src).group(1)).read())
    return f


def face(name, css):
    return f'@font-face{{font-family:"{name}";src:url("file://{css if css.startswith("/") else font_file(css)}")}}'


def woff(name, css, cap="U+0020-007E,U+00A0-00FF,U+2013,U+2014,U+2019,U+2022"):
    """A font for the pieces' own words: cut to Latin, into opens/art."""
    out = f"{re.sub(r'[^A-Za-z0-9]+', '', name)}.woff2"
    if not os.path.exists(f"{ART}/{out}"):
        subprocess.run([sys.executable, "-m", "fontTools.subset", font_file(css), f"--unicodes={cap}", "--flavor=woff2", f"--output-file={ART}/{out}", "--layout-features=kern,liga"], check=True)
    return {"name": name, "src": u(out)}


# (data-w: drawn this wide, however wide its letters are.)
FIT = "<script>document.fonts.ready.then(()=>{for(const e of document.querySelectorAll('[data-w]')){e.style.display='inline-block';e.style.whiteSpace='nowrap';const w=e.offsetWidth,to=+e.dataset.w;e.style.transform=`scaleX(${to/w})`;e.style.margin=`0 ${(to-w)/2}px`}})</script>"


def draw(pages):
    """pages: [(name, w, h, css, body, opts)] - each a picture: `clear` see
    through, `q` its quality, `k` how many of its px to one of the page's."""
    jobs = []
    for name, w, h, css, body, o in pages:
        html = f"{TMP}/pg_{name}.html"
        open(html, "w").write(f"<!doctype html><meta charset=utf-8><style>html,body{{margin:0;padding:0;width:{w}px;height:{h}px;overflow:hidden;{'' if o.get('clear') else 'background:#000'}}}*{{box-sizing:border-box}}{css}</style>{body}{FIT}")
        jobs.append({"html": html, "w": w, "h": h, "k": o.get("k", 1), "clear": bool(o.get("clear")), "out": f"{TMP}/pg_{name}.png"})
    open(f"{TMP}/jobs.json", "w").write(json.dumps(jobs))
    subprocess.run(["node", f"{HERE}/draw.cjs", f"{TMP}/jobs.json"], check=True, cwd="/tmp")
    for name, w, h, css, body, o in pages:
        im = Image.open(f"{TMP}/pg_{name}.png").convert("RGBA" if o.get("clear") else "RGB")
        keep(im, name, o.get("q", 82))


def keep(im, name, q=82):
    im.save(f"{ART}/{name}.webp", quality=q, method=6, alpha_quality=80)
    print(name, im.size, os.path.getsize(f"{ART}/{name}.webp") // 1024, "KB")


def r1(v):
    return round(v, 3) if isinstance(v, float) else v


def P(show, x, y, w, h, **k):
    k = {("in" if a == "in_" else a): b for a, b in k.items() if b is not None}
    return {"show": show, "x": r1(x), "y": r1(y), "w": r1(w), "h": r1(h), **k}


def img(name, x, y, w, h, fit="fill", **k):
    return P("image", x, y, w, h, image=name if name.startswith("http") else u(name + ".webp"), fit=fit, **k)


def txt(text, x, y, w, h, size, font, color="#fff", align="center", **k):
    return P("text", x, y, w, h, text=text, size=size, font=font, color=color, align=align, **k)


def mv(*ms, origin=None, inside=False):
    """(t, {what}) ...: an "ease" in one is the way to the next."""
    out = {"moves": [{"t": t, **m} for t, m in ms]}
    if origin:
        out["origin"] = origin
    if inside:
        out["inside"] = True
    return out


def late(t0, t1, frm, to=None, ease=E, hold=True):
    """Out of sight till t0, then from `frm` to `to` by t1."""
    to = to or {k: (1 if k in ("scale", "scaleX", "scaleY", "opacity") else 0) for k in frm}
    a = {"opacity": 1, **frm}
    b = {"opacity": 1, **to}
    return mv(*([(0, {**a, "opacity": 0}), (t0, {**a, "opacity": 0}), (t0 + 1, {**a, "ease": ease})] if t0 > 0 else [(0, {**a, "ease": ease})]), (t1, b))


def rise(t0, ms=420, dy=30, scale=1):
    return late(t0, t0 + ms, {"y": dy, "scale": scale, "opacity": 0})


def fade(t0, ms=250, to=1):
    return mv(*([(0, {"opacity": 0})] if t0 > 0 else []), (t0, {"opacity": 0}), (t0 + ms, {"opacity": to}))


def gone(t0=0, ms=250, **k):
    return mv(*([(0, {"opacity": 1})] if t0 > 0 else []), (t0, {"opacity": 1, "ease": EIN}), (t0 + ms, {"opacity": 0, **k}))


def drift(ms, a, b):
    return mv((0, {**a, "ease": "ease-in-out"}), (ms, b))


def scene(pieces, **k):
    return {"width": W, "height": H, **k, "pieces": pieces}


def save(id, lead):
    """opens/<id>.json: the lead-in's own parts it gives (open, wipe...)."""
    json.dump(lead, open(f"{BB}/opens/{id}.json", "w"), separators=(",", ":"))
    ims = {p["image"] for s in [lead.get("open", {}).get("title"), lead.get("open", {}).get("hold"), lead.get("wipe"), lead.get("star"), lead.get("name")] if s for p in s["pieces"] if "image" in p}
    kb = px = 0
    for i in ims:
        f = i.replace(RAW, BB + "/")
        kb += os.path.getsize(f)
        if f.endswith(("webp", "png")):
            a = Image.open(f)
            px += a.width * a.height * 4
    print(id, len(ims), "pictures", kb // 1024, "KB,", px >> 20, "MB up at once at most")

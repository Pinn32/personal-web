#!/usr/bin/env python3
"""One-time importer: Quarto site (en/, zh/) -> Hugo content/.

Usage: python3 tools/import_quarto.py /path/to/pinn32.github.io

Pages without executable cells are converted from their source. Pages with
```{python} or ```{r} cells are converted from the results Quarto already froze
in <repo>/_freeze (code, printed output, tables, images, Plotly charts), so
nothing is executed again. A page without a freeze result gets a short stand-in
that links to the live page.
"""
import html, json, math, re, shutil, subprocess, sys
from pathlib import Path
import yaml

SRC = Path(sys.argv[1])
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "content"
LIVE = "https://pinn32.github.io"
SECTIONS = ["blogs", "projects", "tutorials"]
CALLOUT_LABEL = {
    "en": {"note": "Note", "tip": "Tip", "important": "Important", "warning": "Warning", "caution": "Caution"},
    "zh": {"note": "注意", "tip": "提示", "important": "重要", "warning": "警告", "caution": "小心"},
}
FIG = {"en": "Figure {}: ", "zh": "图 {}："}
TBL = {"en": "Table {}: ", "zh": "表 {}："}
LST = {"en": "Listing {}: ", "zh": "代码 {}："}
REF = {"en": {"fig": "Figure {}", "tbl": "Table {}", "sec": "Section {}", "lst": "Listing {}"},
       "zh": {"fig": "图 {}", "tbl": "表 {}", "sec": "第 {} 节", "lst": "代码 {}"}}

FENCE = re.compile(r"^(\s*)(`{3,}|~{3,})(.*)$")
DIV_OPEN = re.compile(r"^(:{3,})\s*\{?\s*([^{}]+?)\s*\}?\s*$")
DIV_CLOSE = re.compile(r"^:{3,}\s*$")
IMG = re.compile(r'!\[((?:[^\]\\]|\\.)*)\]\((\S+?)(?:\s+"[^"]*")?\)(\{[^}]*\})?')
LINKIMG = re.compile(r'\[!\[((?:[^\]\\]|\\.)*)\]\((\S+?)\)(\{[^}]*\})?\]\((\S+?)\)')
HEAD = re.compile(r"^(#{1,6})\s+(.*?)\s*(\{[^}]*\})?\s*$")


def split_front(text):
    m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not m:
        return {}, text
    return yaml.safe_load(m.group(1)) or {}, text[m.end():]


def attrs(s):
    """Parse a pandoc attribute string: #id .class key=value key="value"."""
    out = {"id": None, "classes": [], "kv": {}}
    if not s:
        return out
    s = s.strip().strip("{}")
    for m in re.finditer(r'#([\w-]+)|\.([\w-]+)|([\w-]+)=(?:"([^"]*)"|(\S+))|([\w-]+)', s):
        if m.group(1): out["id"] = m.group(1)
        elif m.group(2): out["classes"].append(m.group(2))
        elif m.group(3): out["kv"][m.group(3)] = m.group(4) if m.group(4) is not None else m.group(5)
        elif m.group(6): out["classes"].append(m.group(6))
    return out


def width_of(a):
    w = a["kv"].get("width")
    if not w:
        m = re.search(r"width\s*:\s*([^;]+)", a["kv"].get("style", ""))
        w = m.group(1).strip() if m else None
    if w and re.fullmatch(r"\d+(\.\d+)?", w):
        w += "px"
    return w


def inline_md(s):
    """Tiny inline renderer for captions (bold, italics, code, links)."""
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return s


def slug(text, n):
    t = re.sub(r"[`*_\[\]()]", "", text).strip().lower()
    t = re.sub(r"[^a-z0-9一-鿿]+", "-", t).strip("-")
    t = re.sub(r"^[0-9-]+(?=[a-z一-鿿])", "", t)  # pandoc drops leading digits
    return t or f"sec-{n}"


class Conv:
    def __init__(self, lang):
        self.lang, self.fig, self.tbl, self.labels = lang, 0, 0, {}

    def figure(self, src, cap, a, numbered_id=None, href=None):
        w = width_of(a)
        fid = numbered_id or (a["id"] if a["id"] and a["id"].startswith("fig-") else None)
        cls = [c for c in a["classes"] if c in ("light-content", "dark-content")]
        cap_html = inline_md(cap) if cap else ""
        if fid and fid not in self.labels:
            self.fig += 1
            self.labels[fid] = ("fig", self.fig)
            cap_html = FIG[self.lang].format(self.fig) + cap_html
        h = "<figure"
        if fid: h += f' id="{fid}"'
        if cls: h += f' class="{" ".join(cls)}"'
        if w: h += f' style="max-width:{w}"'
        img = f'<img src="{html.escape(src)}" alt="{html.escape(re.sub(r"[*`]", "", cap))}" loading="lazy">'
        h += ">" + (f'<a href="{html.escape(href)}">{img}</a>' if href else img)
        if cap_html: h += f"<figcaption>{cap_html}</figcaption>"
        return h + "</figure>"

    def images(self, line):
        def ok(m):
            return re.match(r"(https?:|/|\.)", m.group(2))
        lk = LINKIMG.fullmatch(line.strip())
        if lk and re.match(r"(https?:|/|\.)", lk.group(2)):
            return "\n" + self.figure(lk.group(2), lk.group(1), attrs(lk.group(3)), href=lk.group(4)) + "\n"
        m = IMG.fullmatch(line.strip())
        if m and ok(m):
            return "\n" + self.figure(m.group(2), m.group(1), attrs(m.group(3))) + "\n"
        def rep(m):
            if not ok(m): return m.group(0)
            a = attrs(m.group(3)); w = width_of(a)
            st = f' style="width:{w};max-width:100%"' if w else ""
            return f'<img src="{html.escape(m.group(2))}" alt="{html.escape(m.group(1))}" loading="lazy"{st}>'
        return IMG.sub(rep, line)

    def body(self, text):
        lines = text.replace("\r\n", "\n").split("\n")
        # pass 1: heading shift + numbering for @sec refs
        in_code = None; has_h1 = False
        for ln in lines:
            f = FENCE.match(ln)
            if f:
                in_code = None if in_code else f.group(2)[0]
                continue
            if not in_code and re.match(r"^# \S", ln): has_h1 = True
        shift = 1 if has_h1 else 0
        out, stack, in_code, counters, hn = [], [], None, [0, 0], 0
        i = 0
        while i < len(lines):
            ln = lines[i]; i += 1
            f = FENCE.match(ln)
            if in_code:
                out.append(ln)
                if f and f.group(2)[0] == in_code[0] and len(f.group(2)) >= len(in_code) and not f.group(3).strip():
                    in_code = None
                continue
            if f:
                info = f.group(3).strip()
                if info.startswith("{"):
                    a = attrs(info)
                    lang = (a["classes"] or ["text"])[0]
                    title = a["kv"].get("filename")
                    info = lang + (' {title="%s"}' % title.replace("\\", "\\\\") if title else "")
                out.append(f.group(1) + f.group(2) + info)
                in_code = f.group(2)
                continue
            if DIV_CLOSE.match(ln) and stack:
                kind, data = stack.pop()
                if kind == "figure":
                    # last paragraph inside a figure div is its caption
                    k = len(out) - 1
                    while k > data["start"] and not out[k].strip(): k -= 1
                    cap = ""
                    if k > data["start"] and not out[k].lstrip().startswith("<"):
                        cap = out[k].strip(); del out[k:]
                    self.fig += 1
                    self.labels[data["id"]] = ("fig", self.fig)
                    out.append("")
                    lead = FIG[self.lang].format(self.fig)
                    text = lead.rstrip(": ：") if cap == "@@NOCAP@@" else lead + inline_md(cap)
                    out.append(f"<figcaption>{text}</figcaption></figure>")
                    out.append("")
                elif kind == "tblwrap":
                    k = len(out) - 1
                    while k > data["start"] and not out[k].strip(): k -= 1
                    cap = out[k].strip(); del out[k:]
                    self.tbl += 1; self.labels[data["id"]] = ("tbl", self.tbl)
                    lead = TBL[self.lang].format(self.tbl)
                    text = lead.rstrip(": ：") if cap == "@@NOCAP@@" else lead + inline_md(cap)
                    out.insert(data["start"], f'<p class="tblcap" id="{data["id"]}">{text}</p>')
                    out.append("")
                elif kind == "details":
                    out += ["", "</details>", ""]
                else:
                    out += ["", "</div>", ""]
                continue
            d = DIV_OPEN.match(ln)
            if d and ln.startswith(":::"):
                a = attrs(d.group(2)); w = width_of(a)
                call = next((c[8:] for c in a["classes"] if c.startswith("callout-")), None)
                st = f' style="max-width:{w}"' if w else ""
                if call:
                    title = a["kv"].get("title")
                    # Quarto: a heading right after the opening line is the callout title
                    j = i
                    while j < len(lines) and not lines[j].strip(): j += 1
                    if not title and j < len(lines) and HEAD.match(lines[j]):
                        title = HEAD.match(lines[j]).group(2); i = j + 1
                    title = title or CALLOUT_LABEL[self.lang].get(call, call.title())
                    if a["kv"].get("collapse") == "true":
                        out += ["", f'<details class="callout c-{call}"><summary class="ct">{inline_md(title)}</summary>', ""]
                        stack.append(("details", {}))
                    else:
                        out += ["", f'<div class="callout c-{call}"><p class="ct">{inline_md(title)}</p>', ""]
                        stack.append(("div", {}))
                elif a["id"] and a["id"].startswith("tbl-"):
                    stack.append(("tblwrap", {"id": a["id"], "start": len(out)}))
                elif a["id"] and a["id"].startswith("fig-"):
                    grid = ' class="fig2"' if any(k.startswith("layout-") for k in a["kv"]) else ""
                    out += ["", f'<figure id="{a["id"]}"{st}><div{grid}>', ""]
                    stack.append(("figure", {"id": a["id"], "start": len(out) - 1}))
                    # close the inner div just before the caption: handled by emitting it now and
                    # letting the caption follow as raw HTML
                    stack[-1][1]["grid"] = True
                else:
                    cls = []
                    if any(k.startswith("layout-") for k in a["kv"]): cls.append("fig2")
                    for c in a["classes"]:
                        cls.append({"macbook-frame": "frame", "img-frame": "frame", "light-content": "light-only",
                                    "dark-content": "dark-only"}.get(c, c))
                    out += ["", f'<div class="{" ".join(cls)}"{st}>', ""]
                    stack.append(("div", {}))
                continue
            h = HEAD.match(ln)
            if h:
                level = len(h.group(1)) + shift
                a = attrs(h.group(3)); title = h.group(2)
                unnum = "unnumbered" in a["classes"]
                hn += 1
                hid = a["id"] or slug(title, hn)
                if not unnum and level in (2, 3):
                    if level == 2: counters = [counters[0] + 1, 0]; num = str(counters[0])
                    else: counters[1] += 1; num = f"{counters[0]}.{counters[1]}"
                    self.labels[hid] = ("sec", num)
                extra = " .unnumbered" if unnum else ""
                out.append(f'{"#" * min(level, 6)} {title} {{#{hid}{extra}}}')
                continue
            # table caption line ": text {#tbl-x}" -> move above the table
            t = re.match(r"^:\s+(.*?)\s*(\{[^}]*\})?\s*$", ln)
            if t and any(l.startswith("|") for l in out[-4:]):
                a = attrs(t.group(2)); self.tbl += 1
                tid = a["id"] or f"tbl-{self.tbl}"
                self.labels[tid] = ("tbl", self.tbl)
                k = len(out) - 1
                while k >= 0 and not out[k].strip(): k -= 1
                while k >= 0 and out[k].startswith("|"): k -= 1
                cap = f'<p class="tblcap" id="{tid}">{TBL[self.lang].format(self.tbl)}{inline_md(t.group(1))}</p>'
                out[k + 1:k + 1] = [cap, ""]
                continue
            ln = self.images(ln)
            ln = re.sub(r'(\]\([^)]*\))\{[^}]*\}', r"\1", ln)                     # [text](url){target=...}
            ln = re.sub(r"\[([^\]]+)\]\{\.([\w-]+)\}", r'<span class="\2">\1</span>', ln)  # [text]{.class}
            out.append(ln)
        text = "\n".join(out)
        # figure divs: close the inner grid div right before the caption
        text = re.sub(r"\n*\n<figcaption>", "\n\n</div>\n<figcaption>", text) if "<figure id=" in text and "<div" in text else text
        text = re.sub(r"(<figure(?: [^>]*)?><img[^>]*>)\n\n</div>\n(<figcaption>)", r"\1\2", text)
        # cross references
        def ref(m):
            lab = self.labels.get(m.group(1))
            if not lab: return m.group(0)
            return f'[{REF[self.lang][lab[0]].format(lab[1])}](#{m.group(1)})'
        text = re.sub(r"(?<![A-Za-z0-9_`/])@((?:fig|tbl|sec|lst)-[\w-]+)", ref, text)
        return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


# ---------------------------------------------------------------- frozen results
CELL = re.compile(r"^:{3,}\s*\{[^}]*\.cell(?=[\s}])[^}]*\}\s*$")
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")


def scan_fence(lines, i):
    """lines[i] opens a fenced block: return (info, content lines, index after the closing fence)."""
    f = FENCE.match(lines[i]); fence = f.group(2); info = f.group(3).strip()
    j = i + 1; buf = []
    while j < len(lines):
        g = FENCE.match(lines[j])
        if g and g.group(2)[0] == fence[0] and len(g.group(2)) >= len(fence) and not g.group(3).strip():
            break
        buf.append(lines[j]); j += 1
    return info, buf, j + 1


def find_close(lines, i):
    """lines[i] opens a ::: div: return the index of its closing line."""
    depth, j = 1, i + 1
    while j < len(lines):
        if FENCE.match(lines[j]):
            j = scan_fence(lines, j)[2]; continue
        if DIV_CLOSE.match(lines[j]):
            depth -= 1
            if depth == 0: return j
        elif DIV_OPEN.match(lines[j]) and lines[j].startswith(":::"):
            depth += 1
        j += 1
    return len(lines) - 1


def info_attrs(info):
    return attrs(info) if info.startswith("{") else {"id": None, "classes": [info] if info else [], "kv": {}}


class Thaw:
    """Turn Quarto's frozen markdown (executed cells as ::: .cell divs) into plain Hugo markdown."""
    def __init__(self, lang, fold_default):
        self.lang, self.fold_default, self.raw = lang, fold_default, []
        self.lst, self.labels = 0, {}

    def code(self, buf, a):
        lang = next((c for c in a["classes"] if c != "cell-code"), "text")
        fold = a["kv"].get("code-fold")
        fold = self.fold_default if fold is None else fold in ("true", "show")
        fence = "```" + lang
        block = [fence] + buf + ["```"]
        cap = []
        if a["id"] and a["id"].startswith("lst-"):
            self.lst += 1; self.labels[a["id"]] = self.lst
            c = a["kv"].get("lst-cap") or ""
            cap = ["", f'<p class="lstcap" id="{a["id"]}">{LST[self.lang].format(self.lst)}{inline_md(c)}</p>']
        if fold:
            summary = a["kv"].get("code-summary") or ("代码" if self.lang == "zh" else "Code")
            return cap + ["", f'<details class="fold"><summary>{html.escape(summary)}</summary>', ""] + block + ["", "</details>", ""]
        return cap + [""] + block + [""]

    def output(self, lines):
        # image captions can span several lines: join them so the image is one line
        merged, k = [], 0
        while k < len(lines):
            ln = lines[k]
            if ln.startswith("![") and not re.search(r"\]\(\S+?\)", ln):
                while k + 1 < len(lines) and not re.search(r"\]\(\S+?\)", ln):
                    k += 1; ln += " " + lines[k].strip()
            merged.append(ln); k += 1
        lines = merged
        res, i = [], 0
        while i < len(lines):
            if FENCE.match(lines[i]):
                info, buf, i = scan_fence(lines, i)
                if info == "{=html}":
                    self.raw.append("\n".join(l for l in buf if l.strip()))
                    res += ["", f"@@HTML{len(self.raw) - 1}@@", ""]
                else:
                    res += ["", "````out"] + [ANSI.sub("", l) for l in buf] + ["````", ""]
                continue
            res.append(lines[i]); i += 1
        return res

    def cell(self, lines, cid=None, tcap=None):
        res, i = [], 0
        while i < len(lines):
            ln = lines[i]
            if FENCE.match(ln):
                info, buf, i = scan_fence(lines, i)
                a = info_attrs(info)
                if "cell-code" in a["classes"]:
                    res += self.code(buf, a)
                continue
            if ln.startswith(":::") and DIV_OPEN.match(ln):
                end = find_close(lines, i)
                a = attrs(DIV_OPEN.match(ln).group(2)); inner = lines[i + 1:end]
                lab = a["id"] if a["id"] and re.match(r"(fig|tbl)-", a["id"]) else None
                lab = lab or (cid if cid and re.match(r"(fig|tbl)-", cid) else None)
                if lab and any(FENCE.match(l) and "{=html}" in l for l in inner):
                    # html output (plotly, DataFrame): wrap so Conv numbers it; caption = text after the last fence
                    k = 0; last = 0
                    while k < len(inner):
                        if FENCE.match(inner[k]): k = scan_fence(inner, k)[2]; last = k
                        else: k += 1
                    cap = " ".join(l.strip() for l in inner[last:] if l.strip()) or tcap or "@@NOCAP@@"
                    if cap:
                        res += ["", "::: {#%s}" % lab] + self.output(inner[:last]) + ["", cap, ":::", ""]
                        i = end + 1; continue
                if lab and lab.startswith("tbl-") and any(l.startswith("Table:") for l in inner):
                    j = next(n for n, l in enumerate(inner) if l.startswith("Table:"))
                    cap = inner[j][6:].strip(); rest = inner[:j] + inner[j + 1:]
                    while j < len(rest) and not rest[j].strip(): del rest[j]
                    out = self.output(rest)
                    while out and not out[-1].strip(): out.pop()
                    res += out + ["", f": {cap} {{#{lab}}}", ""]; i = end + 1; continue
                res += self.output(inner); i = end + 1
                continue
            i += 1
        return [""] + res + [""]

    def run(self, text):
        lines = text.replace("\r\n", "\n").split("\n"); out, i = [], 0
        while i < len(lines):
            ln = lines[i]
            if FENCE.match(ln):
                j = scan_fence(lines, i)[2]; out += lines[i:j]; i = j; continue
            if CELL.match(ln):
                end = find_close(lines, i)
                ca = attrs(re.sub(r"tbl-cap='[^']*'|tbl-colwidths='[^']*'", "", ln.strip().strip(":").strip()))
                tc = re.search(r"tbl-cap='([^']*)'", ln)
                cid = (ca["id"] or "").replace("cell-", "", 1) or None
                out += self.cell(lines[i + 1:end], cid, tc.group(1) if tc else None); i = end + 1; continue
            out.append(ln); i += 1
        return "\n".join(out).replace("](index_files/", "](./index_files/")

    def restore(self, text):
        text = re.sub(r"@@HTML(\d+)@@", lambda m: '<div class="outhtml">' + self.raw[int(m.group(1))] + "</div>", text)
        return text


def pandoc(src, *args):
    r = subprocess.run(["pandoc", *args], input=src, capture_output=True, text=True)
    return r.stdout.strip()


def cite_all(text, bib, csl):
    """Resolve [@key] and @key with pandoc's citeproc; returns (text, references html or None)."""
    keys = set(re.findall(r"^@\w+\{([^,\s]+),", bib.read_text(), re.M))
    if not keys:
        return text, None
    alt = "|".join(sorted(map(re.escape, keys), key=len, reverse=True))
    cmd = ["-f", "markdown", "-t", "plain", "--wrap=none", "-M", "suppress-bibliography=true", "--citeproc", "--csl", str(csl), "--bibliography", str(bib)]
    cache, used = {}, set()
    def render(src):
        if src not in cache:
            cache[src] = pandoc(src, *cmd).replace("\n", " ")
            used.update(re.findall(r"@(" + alt + r")\b", src))
        return cache[src]
    out, in_code = [], None
    for ln in text.split("\n"):
        f = FENCE.match(ln)
        if f:
            in_code = None if in_code else f.group(2)[0]; out.append(ln); continue
        if in_code or "@" not in ln or ln.startswith("@@"):
            out.append(ln); continue
        ln = re.sub(r"\[([^\[\]]*@(?:" + alt + r")\b[^\[\]]*)\](?![(\[{])", lambda m: render(m.group(0)), ln)
        ln = re.sub(r"(?<![\w\[`/@])@(?:" + alt + r")(?![\w-])", lambda m: render(m.group(0)), ln)
        out.append(ln)
    refs = None
    if used:
        doc = "---\nnocite: '" + ", ".join("@" + k for k in sorted(used)) + "'\n---\n\n::: {#refs}\n:::\n"
        refs = pandoc(doc, "-f", "markdown", "-t", "html", "--citeproc", "--csl", str(csl), "--bibliography", str(bib))
        refs = re.sub(r'<div id="refs" class="([^"]*)"[^>]*>', r'<div class="refs">', refs, count=1)
    return "\n".join(out), refs


SKIP_EXTRA = ("index.qmd", "index.md", "references.bib")


def extras(pagedir):
    return [p for p in pagedir.iterdir() if p.name not in SKIP_EXTRA and p.name[0] not in "._"
            and not p.name.endswith(("_files", "_cache"))]


def localize(text, pagedir, bundle, pub, pub_url):
    """Relink files a page uses. HTML demos and files beside the page go to static/pages (Hugo refuses
    .html inside content); other files from the Quarto repo (../../../src/...) go next to the page."""
    copied = {}
    ex = {p.name for p in extras(pagedir)}
    for p in extras(pagedir):
        dst = pub / p.name
        pub.mkdir(parents=True, exist_ok=True)
        if p.is_dir(): shutil.copytree(p, dst, dirs_exist_ok=True)
        else: shutil.copy2(p, dst)
    def fix(path):
        if re.match(r"([a-z]+:|/|#|data:)", path): return path
        clean = path.split("#")[0].split("?")[0]
        tail = path[len(clean):]
        first = clean.split("/")[0]
        if first in ex and not path.startswith("."):
            return pub_url + "/" + clean + tail
        if not (path.startswith("../") or path.startswith("./")): return path
        src = (pagedir / clean).resolve()
        try: src.relative_to(SRC.resolve())
        except ValueError: return path
        if not src.is_file(): return path
        if src.suffix == ".html":
            (pub / "files").mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, pub / "files" / src.name)
            return pub_url + "/files/" + src.name + tail
        name = copied.get(src)
        if not name:
            name = src.name; n = 1
            while (bundle / "files" / name).exists() and (bundle / "files" / name).read_bytes() != src.read_bytes():
                n += 1; name = f"{src.stem}-{n}{src.suffix}"
            (bundle / "files").mkdir(exist_ok=True)
            shutil.copy2(src, bundle / "files" / name); copied[src] = name
        return "files/" + name + tail
    text = re.sub(r'((?:src|href)=")([^"]+)(")', lambda m: m.group(1) + fix(m.group(2)) + m.group(3), text)
    text = re.sub(r'(\]\()([^)\s]+)(\))', lambda m: m.group(1) + fix(m.group(2)) + m.group(3), text)
    return text


def cover_url(img, section, slug_dir):
    if not img: return None
    img = str(img)
    if img.startswith("http"): return img
    # repo-relative images are published with the current site
    p = (Path("/en") / section / slug_dir / img)
    parts = []
    for seg in p.parts:
        if seg == "..": parts.pop()
        elif seg != ".": parts.append(seg)
    return LIVE + "/" + "/".join(parts[1:])


def main():
    report = []
    freeze = SRC / "_freeze"
    for lang in ("en", "zh"):
        for section in SECTIONS:
            sdir = SRC / lang / section
            idx = split_front((sdir / "index.qmd").read_text())[0]
            meta = yaml.safe_load((sdir / "_metadata.yml").read_text()) if (sdir / "_metadata.yml").exists() else {}
            dst = OUT / lang / section
            dst.mkdir(parents=True, exist_ok=True)
            (dst / "_index.md").write_text("---\n" + yaml.safe_dump(
                {"title": idx.get("title", section.title()), "description": idx.get("subtitle", "")},
                allow_unicode=True, sort_keys=False) + "---\n")
            for d in sorted(p for p in sdir.iterdir() if p.is_dir()):
                f = next((d / n for n in ("index.md", "index.qmd") if (d / n).exists()), None)
                if not f: continue
                fm, body = split_front(f.read_text())
                m = re.match(r"(\d{4}-\d{2}-\d{2})-(.*)", d.name)
                date = str(fm.get("date") or m.group(1))[:10]
                executable = bool(re.search(r"^```\{(python|r)\b", body, re.M))
                pd = dst / d.name
                shutil.rmtree(pd, ignore_errors=True); pd.mkdir()
                new = {"title": fm.get("title", d.name), "date": date}
                if fm.get("description"): new["description"] = str(fm["description"]).strip()
                if fm.get("categories"): new["tags"] = [str(c) for c in fm["categories"]]
                img = fm.get("image")
                if img and not str(img).startswith("http") and (d / str(img)).is_file():
                    cov = "cover" + (d / str(img)).suffix; shutil.copy2(d / str(img), pd / cov)
                else:
                    cov = cover_url(img, section, d.name)
                if cov: new["cover"] = cov
                if fm.get("toc-expand") is not None:
                    new["toc_expand"] = 2 if fm["toc-expand"] is True else int(fm["toc-expand"])
                if fm.get("toc-depth") is not None:
                    has_h1 = bool(re.search(r"^# \S", body, re.M))
                    new["toc_depth"] = max(1, min(2, int(fm["toc-depth"]) - (0 if has_h1 else 1)))
                new["aliases"] = [f"/{section}/{m.group(2)}/"] if m else []
                frozen = freeze / lang / section / d.name / "index" / "execute-results" / "html.json"
                status = "converted"
                if executable and frozen.exists():
                    zbody = split_front(json.loads(frozen.read_text())["result"]["markdown"])[1]
                    th = Thaw(lang, bool(fm.get("code-fold", meta.get("code-fold", False))))
                    zbody = th.run(zbody)
                    refs = None
                    if fm.get("bibliography"):
                        csl = (d / str(fm.get("csl", "../../../src/apa.csl"))).resolve()
                        zbody, refs = cite_all(zbody, d / fm["bibliography"], csl)
                    zbody = re.sub(r"^::: \{#refs\}\n:::[ \t]*$", "@@REFS@@", zbody, flags=re.M)
                    cv = Conv(lang); cv.labels.update({k: ("lst", v) for k, v in th.labels.items()})
                    body_out = th.restore(cv.body(zbody))
                    body_out = body_out.replace("@@REFS@@", refs or "")
                    libs = [l for l, key in (("plotly-py", "Plotly.newPlot"), ("plotly-r", "html-widget")) if key in body_out]
                    if libs: new["libs"] = libs
                    figs = frozen.parent.parent / "figure-html"
                    if figs.is_dir(): shutil.copytree(figs, pd / "index_files" / "figure-html")
                    status = "from freeze"
                elif executable:
                    new["needsExport"] = True
                    live = f"{LIVE}/{lang}/{section}/{d.name}/"
                    body_out = ("这篇内容包含需要执行的代码，尚未从 Quarto 导出。[在现有网站阅读全文](%s)。\n" if lang == "zh" else
                                "This page has executable code and has not been exported from Quarto yet. [Read it on the current site](%s).\n") % live
                    status = "stand-in"
                else:
                    body_out = Conv(lang).body(body)
                pub = ROOT / "static" / "pages" / lang / section / d.name
                shutil.rmtree(pub, ignore_errors=True)
                body_out = localize(body_out, d, pd, pub, f"/pages/{lang}/{section}/{d.name}")
                (pd / "index.md").write_text("---\n" + yaml.safe_dump(new, allow_unicode=True, sort_keys=False) + "---\n\n" + body_out)
                report.append((lang, section, d.name, status))
    for r in report: print(*r)
    print(len(report), "pages;", sum(r[3] == "converted" for r in report), "from source,",
          sum(r[3] == "from freeze" for r in report), "from freeze,", sum(r[3] == "stand-in" for r in report), "stand-ins")


if __name__ == "__main__":
    main()

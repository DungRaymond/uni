import fitz

HAND = fitz.Font(fontfile="C:/Users/yvesn/AppData/Local/Temp/qoder-cli/PatrickHand.ttf")
SYM  = fitz.Font(fontfile="C:/Windows/Fonts/seguisym.ttf")

def pick(ch):
    if ch == "\n":
        return HAND
    if HAND.has_glyph(ord(ch)):
        return HAND
    if SYM.has_glyph(ord(ch)):
        return SYM
    return HAND  # space etc.

def char_w(ch, size):
    return pick(ch).text_length(ch, fontsize=size)

def line_w(text, size):
    return sum(char_w(c, size) for c in text)

def wrap(text, size, width):
    words = text.split(" ")
    lines, cur, curw = [], "", 0.0
    for w in words:
        ww = line_w(w, size)
        sp = char_w(" ", size)
        add = ww if cur == "" else sp + ww
        if curw + add <= width or cur == "":
            cur += (" " if cur else "") + w
            curw += add
        else:
            lines.append(cur)
            cur, curw = w, ww
    if cur:
        lines.append(cur)
    return lines

def draw_line(tw, x, y, text, size):
    runs, cur, curfont = [], "", None
    for ch in text:
        f = pick(ch)
        if curfont is None:
            curfont = f
        if f is not curfont:
            runs.append((cur, curfont))
            cur, curfont = ch, f
        else:
            cur += ch
    if cur:
        runs.append((cur, curfont))
    for seg, f in runs:
        if seg == "":
            continue
        tw.append((x, y), seg, font=f, fontsize=size)
        x += f.text_length(seg, fontsize=size)

def make_pdf(blocks, out, title):
    doc = fitz.open()
    W, H = 595, 842
    ml, mr, mt, mb = 54, 54, 60, 60
    width = W - ml - mr
    page = None
    y = mt
    styles = {
        "title":    (24, 30),
        "subtitle": (15, 20),
        "label":    (16, 22),
        "body":     (14.5, 20),
        "sol":      (14, 19),
        "gap":      (6, 12),
    }
    def new_page():
        nonlocal page, y
        p = doc.new_page(width=W, height=H)
        tw = fitz.TextWriter(p.rect)
        return p, tw, mt
    page, tw, y = new_page()
    # running header
    def ensure(h):
        nonlocal page, tw, y
        if y + h > H - mb:
            tw.write_text(page)
            page, tw, y = new_page()
    for kind, text in blocks:
        size, lead = styles[kind]
        if kind == "gap":
            y += size
            continue
        lines = wrap(text, size, width)
        for ln in lines:
            ensure(lead)
            draw_line(tw, ml, y, ln, size)
            y += lead
        y += lead * 0.35
    tw.write_text(page)
    doc.set_metadata({"title": title})
    doc.save(out, deflate=True)
    doc.close()

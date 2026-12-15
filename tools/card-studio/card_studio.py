"""Card studio: post cards (1080x1350) and Stories (1080x1920) from a JSON file, rendered with headless Chrome.

Usage:
  python3 card_studio.py brand.json cards.json out_dir

Needs Python 3.9+ and Chrome or Chromium. Set CHROME=/path/to/chrome if it isn't on PATH.
Writes <id>.png for every card (and <id>.jpg too when Pillow is installed).

brand.json:
  name, handle            shown top left and bottom left
  colors                  bg, ink, grey, accent, glow1, glow2, on_photo (headline colour over a photo)
  font                    CSS font family, e.g. "Inter"; font_file (optional, path to a .ttf/.otf, relative to brand.json)
  mark                    "asterisk" | "dot" | "none": the small brand mark drawn in the accent colour

Each card in cards.json:
  id, layout ("photo" | "number" | "list"), format ("post" default | "story"), rubric (label top right), date
  headline                "\n" breaks lines; keep it under about 45 characters
  grey                    optional second part of the headline, in the grey colour (number and list layouts)
  photo:   photo (path relative to cards.json), focus (CSS object-position, default "50% 40%"),
           head ("top" default | "bottom"), size (headline px, default 150), window (optional, see below), wx, wy
  number:  number (4 characters or fewer), takeaway
  list:    items (3 to 5 short lines)
  window:  {"type": "notes", "title": "...", "text": "..."}
           {"type": "chat", "app": "...", "text": "..."}
           {"type": "calendar", "day": "MON", "number": "14"}
           {"type": "todo", "title": "...", "items": ["...", "..."], "done": 1}
"""
import html
import json
import os
import shutil
import subprocess
import sys
import tempfile

SIZES = {"post": (1080, 1350), "story": (1080, 1920)}


def esc(s):
    return html.escape(str(s), quote=False)


def mark(kind, color, size):
    if kind == "none":
        return ""
    if kind == "dot":
        return f'<i style="width:{size * .7:.0f}px;height:{size * .7:.0f}px;border-radius:50%;background:{color};display:block;flex:none"></i>'
    return (f'<svg style="width:{size}px;height:{size}px;flex:none" viewBox="-50 -50 100 100"><g stroke="{color}" '
            f'stroke-width="17" stroke-linecap="round"><line y1="-40" y2="40"/><line y1="-40" y2="40" transform="rotate(60)"/>'
            f'<line y1="-40" y2="40" transform="rotate(120)"/></g></svg>')


def css(brand, w, h):
    c = brand["colors"]
    face = ""
    if brand.get("font_file"):
        face = f'@font-face{{font-family:"{brand["font"]}";src:url("file://{brand["font_file"]}")}}'
    return f"""{face}*{{box-sizing:border-box;margin:0}}
body{{width:{w}px;height:{h}px;position:relative;overflow:hidden;background:{c["bg"]};color:{c["ink"]};
font-family:"{brand.get("font", "Inter")}","Helvetica Neue",Arial,sans-serif}}
.abs{{position:absolute}}.grey{{color:{c["grey"]}}}
.d{{font-weight:600;letter-spacing:-.035em}}
.g{{position:absolute;border-radius:50%;filter:blur(90px)}}
.meta{{font-size:24px;display:flex;gap:11px;align-items:center}}
.photo{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.h{{font-weight:600;letter-spacing:-.055em;line-height:.86;left:60px;right:60px;text-shadow:0 2px 30px rgba(0,0,0,.18)}}
.onphoto{{color:#fff;text-shadow:0 1px 12px rgba(0,0,0,.35)}}
.win{{background:rgba(255,255,255,.94);border-radius:34px;box-shadow:0 30px 80px rgba(0,0,0,.28),0 2px 6px rgba(0,0,0,.1);overflow:hidden;color:#141414}}
.nbar{{display:flex;justify-content:space-between;padding:22px 30px 0;font-size:25px;color:#E0A100}}
.cal{{width:300px;height:300px;border-radius:66px;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.3);text-align:center;color:#141414}}
.cal b{{display:block;padding-top:34px;font-size:50px;font-weight:600;color:#FF3B30}}
.cal span{{display:block;font-size:170px;line-height:1;letter-spacing:-.05em}}
.row{{display:flex;gap:18px;padding:13px 0;font-size:29px;line-height:1.25}}
.box{{width:34px;height:34px;border-radius:50%;border:3px solid #C9C7C1;flex:none}}
.box.on{{background:#F5B800;border-color:#F5B800}}"""


def window(w, brand):
    t = w["type"]
    if t == "calendar":
        return f'<div class="cal"><b>{esc(w["day"])}</b><span>{esc(w["number"])}</span></div>'
    if t == "notes":
        return (f'<div class="win" style="width:640px"><div class="nbar"><span>‹ Notes</span><span>Done</span></div>'
                f'<div style="padding:14px 30px 32px"><div style="font-size:40px;font-weight:700;letter-spacing:-.02em;line-height:1.12">{esc(w["title"])}</div>'
                f'<div style="font-size:28px;line-height:1.32;margin-top:12px;color:#33312D">{esc(w["text"])}</div></div></div>')
    if t == "chat":
        return (f'<div class="win" style="width:660px"><div class="meta" style="padding:22px 30px;border-bottom:1px solid rgba(0,0,0,.08);color:#6B6964">'
                f'{mark(brand.get("mark", "asterisk"), brand["colors"]["accent"], 24)}<span>{esc(w.get("app", "Chat"))}</span></div>'
                f'<div style="padding:26px 30px 32px"><div style="background:#141414;color:#fff;border-radius:28px 28px 8px 28px;'
                f'padding:22px 26px;font-size:30px;line-height:1.3">{esc(w["text"])}</div></div></div>')
    if t == "todo":
        rows = "".join(f'<div class="row"><i class="box{" on" if i < w.get("done", 0) else ""}"></i><span>{esc(x)}</span></div>'
                       for i, x in enumerate(w["items"]))
        return (f'<div class="win" style="width:600px;padding:26px 30px 24px"><div style="font-size:36px;font-weight:700;'
                f'letter-spacing:-.02em;margin-bottom:8px">{esc(w["title"])}</div>{rows}</div>')
    raise SystemExit(f'Unknown window type "{t}". Use notes, chat, calendar or todo.')


def frame(c, brand, inner, on_photo=False):
    col = brand["colors"]
    m = mark(brand.get("mark", "asterisk"), col["accent"], 24)
    cls = "meta onphoto" if on_photo else "meta grey"
    glows = "" if on_photo else (
        f'<div class="g" style="width:620px;height:620px;left:-240px;top:-220px;background:{col["glow1"]};opacity:.5"></div>'
        f'<div class="g" style="width:560px;height:560px;right:-220px;bottom:-200px;background:{col["glow2"]};opacity:.5"></div>')
    return (f'{glows}{inner}'
            f'<div class="abs {cls}" style="left:60px;top:58px">{m}<span>{esc(brand["name"])}</span></div>'
            f'<div class="abs {cls}" style="right:60px;top:58px">{esc(c.get("rubric", ""))}</div>'
            f'<div class="abs {cls}" style="left:60px;bottom:54px;font-size:22px">{esc(brand.get("handle", ""))}'
            f'{" · " + esc(c["date"]) if c.get("date") else ""}</div>')


def photo_card(c, brand, h):
    top = c.get("head", "top") == "top"
    head = "<br>".join(esc(x) for x in c["headline"].split("\n"))
    scrim = ("linear-gradient(180deg,rgba(0,0,0,.42) 0%,rgba(0,0,0,.08) 45%,rgba(0,0,0,.30) 100%)" if top else
             "linear-gradient(0deg,rgba(0,0,0,.50) 0%,rgba(0,0,0,.08) 50%,rgba(0,0,0,.30) 100%)")
    win = ""
    if c.get("window"):
        wy = c.get("wy", int(h * (.58 if top else .13)))
        win = f'<div class="abs" style="left:{c.get("wx", 380)}px;top:{wy}px">{window(c["window"], brand)}</div>'
    inner = (f'<img class="photo" src="file://{c["photo"]}" style="object-position:{c.get("focus", "50% 40%")}">'
             f'<div class="abs" style="inset:0;background:{scrim}"></div>'
             f'<div class="abs h" style="{"top" if top else "bottom"}:150px;font-size:{c.get("size", 150)}px;'
             f'color:{brand["colors"]["on_photo"]}">{head}</div>{win}')
    return frame(c, brand, inner, on_photo=True)


def headline_block(c, size):
    head = "<br>".join(esc(x) for x in c["headline"].split("\n"))
    grey = f' <span class="grey">{esc(c["grey"])}</span>' if c.get("grey") else ""
    return f'<div class="abs d" style="left:72px;top:190px;width:860px;font-size:{size}px;line-height:1.05">{head}{grey}</div>'


def number_card(c, brand, h):
    n = c["number"]
    size = int(min(500, 720 / (0.52 * max(len(n), 2) + 0.3 * n.count("%"))))
    m = mark(brand.get("mark", "asterisk"), brand["colors"]["accent"], 26)
    inner = (headline_block(c, 58) +
             f'<div class="abs" style="left:52px;bottom:150px;display:flex;flex-direction:column;gap:40px">'
             f'<div class="d" style="font-size:{size}px;line-height:.8;letter-spacing:-.06em;white-space:nowrap">{esc(n)}</div>'
             f'<div style="margin-left:20px;width:720px;font-size:30px;line-height:1.4;display:flex;gap:16px;align-items:baseline">{m}'
             f'<span>{esc(c.get("takeaway", ""))}</span></div></div>')
    return frame(c, brand, inner)


def list_card(c, brand, h):
    items = c["items"]
    if not 3 <= len(items) <= 5:
        raise SystemExit(f'Card {c["id"]}: a list needs 3 to 5 items, got {len(items)}.')
    story = h > 1500
    fs = (54 if story else 44) if max(map(len, items)) <= 52 else (46 if story else 38)
    pad = 56 if story else 40
    li = "".join(f'<div style="display:flex;gap:34px;align-items:baseline;padding:{pad}px 0;border-top:1.5px solid rgba(128,128,128,.4)">'
                 f'<span class="d" style="color:{brand["colors"]["accent"]};font-size:{fs}px;width:44px;flex:none">{i}</span>'
                 f'<span style="font-size:{fs}px;line-height:1.2">{esc(t)}</span></div>' for i, t in enumerate(items, 1))
    inner = headline_block(c, 96 if story else 76) + f'<div class="abs" style="left:72px;right:72px;top:{int(h * .28)}px">{li}</div>'
    return frame(c, brand, inner)


LAYOUTS = {"photo": photo_card, "number": number_card, "list": list_card}


def find_chrome():
    for name in [os.environ.get("CHROME"), "google-chrome", "chromium", "chromium-browser", "chrome",
                 "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]:
        if name and (shutil.which(name) or os.path.exists(name)):
            return shutil.which(name) or name
    raise SystemExit("Chrome or Chromium not found. Set CHROME=/path/to/chrome.")


def render(c, brand, out_dir, chrome):
    if c.get("layout") not in LAYOUTS:
        raise SystemExit(f'Card {c.get("id")}: layout must be one of {", ".join(LAYOUTS)}.')
    w, h = SIZES[c.get("format", "post")]
    body = LAYOUTS[c["layout"]](c, brand, h)
    png = os.path.join(out_dir, c["id"] + ".png")
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(f"<!doctype html><meta charset=utf-8><style>{css(brand, w, h)}</style><body>{body}")
        page = f.name
    try:
        subprocess.run([chrome, "--headless=new", "--no-sandbox", "--hide-scrollbars", "--allow-file-access-from-files",
                        f"--window-size={w},{h}", "--force-device-scale-factor=1", "--virtual-time-budget=3000",
                        f"--screenshot={png}", "file://" + page], check=True, capture_output=True)
    finally:
        os.remove(page)
    try:
        from PIL import Image
        Image.open(png).convert("RGB").save(png[:-4] + ".jpg", quality=92)
    except ImportError:
        pass
    return png


def main(brand_path, cards_path, out_dir):
    brand = json.load(open(brand_path, encoding="utf-8"))
    if brand.get("font_file"):
        brand["font_file"] = os.path.abspath(os.path.join(os.path.dirname(brand_path), brand["font_file"]))
    cards = json.load(open(cards_path, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(cards_path))
    out_dir = os.path.abspath(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    chrome = find_chrome()
    for c in cards:
        if c.get("photo"):
            c["photo"] = os.path.abspath(os.path.join(base, c["photo"]))
            if not os.path.exists(c["photo"]):
                raise SystemExit(f'Card {c["id"]}: photo not found: {c["photo"]}')
        print(render(c, brand, out_dir, chrome))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])

"""Build one self-contained HTML file of the pitch deck, to send by e-mail.

Inlines the CSS, the scripts (Reveal.js, GSAP, d3, the deck's own), every image and the demo video, so the file
opens with a double click in Chrome, Edge or Firefox, with all animations, and needs no server and no other files.
The live-app links (click a screen / press D) are switched off, since the app is not inside the file.
The fonts (Archivo, Public Sans) still come from Google Fonts when online; offline the browser uses its own fonts.

Usage:
    python3 scripts/deck/build_single_html.py OUT.html [VIDEO.mp4]

VIDEO defaults to media/video/Statonauts_demo_EN.mp4; pass a lighter encode to keep the file under ~25 MB for e-mail.
"""
import base64, mimetypes, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DECK = os.path.join(ROOT, "deck", "pitch-scurt-final")
out = sys.argv[1]
video = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "media", "video", "Statonauts_demo_EN.mp4")


def path_of(ref):
    return os.path.normpath(os.path.join(DECK, ref.split("?")[0].split("#")[0]))


def read(ref):
    return open(path_of(ref), encoding="utf-8").read()


def data_uri(ref):
    p = path_of(ref)
    mime = mimetypes.guess_type(p)[0] or "application/octet-stream"
    return f"data:{mime};base64," + base64.b64encode(open(p, "rb").read()).decode()


html = open(os.path.join(DECK, "index.html"), encoding="utf-8").read()

# images (before the scripts go in, so template strings inside them are left alone)
html = re.sub(r'(<img[^>]*?\ssrc=")((?!data:|https?:)[^"]+)"', lambda m: m.group(1) + data_uri(m.group(2)) + '"', html)

# the import map: Three.js (the particle field) as a data: URL, since browsers do not load modules from file://
html = re.sub(r'(<script type="importmap">)(.*?)(</script>)', lambda m: m.group(1) + re.sub(
    r'"three":"([^"]+)"', lambda t: '"three":"' + data_uri(t.group(1)).replace("application/javascript", "text/javascript") + '"',
    m.group(2)) + m.group(3), html, flags=re.S)

# stylesheets
html = re.sub(r'<link rel="stylesheet" href="((?!https?:)[^"]+)">',
              lambda m: "<style>\n" + read(m.group(1)) + "\n</style>", html)


# scripts (the deck's live links are switched off in wow.js)
def script(m):
    js = read(m.group(1))
    if m.group(1).startswith("wow.js"):
        js = js.replace("if (!LIVE[key]) return;", "return;")
        js = js.replace("function openLive(url) {", "function openLive(url) { return;")
    return "<script>\n" + js.replace("</script", "<\\/script") + "\n</script>"


html = re.sub(r'<script src="((?!https?:)[^"]+)"></script>', script, html)
html = re.sub(r'<script type="module" src="((?!https?:)[^"]+)"></script>',
              lambda m: script(m).replace("<script>", '<script type="module">', 1), html)

# the hint about opening the app live
html = html.replace("Press → to play the recorded demo · click a screen, or press D, to open it live",
                    "Press → to play the recorded demo")

# the video: stored once as base64, turned into a blob URL when the page opens
vid_re = r'<video src="[^"]+"'
assert re.search(vid_re, html), "demo video tag not found"
html = re.sub(vid_re, '<video id="demoVideo"', html, count=1)
b64 = base64.b64encode(open(video, "rb").read()).decode()
loader = ('<script type="application/octet-stream" id="demoVideoData">' + b64 + "</script>\n"
          "<script>(function(){var b=atob(document.getElementById('demoVideoData').textContent),n=b.length,"
          "u=new Uint8Array(n);for(var i=0;i<n;i++)u[i]=b.charCodeAt(i);"
          "document.getElementById('demoVideo').src=URL.createObjectURL(new Blob([u],{type:'video/mp4'}));})();</script>\n")
head, _, tail = html.rpartition("</body>")  # the last one: the notes plugin carries a </body> of its own
html = head + loader + "</body>" + tail

left = re.findall(r'(?:src|href)="(?!data:|https?:|#|mailto:)[^"]+"', html)
open(out, "w", encoding="utf-8").write(html)
print(f"{out}: {os.path.getsize(out) / 1e6:.1f} MB; references left to local files: {left or 'none'}")

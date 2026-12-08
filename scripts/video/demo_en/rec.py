"""Record the English demo: the app driven in headless Chrome over the DevTools protocol (screencast frames),
subtitles drawn on the page, no voice. Writes OUT/timeline.json (for enc.swift) and OUT/demo.srt."""
import base64, json, os, re, socket, struct, subprocess, sys, threading, time, urllib.request, queue, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from scene_en import SCENE  # noqa: E402

BASE = "http://127.0.0.1:8770/pages/"
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out")
W, H = 1280, 720
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 9339
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(os.path.join(OUT, "frames"))

steps = [dict(chap=chap, page=page, sub=sub, act=act, dur=hold) for chap, page, sub, hold, act in SCENE]


# ---------- minimal CDP client ----------
class CDP:
    def __init__(self, ws_url):
        m = re.match(r"ws://([^:/]+):(\d+)(/.*)", ws_url)
        self.s = socket.create_connection((m.group(1), int(m.group(2))))
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall((f"GET {m.group(3)} HTTP/1.1\r\nHost: {m.group(1)}:{m.group(2)}\r\nUpgrade: websocket\r\n"
                        f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.s.recv(4096)
        self.rest = buf.split(b"\r\n\r\n", 1)[1]
        self.lock = threading.Lock(); self.idlock = threading.Lock(); self.id = 0; self.waiters = {}; self.events = queue.Queue()
        self.frames = []; self.fdir = os.path.join(OUT, "frames")
        threading.Thread(target=self._reader, daemon=True).start()

    def _recv_exact(self, n):
        while len(self.rest) < n:
            d = self.s.recv(1 << 20)
            if not d:
                raise EOFError
            self.rest += d
        out, self.rest = self.rest[:n], self.rest[n:]
        return out

    def _read_msg(self):
        data = b""
        while True:
            b0, b1 = self._recv_exact(2)
            n = b1 & 0x7F
            if n == 126: n = struct.unpack(">H", self._recv_exact(2))[0]
            elif n == 127: n = struct.unpack(">Q", self._recv_exact(8))[0]
            data += self._recv_exact(n)
            if b0 & 0x80:
                return data

    def _send_raw(self, text):
        p = text.encode(); hdr = bytearray([0x81]); mask = os.urandom(4)
        if len(p) < 126: hdr.append(0x80 | len(p))
        elif len(p) < 65536: hdr.append(0x80 | 126); hdr += struct.pack(">H", len(p))
        else: hdr.append(0x80 | 127); hdr += struct.pack(">Q", len(p))
        with self.lock:
            self.s.sendall(bytes(hdr) + mask + bytes(c ^ mask[i % 4] for i, c in enumerate(p)))

    def _reader(self):
        while True:
            try:
                msg = json.loads(self._read_msg())
            except Exception:
                return
            if msg.get("method") == "Page.screencastFrame":
                p = msg["params"]; fn = os.path.join(self.fdir, f"f{len(self.frames):05d}.jpg")
                open(fn, "wb").write(base64.b64decode(p["data"]))
                self.frames.append({"f": os.path.basename(fn), "t": time.time()})
                self._send_raw(json.dumps({"id": 10**9 + len(self.frames), "method": "Page.screencastFrameAck", "params": {"sessionId": p["sessionId"]}}))
            elif "id" in msg and msg["id"] in self.waiters:
                self.waiters.pop(msg["id"]).put(msg)
            elif "method" in msg:
                self.events.put(msg)

    def call(self, method, **params):
        with self.idlock:
            self.id += 1; mid = self.id
        q = queue.Queue(); self.waiters[mid] = q
        self._send_raw(json.dumps({"id": mid, "method": method, "params": params}))
        r = q.get(timeout=60)
        if "error" in r:
            raise RuntimeError(f"{method}: {r['error']}")
        return r.get("result", {})

    def js(self, expr):
        r = self.call("Runtime.evaluate", expression=expr, awaitPromise=True, returnByValue=True)
        if "exceptionDetails" in r:
            print("  js error:", r["exceptionDetails"].get("exception", {}).get("description", "")[:200])
        return r.get("result", {}).get("value")


prof = os.path.join(OUT, "profile")
chrome = subprocess.Popen([CHROME, "--headless=new", f"--remote-debugging-port={PORT}", f"--user-data-dir={prof}",
                           f"--window-size={W},{H}", "--hide-scrollbars", "--force-device-scale-factor=1",
                           "--enable-unsafe-swiftshader", "--no-first-run", "--lang=en-US", "about:blank"],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try:
            tl = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json/list")); break
        except Exception:
            time.sleep(0.2)
    ws = [t for t in tl if t["type"] == "page"][0]["webSocketDebuggerUrl"]
    c = CDP(ws)
    c.call("Page.enable"); c.call("Runtime.enable")
    c.call("Emulation.setDeviceMetricsOverride", width=W, height=H, deviceScaleFactor=1, mobile=False)
    INIT = open(os.path.join(HERE, "overlay.js"), encoding="utf-8").read()
    c.call("Page.addScriptToEvaluateOnNewDocument", source=INIT)

    def restart_cast():
        try: c.call("Page.stopScreencast")
        except Exception: pass
        c.call("Page.startScreencast", format="jpeg", quality=88, maxWidth=W, maxHeight=H, everyNthFrame=1)

    def goto(page):
        c.js("try{localStorage.setItem('sta-lang','en'); localStorage.setItem('sta-theme','light')}catch(e){}; 1")
        while not c.events.empty(): c.events.get()
        c.call("Page.navigate", url=BASE + page)
        end = time.time() + 20
        while time.time() < end:
            try:
                e = c.events.get(timeout=0.5)
                if e.get("method") == "Page.loadEventFired": break
            except queue.Empty:
                pass
        c.js("try{localStorage.setItem('sta-lang','en')}catch(e){}; __closeAI(); 1")
        restart_cast()
        time.sleep(1.0)

    def key_enter():
        for t in ("keyDown", "keyUp"):
            c.call("Input.dispatchKeyEvent", type=t, key="Enter", code="Enter", windowsVirtualKeyCode=13, nativeVirtualKeyCode=13,
                   **({"text": "\r"} if t == "keyDown" else {}))

    def act(a):
        if not a: return
        k = a[0]
        if k == "js": c.js(a[1])
        elif k == "scroll": c.js(f"window.scrollBy({{top:{a[1]},behavior:'smooth'}})")
        elif k == "sel": c.js(f"(()=>{{const e=document.querySelector({json.dumps(a[1])}); scrollTo({{top:e.getBoundingClientRect().top+scrollY-96,behavior:'smooth'}})}})()")
        elif k == "find": c.js(f"__scrollText({json.dumps(a[1])})")
        elif k == "assistant_ask":
            c.js("document.querySelector('.sta-launch').click()"); time.sleep(0.9)
            c.js("(()=>{const i=document.querySelector('.sta-panel input, .sta-panel textarea'); i.focus(); __ping(i)})()")
            for ch in a[1]:
                c.call("Input.insertText", text=ch); time.sleep(0.06)
            time.sleep(0.3); key_enter()
        elif k == "slider":
            c.js(f"__slide({json.dumps(a[1])},{a[2]})")
        elif k == "county":
            c.js("document.getElementById('roMap').scrollIntoView({behavior:'smooth',block:'center'})"); time.sleep(1.2)
            c.js(f"__pickCounty({json.dumps(a[1])})"); time.sleep(1.5)
            c.js(f"(()=>{{const b=document.getElementById({json.dumps(a[2])}); __ping(b); b.click()}})()")
        elif k == "countries":
            c.js("(()=>{const e=document.getElementById('evScore'); e.scrollIntoView({behavior:'smooth',block:'center'})})()")
            time.sleep(1.2)
            for code in a[1]:
                c.js(f"(()=>{{const b=document.querySelector('[data-load=\"{code}\"]'); __ping(b); b.click(); __ping(document.getElementById('evScore'))}})()")
                time.sleep(2.6)
        elif k == "brief":
            c.js(f"__setSel('rbAud',{json.dumps(a[1])})"); time.sleep(0.6)
            c.js(f"__setSel('rbCounty',{json.dumps(a[2])})"); time.sleep(0.7)
            c.js("window.scrollBy({top:430,behavior:'smooth'})")
        elif k == "ua":
            c.js("window.scrollTo({top:0,behavior:'smooth'})"); time.sleep(0.7)
            c.js("__lang('UA')"); time.sleep(2.0); restart_cast()
            c.js(f"__cap({json.dumps(cur_step['sub'])},{json.dumps(cur_step['chap'])})")
            c.js(f"__setSel('rbAud',{json.dumps(a[1])})"); time.sleep(0.6)
            c.js(f"__setSel('rbCounty',{json.dumps(a[2])})"); time.sleep(0.8)
            c.js("window.scrollBy({top:430,behavior:'smooth'})")
        elif k == "ask":
            c.js("__closeAI(); document.querySelector('.sta-launch').click()"); time.sleep(1.0)
            c.js("(()=>{const i=document.querySelector('.sta-panel input, .sta-panel textarea'); i.focus(); __ping(i)})()")
            for ch in a[1]:
                c.call("Input.insertText", text=ch); time.sleep(0.05)
            time.sleep(0.3); key_enter(); time.sleep(1.6)
            for _ in range(1):
                c.js("(()=>{const L=document.querySelector('.sta-panel .sta-log'); const m=[...L.querySelectorAll('.sta-msg.bot')].pop(); if(m) L.scrollTo({top:m.offsetTop-L.offsetTop-8,behavior:'smooth'})})()"); time.sleep(1.4)
        elif k == "pulse":
            c.js("(()=>{const s=document.getElementById('acum'); scrollTo({top:s.getBoundingClientRect().top+scrollY-70,behavior:'smooth'})})()"); time.sleep(1.3)
            c.js("(()=>{const b=document.getElementById('lpGo'); __ping(b); b.click()})()"); time.sleep(1.0)
            c.js("(()=>{const r=[...document.querySelectorAll('#lpRows > *')]; const t=r[1]||r[0]; if(t) scrollTo({top:t.getBoundingClientRect().top+scrollY-96,behavior:'smooth'})})()")
        elif k == "tour3d":
            time.sleep(0.4)
            c.js("(()=>{const b=[...document.querySelectorAll('button')].find(x=>/Dark theme/i.test((x.getAttribute('aria-label')||'')+(x.title||''))); if(b){__ping(b); b.click()}})()"); time.sleep(1.2)
            c.js("(()=>{const b=document.getElementById('h3Tour'); __ping(b); b.click()})()")
        elif k == "film":
            c.js("(()=>{const v=document.getElementById('fvVideo'); v.scrollIntoView({block:'center'}); v.muted=true; try{v.currentTime=" + str(a[1]) + "}catch(e){}; v.play()})()")
        elif k == "map":
            time.sleep(0.5)
            c.js(f"(()=>{{const b=[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==={json.dumps(a[1])}); __ping(b); b.click()}})()"); time.sleep(1.6)
            c.js("(()=>{const s=document.getElementById('h3Search'); __ping(s); s.focus()})()"); time.sleep(0.3)
            for ch in a[2]:
                c.call("Input.insertText", text=ch); time.sleep(0.09)
            c.js("(()=>{const s=document.getElementById('h3Search'); s.dispatchEvent(new Event('input',{bubbles:true})); s.dispatchEvent(new Event('change',{bubbles:true})); s.blur()})()")
        elif k == "search_id":
            c.js(f"(()=>{{const s=document.getElementById({json.dumps(a[1])}); scrollTo({{top:Math.max(0,s.getBoundingClientRect().top+scrollY-140),behavior:'smooth'}}); __ping(s); s.focus()}})()"); time.sleep(0.9)
            for ch in a[2]:
                c.call("Input.insertText", text=ch); time.sleep(0.12)
            c.js(f"document.getElementById({json.dumps(a[1])}).dispatchEvent(new Event('input',{{bubbles:true}}))")
        elif k == "sim":
            c.js("(()=>{const s=document.getElementById('simulator'); scrollTo({top:s.getBoundingClientRect().top+scrollY-80,behavior:'smooth'})})()"); time.sleep(1.4)
            c.js("(()=>{const b=document.getElementById('allFixes'); __ping(b); b.click(); setTimeout(()=>__ping(document.getElementById('simScore')),600)})()")
        elif k == "years":
            c.js("(()=>{const s=document.getElementById('sc-y0'); scrollTo({top:s.getBoundingClientRect().top+scrollY-200,behavior:'smooth'})})()"); time.sleep(1.0)
            for i in range(a[1]):
                c.js(f"(()=>{{const s=document.getElementById('sc-y{i}'); if(!s) return; __ping(s); s.value=s.options[1+({i}%4)].value; s.dispatchEvent(new Event('input',{{bubbles:true}})); s.dispatchEvent(new Event('change',{{bubbles:true}}))}})()")
                time.sleep(0.65)
        elif k == "chip":
            time.sleep(0.6)
            c.js(f"(()=>{{const b=[...document.querySelectorAll('button,label')].find(x=>x.textContent.replace(/\s+/g,' ').includes({json.dumps(a[1])})); if(!b) return; scrollTo({{top:Math.max(0,b.getBoundingClientRect().top+scrollY-260),behavior:'smooth'}}); setTimeout(()=>{{__ping(b); b.click()}},700)}})()")
            time.sleep(1.6); c.js("window.scrollBy({top:380,behavior:'smooth'})")
        elif k == "glide":
            c.js(f"__glide({a[1]},{a[2]})")
        elif k == "run":
            c.js(f"(()=>{{const b=document.getElementById({json.dumps(a[1])}); __ping(b); b.click()}})()"); time.sleep(1.8)
            c.js("window.scrollBy({top:330,behavior:'smooth'})")
        elif k == "dark":
            time.sleep(1.0)
            c.js("(()=>{const b=[...document.querySelectorAll('button')].find(x=>/Dark theme/i.test((x.getAttribute('aria-label')||'')+(x.title||''))); if(b){__ping(b); b.click()}})()")
        elif k == "layers":
            time.sleep(0.8)
            for name in a[1]:
                c.js(f"(()=>{{const b=[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==={json.dumps(name)}); __ping(b); b.click()}})()")
                time.sleep(2.1)
        elif k == "fly":
            c.js("(()=>{const s=document.getElementById('h3Search'); __ping(s); s.focus()})()"); time.sleep(0.5)
            for ch in a[1]:
                c.call("Input.insertText", text=ch); time.sleep(0.12)
            c.js("(()=>{const s=document.getElementById('h3Search'); s.dispatchEvent(new Event('input',{bubbles:true})); s.dispatchEvent(new Event('change',{bubbles:true})); s.blur()})()")
        elif k == "palette":
            c.js("__closeAI(); 1"); time.sleep(0.4)
            c.js("(()=>{const b=[...document.querySelectorAll('button')].find(x=>/Ctrl K/.test(x.textContent)); __ping(b); b.click()})()"); time.sleep(0.8)
            for ch in a[1]:
                c.call("Input.insertText", text=ch); time.sleep(0.14)
            time.sleep(0.9); key_enter()
        elif k == "sheet":
            c.js(f"(()=>{{const tr=[...document.querySelectorAll('#evStats tr')][{a[1]}]; scrollTo({{top:tr.getBoundingClientRect().top+scrollY-260,behavior:'smooth'}})}})()"); time.sleep(2.2)
            c.js(f"(()=>{{const s=[...document.querySelectorAll('#evStats tr')][{a[1]}].querySelector('select'); __ping(s); s.value='1'; s.dispatchEvent(new Event('input',{{bubbles:true}})); s.dispatchEvent(new Event('change',{{bubbles:true}})); setTimeout(()=>__ping(document.getElementById('evScore')),500)}})()")
        elif k == "search":
            c.js("(()=>{const s=document.getElementById('evidenceSearch'); scrollTo({top:s.getBoundingClientRect().top+scrollY-120,behavior:'smooth'})})()"); time.sleep(0.9)
            c.js("(()=>{const s=document.getElementById('evidenceSearch'); __ping(s); s.focus()})()"); time.sleep(0.4)
            for ch in a[1]:
                c.call("Input.insertText", text=ch); time.sleep(0.18)
            c.js("(()=>{const s=document.getElementById('evidenceSearch'); s.dispatchEvent(new Event('input',{bubbles:true}))})()")
        elif k == "click_find":
            c.js(f"(()=>{{const b=document.getElementById({json.dumps(a[1])}); b.scrollIntoView({{block:'center',behavior:'smooth'}}); setTimeout(()=>{{__ping(b); b.click()}},700)}})()")
            time.sleep(2.5); c.js(f"__scrollText({json.dumps(a[2])})")

    def safe_act(a):
        try: act(a)
        except Exception as e: print("  action skipped:", a[0] if a else a, str(e)[:80])

    c.call("Page.startScreencast", format="jpeg", quality=88, maxWidth=W, maxHeight=H, everyNthFrame=1)
    clips = []; cur = None; t0 = None
    for s in steps:
        if s["page"] != cur:
            here = c.js("location.pathname") or ""
            if cur and here.endswith("/" + s["page"]):  # already there (Ctrl K navigated)
                time.sleep(0.6); c.js("__closeAI(); 1")
            else:
                if cur: c.js("__cap('','')")
                goto(s["page"])
            cur = s["page"]
        if t0 is None: t0 = time.time()
        cur_step = s
        c.js(f"__cap({json.dumps(s['sub'])},{json.dumps(s['chap'])})")
        start = time.time()
        threading.Thread(target=safe_act, args=(s["act"],), daemon=True).start()
        clips.append({"wav": "", "t": start - t0, "dur": s["dur"], "text": s["sub"]})
        hold = s["dur"]
        time.sleep(max(0, start + hold - time.time()))
    time.sleep(0.4); c.js("__cap('','')"); time.sleep(1.2)
    t_end = time.time() - t0
    c.call("Page.stopScreencast")
    frames = [dict(f, t=f["t"] - t0) for f in c.frames]
    json.dump({"w": W, "h": H, "end": t_end, "frames": frames, "clips": clips}, open(os.path.join(OUT, "timeline.json"), "w"), indent=0)
    def ts(x):
        ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    with open(os.path.join(OUT, "demo.srt"), "w", encoding="utf-8") as f:
        for i, cl in enumerate(clips):
            end = clips[i + 1]["t"] - 0.05 if i + 1 < len(clips) else cl["t"] + cl["dur"]
            f.write(f"{i + 1}\n{ts(cl['t'])} --> {ts(end)}\n{cl['text']}\n\n")
    print("recorded", round(t_end, 1), "s,", len(frames), "frames")
finally:
    chrome.terminate()

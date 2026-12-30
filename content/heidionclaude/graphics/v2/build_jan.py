"""Jan 15 (#13): a fun last slide after the existing image. Jan 25 (#15): a 4-slide carousel with its own layout.
Run: python3 -I build_jan.py   then: node render_v2.mjs jan-
"""
import sys, pathlib, re
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
import build_v2 as V  # noqa: E402
g, head = V.g, V.head

# ---------- Jan 15, slide 2 of 2: Customer Reply Bingo ----------
squares = ["Thanks so much for reaching out!", "Happy to help!", "Per my last email…", "Great question!",
           "Claude drafts.<br>You send.", "Let me know if you have questions!",
           "Sorry for the delay!", "Following up on this", "Here's the link again"]
cells = ""
for i, t in enumerate(squares):
    free = i == 4
    stamp = '<div style="position:absolute;inset:10px 40px;border:7px solid #A0466F;border-radius:50%;opacity:.85"></div>' if i in (0, 2, 7) else ""
    cells += (f'<div style="position:relative;height:200px;border-radius:20px;background:{"#54295A" if free else "#FBF8F2"};'
              f'display:flex;align-items:center;justify-content:center;text-align:center;padding:{"52px 14px 14px" if free else "18px"};'
              f'font:{"700 36px" if free else "500 34px"}/1.2 Lexend;color:{"#FBF8F2" if free else "#1A1816"};'
              f'box-shadow:0 14px 30px rgba(30,10,30,.15)">{"<span style=\"font:600 32px Lexend;letter-spacing:.16em;color:#D9BE74;position:absolute;top:14px\">FREE</span>" if free else ""}{t}{stamp}</div>')
JAN15 = g("rose", "2 / 2", head("Customer reply <em>bingo.</em>", top=140, size=108) + f"""
<div class="abs" style="left:72px;right:72px;top:390px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px">{cells}</div>
<div class="abs" style="left:72px;right:72px;top:1060px;font:500 36px/1.35 Lexend;color:#38203E">Typed one of these 3 times this week? <b style="color:#A0466F">That's a bingo.</b></div>""",
          "Your most-typed one?")

# ---------- Jan 25: 4 slides, new layout ----------
c1 = V.S[15]
c1 = re.sub(r'<span class="pill">[^<]*</span>', '<span class="pill">Swipe →</span>', c1)
c1 = re.sub(r'(<div class="tag"><span>Heidi on Claude</span><span>)[^<]*(</span>)', r'\g<1>1 / 4\2', c1, count=1)

# slide 2: one real-sounding idea fanned into 3 angles (illustrative example, labelled)
angles = [("STORY", "Why the website can wait"), ("MYTH", "“You need a website first.” You don't."), ("HOW-TO", "3 questions to ask before you build one")]
fan = "".join(f'<div class="abs card" style="left:{x}px;top:{y}px;width:600px;padding:34px 38px;transform:rotate({r}deg)"><div style="font:600 32px Lexend;letter-spacing:.16em;color:#A0466F">{k}</div><div class="s" style="font-size:50px;line-height:1.1;color:#38203E;margin-top:10px">{t}</div></div>'
              for (k, t), (x, y, r) in zip(angles, ((72, 560, -3), (300, 760, 2), (110, 960, -1))))
s2 = g("ink", "2 / 4", head("Watch <em>1 idea</em> split.", top=140, size=108, color="#F8F4ED") + """
<div class="abs" style="left:72px;right:72px;top:320px;border:4px dashed #D9BE74;border-radius:28px;padding:30px 36px">
 <div style="font:600 32px Lexend;letter-spacing:.16em;color:#D9BE74">THE IDEA (EXAMPLE)</div>
 <div class="s" style="font-size:54px;color:#F8F4ED;margin-top:8px">A client asked: “Do I need a website?”</div></div>""" + fan, "Swipe →")

# slide 3: the prompt as a chat message, Claude replying with the shape of the answer
s3 = g("paper", "3 / 4", head("Send it <em>like this.</em>", top=140, size=108) + """
<div class="abs" style="left:200px;right:72px;top:340px;background:#54295A;color:#FBF8F2;border-radius:44px 44px 10px 44px;padding:38px 44px;font:500 40px/1.4 Lexend">Here's 1 idea: [paste it]. Give me 3 angles, 3 hooks per angle, and the best format for each.</div>
<div class="abs" style="left:72px;right:240px;top:720px;background:#FBF8F2;color:#1A1816;border-radius:44px 44px 44px 10px;padding:34px 40px;box-shadow:0 20px 40px rgba(0,0,0,.1)">
 <div style="font:600 32px Lexend;letter-spacing:.16em;color:#A0466F">CLAUDE</div>
 <div style="font:500 38px/1.45 Lexend;margin-top:8px">Angle 1: Story<br>Hook A · Hook B · Hook C<br>Best format: carousel</div>
 <div style="font:500 34px Lexend;color:#8a8079;margin-top:10px">…then angles 2 and 3</div></div>
<div class="abs" style="left:72px;right:72px;top:1100px;font:500 38px Lexend;color:#38203E">Pick your favorites. Rewrite in your voice. Schedule.</div>""", "Swipe →")

# slide 4: the call to action, as a week calendar filled from one idea
days = "".join(f'<div style="flex:1;border-radius:20px;background:{"#D9BE74" if i < 5 else "rgba(255,255,255,.12)"};padding:24px 0;text-align:center"><div style="font:600 32px Lexend;color:{"#1A1816" if i < 5 else "#EFDEE2"}">{d}</div><div style="font:700 40px Lexend;color:{"#1A1816" if i < 5 else "#EFDEE2"};margin-top:8px">{"✓" if i < 5 else "·"}</div></div>' for i, d in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]))
s4 = g("plum", "4 / 4", head("1 idea. <em>A week, done.</em>", top=140, size=108, color="#FBF8F2") + f"""
<div class="abs" style="left:72px;right:72px;top:380px;display:flex;gap:12px">{days}</div>
<div class="abs card" style="left:72px;right:72px;top:640px;padding:46px 50px">
 <div style="font:600 32px Lexend;letter-spacing:.16em;color:#A0466F">FREE COMMUNITY</div>
 <div class="s" style="font-size:56px;color:#38203E;margin-top:12px">heidionclaude.com/community</div>
 <div style="font:400 38px/1.4 Lexend;color:#5A5048;margin-top:16px">Bring your 1 idea. We'll split it together.</div></div>
<div class="abs" style="left:72px;right:72px;top:1060px;font:500 38px Lexend;color:#FBF8F2">On Instagram or Facebook? Comment <b style="color:#D9BE74">SUBTRACT</b> for the link.</div>""", "Join free")

if __name__ == "__main__":
    out = HERE / "html"
    docs = {"jan-15-2": JAN15, "jan-25-1": c1, "jan-25-2": s2, "jan-25-3": s3, "jan-25-4": s4}
    for k, d in docs.items():
        assert "—" not in d and "–" not in d and " just " not in d.lower(), k
        (out / f"{k}.html").write_text(d)
    print("wrote", len(docs))

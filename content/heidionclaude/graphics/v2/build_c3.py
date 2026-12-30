"""3-slide carousels for the 14 posts still ahead (strategy C).
Slide 1 = the v2 cover with "Swipe →". Slide 2 = the how-to. Slide 3 = one call to action:
free community for tip posts, 1:1 working session for proof posts (#21, #26).
Run: python3 -I build_c3.py   then: node render_v2.mjs c3-
"""
import re, sys, pathlib
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
import build_v2 as V  # noqa: E402

g, head = V.g, V.head
POSTS = [14, 22, 6, 26, 16, 18, 21, 25, 12, 28, 23, 24, 27, 30]
# saved for a later run, not scheduled
LATER = [1, 2, 3, 4, 7, 8, 9, 10, 11, 20, 13, 15]
ONE_ON_ONE = {21, 26, 7}

def cover(n):
    doc = V.S[n]
    doc = re.sub(r'<span class="pill">[^<]*</span>', '<span class="pill">Swipe →</span>', doc)
    return re.sub(r'(<div class="tag"><span>Heidi on Claude</span><span>)[^<]*(</span>)', r'\g<1>1 / 3\2', doc, count=1)

def card(text, size=46):
    return f'<div class="card" style="padding:34px 40px;margin-bottom:22px"><div style="font:500 {size}px/1.3 Lexend;color:#1A1816">{text}</div></div>'

def prompt(text, size=40):
    return (f'<div class="card" style="padding:40px 44px;border:5px solid #D9BE74">'
            f'<div style="font:600 32px Lexend;letter-spacing:.16em;color:#8C6A2A;margin-bottom:14px">COPY THIS</div>'
            f'<div class="s" style="font-size:{size+12}px;line-height:1.15;color:#38203E">“{text}”</div></div>')

def steps(items, size=46, dot="#A0466F"):
    return "".join(f'<div style="display:flex;gap:28px;align-items:center;margin-bottom:24px"><div style="flex:none;width:92px;height:92px;border-radius:50%;background:{dot};color:#fff;font:600 46px Lexend;display:flex;align-items:center;justify-content:center">{i}</div><div class="card" style="flex:1;padding:26px 32px;font:500 {size}px/1.25 Lexend;color:#1A1816">{t}</div></div>' for i, t in enumerate(items, 1))

def how(theme, kicker, title, body):
    return g(theme, "2 / 3", head(title, top=150, size=96) +
             f'<div class="abs" style="left:72px;right:72px;top:470px">{body}</div>', "Swipe →")

H = {  # slide 2 per post: (theme, kicker, title, body)
 14: ("paper", "The method", "Reply. <em>Then reply again.</em>", steps(["Read draft 1. Don't judge it yet.", "Reply: “Here's what's off. Fix it.”", "Repeat once more. Most stop at 1."])),
 22: ("ink", "Steal the after", "The prompt <em>that sounds like you.</em>",
      '<div class="card" style="padding:40px 44px;border:5px solid #D9BE74"><div style="font:500 38px/1.5 Lexend;color:#1A1816">Write this month\'s newsletter for <b style="color:#A0466F">[audience]</b>. Goal: get replies about <b style="color:#A0466F">[offer]</b>. Tone: warm, direct, no hype. Here\'s last month\'s issue so you know my voice: <b style="color:#A0466F">[paste]</b>. Ask me 3 questions first.</div></div>'),
 6: ("plum", "1 line fixes it", "Add this <em>before your request.</em>", prompt("Ask me 5 questions before you answer.") +
     '<div style="font:500 40px/1.4 Lexend;color:#FBF8F2;margin-top:40px">Answer them. Claude stops guessing and drafts from what you need.</div>'),
 26: ("paper", "What we built", "4 weeks. <em>Step by step.</em>", steps(["Mapped the full client journey", "Named the leak points", "Built the follow-up", "It runs on its own: ~6 hrs a week back"], 42)),
 16: ("ink", "The habit", "1 habit <em>beats 20 tools.</em>",
      '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:14px">' + "".join('<div style="aspect-ratio:1;border-radius:16px;background:#D9BE74;color:#1A1816;display:flex;align-items:center;justify-content:center;font:700 40px Lexend">✓</div>' for _ in range(14)) + '</div>'
      '<div style="font:500 42px/1.4 Lexend;color:#F8F4ED;margin-top:44px">Same time every day. 1 small task. 2 weeks and it\'s second nature.</div>'),
 18: ("deep", "All 7", "Claude drafts. <em>You decide these.</em>",
      "".join(f'<div style="font:500 44px Lexend;color:#38203E;padding:10px 0"><span class="s" style="color:#A0466F;font-size:54px">✕</span>&nbsp; {t}</div>' for t in ["Final legal wording", "Tax decisions", "Medical advice", "Firing someone", "Anything you won't proofread", "Replacing your judgment", "Sending without reading"])),
 21: ("rose", "What they have", "Not code. <em>Deep business knowledge.</em>",
      card("My clients: a business coach, an online seller, a clinical researcher, a boutique studio owner, an independent consultant.", 42) +
      '<div class="s" style="font-size:60px;color:#54295A;margin-top:30px">Claude organizes <em>what you already know.</em></div>'),
 25: ("rose", "This week's assignment", "3 steps. <em>1 starting point.</em>", steps(["Save anything you need", "Pick the 1 AI you use most", "Start there every time"])),
 12: ("plum", "The real reason", "Learn this for <em>the 5 hours,</em> not the tool.",
      card("One founder I worked with got roughly 6 hours a week back once her follow-ups ran on their own.", 42) +
      '<div style="font:500 40px/1.4 Lexend;color:#FBF8F2;margin-top:30px">Rest. Sell. Create. Be home for dinner. You pick.</div>'),
 28: ("deep", "The 4 parts", "Your 1-page <em>Claude setup.</em>", steps(["Your business note", "Your 3 most-used prompts", "2 examples of your voice", "A “never do” list"])),
 23: ("paper", "The experiment", "Run it <em>this week.</em>", steps(["Pick 1 task", "Try it with Claude", "Notice what happens"])),
 24: ("plum", "The prompt", "Paste your notes. <em>Send this.</em>", prompt("Here are my notes: [paste]. Give me 3 lists: decisions made, action items with owners, open questions.", 32) +
      '<div style="font:500 36px/1.4 Lexend;color:#EFDEE2;margin-top:36px">Leave out client details you wouldn\'t share. Check your privacy settings first.</div>'),
 27: ("berry", "The plan", "1 · 1 · 1. <em>That's the method.</em>", steps(["1 task you repeat", "1 prompt for it", "1 week to try it, then adjust"], dot="#38203E")),
 30: ("paper", "Do this 1 thing", "Today. <em>Not someday.</em>", steps(["Pick 1 task you repeat weekly", "Write what “great” looks like", "Try it with Claude today"])),
}

H.update({
 1: ("paper", "The setup", "Write it down <em>once.</em>", steps(["Your pricing", "Your voice", "Your clients"]) +
     '<div class="s" style="font-size:54px;color:#54295A;margin-top:30px">That\'s the page <em>Claude reads first.</em></div>'),
 2: ("plum", "The brief", "Brief it like <em>a sharp new hire.</em>", steps(["Who you serve", "What good looks like", "What you'd never say"])),
 3: ("rose", "The test", "Delete it <em>or shrink it.</em>", steps(["Name the task", "Ask: what breaks if I stop?", "Nothing? Delete. Something? Shrink it to a 2-minute review with Claude."], 40)),
 4: ("deep", "The 1 page", "4 things, <em>written once.</em>", steps(["Who you serve", "How you sound", "3 things you'd never say", "1 example of your best work"]) +
     '<div style="font:500 38px Lexend;color:#38203E;margin-top:20px">Put it in a Claude Project\'s instructions.</div>'),
 7: ("rose", "In her words", "Not more effort. <em>A better start.</em>",
     card("“Heidi had the new version back to me for review the same evening, with designs and all.”", 44) +
     '<div style="font:600 32px Lexend;letter-spacing:.14em;color:#A0466F;margin-top:8px">SHANNON, ONLINE SELLER</div>'
     '<div class="s" style="font-size:56px;color:#38203E;margin-top:40px">Start from the last version, <em>not a blank page.</em></div>'),
 8: ("plum", "The voice test", "Feed it <em>your real posts.</em>", steps(["Give Claude 3 of your past posts", "Ask: “What do you notice about how I write?”", "Then: “Draft the next one in that voice.”"], 40)),
 9: ("berry", "Your answer", "Which one <em>is yours?</em>",
     "".join(f'<div class="card" style="padding:26px 34px;margin-bottom:18px;display:flex;gap:28px;align-items:center"><span class="s" style="font-size:80px;color:#A0466F;line-height:.8">{l}</span><span style="font:500 40px Lexend;color:#1A1816">{t}</span></div>' for l, t in (("A", "No idea where to start"), ("B", "Answers sound generic"), ("C", "Don't trust it yet"), ("D", "OK, it's time")))),
 10: ("ink", "The prompt", "Paste your list. <em>Send this.</em>", prompt("Group these by effort and impact. Flag what I could delete, delegate or simplify. Then give me a realistic order for the week.", 32)),
 11: ("ink", "Turn it down", "This month, <em>only this.</em>", steps(["Unfollow 3 accounts that make you feel behind", "Pick 1 task for Claude to take off your plate", "Ignore the rest. You're allowed."], 40)),
 20: ("paper", "Ask this instead", "Get pushback, <em>at 10pm.</em>", prompt("Poke holes in this plan. What am I not seeing? What would a skeptical customer say?")),
 13: ("deep", "The prompt", "Your reply, <em>in your voice.</em>", prompt("Here's a message from a customer: [paste]. Here's how I usually respond: [paste an example]. Draft a reply in my voice, warm and clear, and flag anything I should check before sending.", 28) +
     '<div style="font:500 36px Lexend;color:#38203E;margin-top:30px">Claude drafts. You decide. Always read before you send.</div>'),
 15: ("paper", "The method", "1 idea. <em>A week of posts.</em>", prompt("Here's 1 idea: [paste it]. Give me 3 angles, 3 hooks per angle, and the best format for each.") +
     '<div style="font:500 36px Lexend;color:#38203E;margin-top:30px">Pick your favorites. Rewrite in your voice. Schedule.</div>'),
})

def cta_community(theme):
    return g(theme, "3 / 3", head("Don't figure this out <em>alone.</em>", top=150, size=104) + """
<div class="abs card" style="left:72px;right:72px;top:560px;padding:50px 54px">
 <div style="font:600 32px Lexend;letter-spacing:.16em;color:#A0466F">FREE COMMUNITY</div>
 <div class="s" style="font-size:56px;color:#38203E;margin-top:14px">heidionclaude.com/community</div>
 <div style="font:400 38px/1.4 Lexend;color:#5A5048;margin-top:20px">Post what you're stuck on. I answer there.</div></div>
<div class="abs" style="left:72px;right:72px;top:1000px;font:500 38px Lexend;color:var(--ink)">On Instagram or Facebook? Comment <b style="color:var(--acc)">SUBTRACT</b> for the link.</div>""", "Join free")

def cta_1on1(theme):
    return g(theme, "3 / 3", head("Want it built <em>with you?</em>", top=150, size=110) + """
<div class="abs card" style="left:72px;right:72px;top:560px;padding:50px 54px">
 <div style="font:600 32px Lexend;letter-spacing:.16em;color:#A0466F">1:1 WORKING SESSION</div>
 <div class="s" style="font-size:66px;color:#38203E;margin-top:14px">heidionclaude.com/1:1</div>
 <div style="font:400 38px/1.4 Lexend;color:#5A5048;margin-top:20px">We set up your first system together, on your business.</div></div>""", "Book a session")

if __name__ == "__main__":
    out = HERE / "html"; out.mkdir(exist_ok=True)
    cta_themes = ["plum", "ink", "berry"]
    for i, n in enumerate(POSTS + LATER):
        t, k, title, body = H[n]
        third = cta_1on1("ink") if n in ONE_ON_ONE else cta_community(cta_themes[i % 3])
        for j, doc in enumerate((cover(n), how(t, k, title, body), third), 1):
            assert "—" not in doc and "–" not in doc, n
            (out / f"c3-{n:02d}-{j}.html").write_text(doc)
    print("wrote", len(POSTS + LATER) * 3)

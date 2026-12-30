"""Reply-template Skool posts: a winner post (day 1) and an "other 4" post (day 2).
Run: python3 reply_templates.py  -> writes reply-templates.md with every winner version."""
T = [
 dict(key="cost", name="price question", vote='Answering "how much does it cost?"', head='"How much does it cost?"',
  tpl="Thanks for asking! [Offer] is [price]. It includes [2 to 3 results they get]. Most people start with [entry option]. Want the link, or a quick 15-minute call to see if it fits?",
  short="[Offer] is [price]. Want the link?",
  why="The price comes first, so they don't feel a pitch coming. Ending on a 2-choice question makes replying easier than leaving.",
  skip='"DM me for pricing" or "it depends" with no number.'),
 dict(key="quiet", name="gone-quiet follow-up", vote="Following up when they go quiet", head="Following up when they go quiet",
  tpl="Hi [name], checking in on [what you sent] from [day]. No pressure either way. Should I keep this open for you, or close it out for now?",
  short="Hi [name], still want [thing], or should I close it out?",
  why="Giving them an easy no makes a reply easier than ignoring you. Naming what you sent saves them from scrolling back.",
  skip='A bare "Just checking in!" Send it 3 to 5 days after, and stop after 2 follow-ups.'),
 dict(key="complaint", name="complaint", vote="Delays, refunds and complaints", head="Delays, refunds and complaints",
  tpl="Hi [name], thank you for telling me, and I'm sorry about [what happened]. Here's what I'll do: [fix] by [date]. I'll update you by [when].",
  short="Sorry about [what happened]. I'll [fix] by [date].",
  why="One fix with a date calms things faster than a long explanation.",
  skip="Explaining why it happened before you offer the fix. Check your refund policy before you promise anything, and keep a copy of the thread."),
 dict(key="booking", name="reschedule", vote="Booking and rescheduling", head="Booking and rescheduling",
  tpl="No problem! Pick a new time that works for you here: [link]. Once you've booked, I'll release your [date] spot.",
  short="No problem! New time here: [link]",
  why='One link, one step. "What times work for you?" starts a 5-message thread.',
  skip="Offering times one by one. Add your notice rule if you have one: reschedules need [24 hours] notice."),
 dict(key="links", name="resend-the-link", vote="Resending links and info", head="Resending links and info",
  tpl="Here it is again: [link]. To find it next time: [where it lives, like the welcome email].",
  short="Here you go: [link]",
  why="It answers now and stops the next ask.",
  skip="Resending the same link every week. If you do, it belongs in your welcome email or a pinned post, not your replies."),
]
VOICE = 'Make it yours: paste it into Claude with "Rewrite this in my voice. Here\'s how I write: [paste an example]. Keep it under 60 words."'

def winner_post(w):
    title = f"You picked it: the {w['name']} reply"
    body = f"""{w['vote']} won the vote. Here's the template.

Copy this:
{w['tpl']}

Short version for DMs:
{w['short']}

Why it works: {w['why']}
Skip this: {w['skip']}

{VOICE}

Save it as a text shortcut or a file in your Claude Project. Tomorrow: templates for the other 4.

Reply SAVED when it's in."""
    return title, body

def others_post(w):
    parts = [f"Yesterday was the {w['name']} reply. Here are the other 4, ready to copy."]
    for t in T:
        if t is w: continue
        parts.append(f"{t['head']}\n{t['tpl']}\nWhy it works: {t['why']}\nSkip this: {t['skip']}")
    parts.append(VOICE.replace("paste it", "paste any of these"))
    parts.append("Which one saves you the most time?")
    return "The other 4 reply templates", "\n\n".join(parts)

if __name__ == "__main__":
    out = ["# Reply-template posts\n\nDay 1 (Wed Jan 20): the winner. Day 2 (Thu Jan 21): the other 4. One version per possible winner.\n"]
    for w in T:
        t1, b1 = winner_post(w); t2, b2 = others_post(w)
        out.append(f"\n## If {w['vote']} wins\n\n### Day 1: {t1}\n\n{b1}\n\n### Day 2: {t2}\n\n{b2}\n")
    open("reply-templates.md", "w").write("\n".join(out))

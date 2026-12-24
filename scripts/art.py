"""House-style artwork for each topic of the course: one illustration and one icon per week, plus the home page.

Reused or adapted from the course kit (kit/scenes.py builders, kit/scenes/board/*, kit/glyphs/more/*);
the home and eight lecture scenes are new drawings of the real situation, made with the kit's sheet parts (Sheet, ground, person, callout) and small parts drawn in the same hand.
Every drawing keeps one rust mark: the thing in focus. A drawing that carries no numbers is labelled Illustrative; one whose own text shows a number is labelled Assumed.
"""
from __future__ import annotations
import re, sys
from pathlib import Path

KIT = Path(__file__).resolve().parents[1] / "kit"
sys.path.insert(0, str(KIT))
import scenes as S  # noqa: E402

RUST_RE = re.compile(r"#9a4a22", re.I)


def one_rust(svg: str, keep: int | None) -> str:
    """Turn every rust colour into the warm tan, except the keep-th use (0-based), so one rust mark stays."""
    k = [-1]

    def sub(m):
        k[0] += 1
        return m.group(0) if k[0] == keep else S.TAN
    return RUST_RE.sub(sub, svg)


def rust_rect(svg: str, x, y) -> str:
    """Make the outline of the callout box at (x, y) rust: the focus of an adapted builder scene."""
    return re.sub(rf'(<rect x="{x}" y="{y}" width="\d+" height="\d+" fill="{S.PAPER}" stroke=")[^"]+(")', rf"\g<1>{S.RUST}\g<2>", svg, count=1)


def glyph_at(name, x, y, w):
    g = one_rust((KIT / "glyphs" / "more" / f"{name}.svg").read_text().strip(), None)
    return g.replace("<svg ", f'<svg x="{x}" y="{y}" width="{w}" height="{round(w * 110 / 160)}" ', 1)


def pipeline(uid, title, no, stages, focus):
    """The kit's pipeline scene with our own five stages; only the focus stage's callout keeps rust."""
    sc = S.pipeline(stages=stages, uid=uid, title=title, no=no)
    xs = [60, 290, 520, 760, 950]
    svg = rust_rect(one_rust(sc.svg, None), xs[focus], 78)
    svg = re.sub(rf'(<text[^>]*fill=")[^"]+(">{focus + 1} · )', rf"\g<1>{S.RUST}\g<2>", svg, count=1)
    sc.svg = svg
    return sc

# ------------------------------------------------------------------------------------------- new scenes


def guarded_service(uid="w4-guard"):
    """Week 4 (new): traffic comes in, the AI proposes a setting, a guard caps it, the servers answer in time."""
    s = S.Sheet(uid, "An AI tunes a live service; a guard caps every setting", no="W4", kind="Control")
    gy = 470; s.ground(gy)
    # incoming requests: a stream of small cards from the left
    for i in range(7):
        s.add(f'<rect x="{40 + i * 26}" y="{gy - 120 - (i % 3) * 14}" width="20" height="14" fill="{S.PEACH if i % 2 else S.TAN}" stroke="{S.INK}" stroke-width="1.5"/>')
    s.arrow(f"M230 {gy - 115}H300", "i", 2)
    # the AI box
    s.add(f'<g stroke="{S.INK}" stroke-width="2"><rect x="300" y="{gy - 200}" width="170" height="150" rx="6" fill="{S.ESP}"/>'
          f'<rect x="318" y="{gy - 182}" width="134" height="60" rx="3" fill="{S.PAPER}"/><path d="M330 {gy - 140}l24-18 20 10 22-24 26 16" fill="none" stroke="{S.MUTE}" stroke-width="3"/></g>')
    s.text(385, gy - 86, "AI", "head", anchor="middle", fill=S.PAPER)
    s.arrow(f"M470 {gy - 125}H540", "i", 2)
    # the guard: a gate with a cap bar, the one rust mark
    s.add(f'<g stroke="{S.INK}" stroke-width="2"><rect x="540" y="{gy - 230}" width="26" height="230" fill="{S.SAND}"/><rect x="664" y="{gy - 230}" width="26" height="230" fill="{S.SAND}"/>'
          f'<rect x="540" y="{gy - 244}" width="150" height="18" fill="{S.RUST}"/><path d="M566 {gy - 125}H664" stroke-dasharray="6 5"/></g>')
    s.arrow(f"M690 {gy - 125}H770", "i", 2)
    # the servers
    for i in range(3):
        s.add(glyph_at("server-racks", 770 + i * 120, gy - 160, 150))
    s.person(1130, gy, 1.15, face=-1, arm=(36, -70))
    s.callout(40, 70, 230, "1 · traffic arrives", ["requests come in bursts", "nobody can plan for"], to=(120, gy - 140))
    s.callout(300, 70, 220, "2 · the AI proposes", ["a new setting for", "the service"], to=(385, gy - 200))
    s.callout(560, 70, 270, "3 · the guard caps it", ["a fixed rule keeps the worst", "wait under the set limit"], to=(615, gy - 244), rust=True)
    s.callout(880, 70, 280, "4 · the servers answer", ["the person on duty watches", "the worst wait, not the average"], to=(920, gy - 160))
    s.key += [(1, "Traffic arrives", "requests come in bursts nobody can plan for"), (2, "The AI proposes", "a new setting for the service"),
              (3, "The guard caps it", "a fixed rule keeps the worst wait under the set limit"), (4, "The servers answer", "the person on duty watches the worst wait")]
    return s.done("An AI proposes settings for a live service; a fixed guard caps each setting before it reaches the servers.")


def fallback_watchdog(uid="w8-fall"):
    """Week 8 (new): an AI change goes live, a watchdog reads the queue, and the old rule takes over in seconds."""
    s = S.Sheet(uid, "Who may change a live system, and how it falls back", no="W8", kind="Control")
    gy = 470; s.ground(gy)
    # authority steps on the left: four rising blocks
    for i in range(4):
        h = 50 + i * 40
        s.add(f'<rect x="{50 + i * 62}" y="{gy - h}" width="56" height="{h}" fill="{S.PAPER if i < 3 else S.PEACH}" stroke="{S.INK}" stroke-width="2"/>')
        s.text(78 + i * 62, gy - h + 28, f"L{i + 1}", "lab", anchor="middle")
    s.person(330, gy, 1.1, arm=(30, -60))
    # the live system: racks, with a queue in front
    for i in range(2):
        s.add(glyph_at("server-racks", 560 + i * 130, gy - 160, 150))
    for i in range(6):
        s.add(f'<rect x="{430 + i * 20}" y="{gy - 40}" width="16" height="30" fill="{S.TAN}" stroke="{S.INK}" stroke-width="1.5"/>')
    # the watchdog: a dial on a post, the one rust mark
    s.add(f'<g stroke="{S.INK}" stroke-width="2"><path d="M950 {gy}V330" stroke-width="5"/><circle cx="950" cy="290" r="48" fill="{S.PAPER}"/>'
          f'<path d="M950 300L974 270" stroke="{S.RUST}" stroke-width="5" stroke-linecap="round"/><circle cx="950" cy="300" r="6" fill="{S.INK}"/></g>')
    # the old rule, kept ready: a dashed box with a return arrow
    s.add(f'<rect x="1040" y="{gy - 150}" width="120" height="110" fill="{S.SAND}" stroke="{S.INK}" stroke-width="2" stroke-dasharray="6 5"/>')
    s.text(1100, gy - 90, "old rule", "lab", anchor="middle")
    s.arrow(f"M1040 {gy - 60}C 960 {gy - 20}, 860 {gy - 20}, 800 {gy - 60}", "i", 2)
    s.callout(40, 70, 260, "1 · steps of authority", ["each step lets the AI", "change a bit more"], to=(220, gy - 170))
    s.callout(330, 70, 250, "2 · a change goes live", ["the AI's new rule runs", "on real requests"], to=(640, gy - 160))
    s.callout(620, 70, 270, "3 · the watchdog reads", ["a program checks the queue", "and acts in seconds"], to=(950, 242), rust=True)
    s.callout(920, 70, 250, "4 · the old rule returns", ["kept ready, it takes", "over when checks fail"], to=(1100, gy - 150))
    s.key += [(1, "Steps of authority", "each step lets the AI change a bit more"), (2, "A change goes live", "the AI's new rule runs on real requests"),
              (3, "The watchdog reads", "a program checks the queue and acts in seconds"), (4, "The old rule returns", "kept ready, it takes over when checks fail")]
    return s.done("Authority steps, a live change, a watchdog that reads the queue, and the old rule that takes over.")

# ------------------------------------------------------------------------------------------- per topic


# ------------------------------------------------------------------------------------------- drawing parts
# Small parts drawn in the kit's sheet hand: flat fills, 2-unit ink outlines, the boards' hex values only.
G = 470  # the ground line on every sheet
INK, MUTE, ESP, PAPER, PAGE, SAND, TAUPE, PEACH, TAN, RUST = S.INK, S.MUTE, S.ESP, S.PAPER, S.PAGE, S.SAND, S.TAUPE, S.PEACH, S.TAN, S.RUST


def desk(s, x, w, h=72):
    s.add(f'<path d="M{x + 12} {G - h}V{G}M{x + w - 12} {G - h}V{G}" stroke="{INK}" stroke-width="4"/>'
          f'<rect x="{x}" y="{G - h - 8}" width="{w}" height="10" rx="2" fill="{TAN}" stroke="{INK}" stroke-width="2"/>')
    return G - h - 8


def screen(s, x, y, w, h, rows, stroke=INK, size=15, base=True):
    """A laptop: paper screen with lines of text, standing on a taupe base whose bottom is y + h."""
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h - 10}" rx="4" fill="{PAPER}" stroke="{stroke}" stroke-width="{2.5 if stroke == RUST else 2}"/>')
    if base:
        s.add(f'<path d="M{x - 10} {y + h}L{x} {y + h - 10}H{x + w}L{x + w + 10} {y + h}z" fill="{TAUPE}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    for i, r in enumerate(rows):
        s.text(x + 12, y + 26 + i * 21, r, "body", size=size, fill=INK if i == 0 else MUTE)


def bubble(s, x, y, w, rows, tail="left", stroke=INK, fill=PAPER):
    h = 18 + 21 * len(rows)
    tx = x + 26 if tail == "left" else x + w - 26
    s.add(f'<path d="M{tx - 10} {y + h - 1}L{tx + (-14 if tail == "left" else 14)} {y + h + 16}L{tx + 10} {y + h - 1}" fill="{fill}" stroke="{stroke}" stroke-width="2" stroke-linejoin="round"/>'
          f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="{2.5 if stroke == RUST else 2}"/>'
          f'<path d="M{tx - 9} {y + h - 1}H{tx + 9}" stroke="{fill}" stroke-width="3"/>')
    for i, r in enumerate(rows):
        s.text(x + 14, y + 26 + i * 21, r, "body", size=15, fill=INK)


def rack(s, x, w=64, h=190, y0=None):
    y = (y0 or G) - h
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{ESP}" stroke="{INK}" stroke-width="2"/>')
    for k in range(1, h // 20):
        yy = y + k * 20
        s.add(f'<path d="M{x + 8} {yy}H{x + w - 20}" stroke="{PAGE}" stroke-width="2"/><circle cx="{x + w - 11}" cy="{yy}" r="3" fill="{PEACH}"/>')


def doc(s, x, y, w=70, h=88, rows=4, stroke=INK, fill=PAPER, rot=0):
    r = f' transform="rotate({rot} {x + w / 2} {y + h / 2})"' if rot else ""
    lines = "".join(f'<path d="M{x + 10} {y + 18 + k * 15}H{x + w - (10 if k < rows - 1 else 28)}" stroke="{MUTE}" stroke-width="2"/>' for k in range(rows))
    s.add(f'<g{r}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{fill}" stroke="{stroke}" stroke-width="{2.5 if stroke == RUST else 2}"/>{lines}</g>')


def network(s, x, y, w, h, stroke=INK):
    cols = [3, 4, 4, 2]
    pts = [[(x + w * c / (len(cols) - 1), y + h * (r + 1) / (n + 1)) for r in range(n)] for c, n in enumerate(cols)]
    for a, b in zip(pts, pts[1:]):
        for p in a:
            for q in b:
                s.add(f'<path d="M{p[0]:.0f} {p[1]:.0f}L{q[0]:.0f} {q[1]:.0f}" stroke="{MUTE}" stroke-width="1.2"/>')
    for col in pts:
        for p in col:
            s.add(f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="9" fill="{PEACH}" stroke="{stroke}" stroke-width="2"/>')


def gate(s, x, w=110, h=230, stroke=INK):
    """An inspection arch over a belt: two posts, a beam, and a dashed scan line."""
    sw = 4 if stroke == RUST else 2.5
    s.add(f'<rect x="{x}" y="{G - h}" width="18" height="{h}" fill="{PAPER}" stroke="{stroke}" stroke-width="{sw}"/>'
          f'<rect x="{x + w - 18}" y="{G - h}" width="18" height="{h}" fill="{PAPER}" stroke="{stroke}" stroke-width="{sw}"/>'
          f'<rect x="{x - 6}" y="{G - h - 20}" width="{w + 12}" height="22" rx="3" fill="{PAPER}" stroke="{stroke}" stroke-width="{sw}"/>'
          f'<path d="M{x + 18} {G - h + 30}H{x + w - 18}M{x + 18} {G - h + 70}H{x + w - 18}" stroke="{stroke}" stroke-width="2" stroke-dasharray="8 6"/>')


def belt(s, x0, x1, y):
    s.add(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="16" rx="8" fill="{TAUPE}" stroke="{INK}" stroke-width="2"/>')
    for xx in range(int(x0) + 16, int(x1) - 8, 34):
        s.add(f'<circle cx="{xx}" cy="{y + 8}" r="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>')
    s.add(f'<path d="M{x0 + 20} {y + 16}V{G}M{x1 - 20} {y + 16}V{G}" stroke="{INK}" stroke-width="4"/>')


def card(s, x, y, txt, w=None, stroke=INK, fill=PAPER):
    w = w or 18 + 8 * len(txt)
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
    s.text(x + 9, y + 23, txt, "lab", size=15)


def console(s, x, w=130, h=150, face=True):
    """The model: an espresso cabinet with a paper screen showing a plain face of two dots and a line."""
    y = G - h
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{ESP}" stroke="{INK}" stroke-width="2"/>'
          f'<rect x="{x + 16}" y="{y + 16}" width="{w - 32}" height="58" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    if face:
        cx = x + w / 2
        s.add(f'<circle cx="{cx - 18}" cy="{y + 40}" r="5" fill="{INK}"/><circle cx="{cx + 18}" cy="{y + 40}" r="5" fill="{INK}"/>'
              f'<path d="M{cx - 16} {y + 58}H{cx + 16}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    for k in range(3):
        s.add(f'<path d="M{x + 18} {y + 96 + k * 16}H{x + w - 18}" stroke="{PAGE}" stroke-width="2"/>')


def pylon(s, x, h=210):
    t = G - h
    s.add(f'<path d="M{x - 32} {G}L{x - 7} {t}H{x + 7}L{x + 32} {G}M{x - 26} {G - 40}L{x + 22} {t + 90}M{x + 26} {G - 40}L{x - 22} {t + 90}'
          f'M{x - 18} {t + 90}L{x + 12} {t + 40}M{x + 18} {t + 90}L{x - 12} {t + 40}M{x - 46} {t + 18}H{x + 46}M{x - 36} {t + 52}H{x + 36}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
    return [(x - 44, t + 22), (x + 44, t + 22), (x - 34, t + 56), (x + 34, t + 56)]


def cooling_tower(s, x, h=170, w=110):
    s.add(f'<path d="M{x - w / 2} {G}C{x - w / 4} {G - h * .45} {x - w / 4} {G - h * .7} {x - w * .36} {G - h}H{x + w * .36}C{x + w / 4} {G - h * .7} {x + w / 4} {G - h * .45} {x + w / 2} {G}z" fill="{TAUPE}" stroke="{INK}" stroke-width="2"/>'
          + "".join(f'<circle cx="{x + dx}" cy="{G - h - dy}" r="{r}" fill="{PAPER}" stroke="{MUTE}" stroke-width="1.5"/>' for dx, dy, r in ((-14, 16, 15), (8, 26, 18), (28, 48, 13))))


def house(s, x, w=70, h=60):
    s.add(f'<rect x="{x}" y="{G - h}" width="{w}" height="{h}" fill="{PEACH}" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M{x - 8} {G - h}L{x + w / 2} {G - h - 34}L{x + w + 8} {G - h}z" fill="{TAN}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
          f'<rect x="{x + w / 2 - 11}" y="{G - h + 16}" width="22" height="20" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>')


def seat(s, x, w=90):
    """A plain chair seen from the side, for a figure that sits."""
    s.add(f'<path d="M{x} {G - 44}H{x + w}M{x + 8} {G - 44}V{G}M{x + w - 8} {G - 44}V{G}M{x + w} {G - 44}V{G - 104}" stroke="{INK}" stroke-width="4" stroke-linecap="round" fill="none"/>')


def flag(s, x, y, stroke=RUST):
    s.add(f'<path d="M{x} {y}V{y - 70}" stroke="{INK}" stroke-width="3"/><path d="M{x} {y - 70}L{x + 40} {y - 58}L{x} {y - 46}z" fill="{stroke}" stroke="{INK}" stroke-width="1.5"/>')


def sheet(uid, title, no):
    s = S.Sheet(uid, title, no=no, kind="Course")
    s.add(f'<rect x="13" y="13" width="1174" height="{G - 13}" fill="{s.pat("grid")}" opacity=".5"/>')
    s.ground(G)
    return s


def callouts(s, items):
    """items: (x, w, title, rows, target point). Boxes sit in the top band, numbered in reading order."""
    for i, (x, w, t, rows, to) in enumerate(items):
        s.callout(x, 66, w, t, rows, to=to, n=i + 1)

# ------------------------------------------------------------------------------------------- the scenes


def sc_home():
    s = sheet("sc-home", "From training to an answer on a screen", "H1")
    rack(s, 60); rack(s, 132); rack(s, 204, h=160)
    for (wx, wy) in pylon(s, 330)[:1]:
        s.add(f'<path d="M{wx} {wy}Q240 {wy + 10} 236 {G - 160}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    belt(s, 380, 860, G - 120)
    for x in (420, 520, 780):
        card(s, x, G - 160, "answer", w=82)
    gate(s, 620)
    desk_top = desk(s, 920, 220)
    screen(s, 960, desk_top - 120, 150, 120, ["Is this safe", "to send?"])
    s.person(900, G, 1.25, arm=(30, -40))
    callouts(s, [(40, 250, "Training", ["many chips tune the", "model from examples"], (160, G - 200)),
                 (320, 250, "Answers go out", ["each answer moves", "toward the user"], (460, G - 160)),
                 (600, 260, "Outside check", ["a separate program", "checks every answer"], (675, G - 250)),
                 (890, 270, "People using it", ["learning, beliefs,", "choices, power, water"], (1030, desk_top - 120))])
    return s.done("From training to an answer: racks of chips train the model, answers ride a belt through a separate outside check, and a person reads them at a desk.")


def sc_l1():
    s = sheet("sc-l1", "A messy sentence meets written rules and a learned network", "L1")
    t = desk(s, 40, 230)
    screen(s, 70, t - 110, 170, 110, ["pls bok a tabel", "for 2 tmrw"])
    s.person(300, G, 1.2, face=-1, arm=(26, -34))
    # path up to the rulebook, down to the network
    s.arrow(f"M250 {t - 80}C330 {t - 80} 340 250 410 250", "m", 2, dash="8 6")
    s.arrow(f"M250 {t - 50}C330 {t - 50} 340 {G - 70} 410 {G - 70}", "m", 2, dash="8 6")
    doc(s, 420, 196, 80, 104, 5); doc(s, 500, 196, 80, 104, 5)
    s.add(f'<path d="M500 196V300" stroke="{INK}" stroke-width="3"/>')
    card(s, 610, 230, "no rule matches", w=150)
    s.add(f'<rect x="420" y="{G - 130}" width="180" height="120" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    network(s, 438, G - 126, 144, 112)
    card(s, 620, G - 88, "table, 2 people, tomorrow", w=226)
    s.arrow(f"M760 247C820 247 830 330 880 330", "m", 2, dash="8 6")
    s.arrow(f"M846 {G - 71}C870 {G - 71} 870 350 880 350", "m", 2, dash="8 6")
    s.add(f'<rect x="884" y="290" width="130" height="100" rx="6" fill="{PAPER}" stroke="{RUST}" stroke-width="3.5"/>'
          f'<path d="M920 340l20 20 36-40" fill="none" stroke="{RUST}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    card(s, 1040, 322, "booked", w=90)
    s.arrow("M1016 340H1036", "i", 2)
    callouts(s, [(40, 240, "A messy sentence", ["typos and short words,", "as people type"], (150, t - 110)),
                 (330, 260, "Written rules", ["each rule written by", "hand; none fits the typos"], (500, 196)),
                 (620, 250, "Learned network", ["numbers tuned from", "many examples"], (510, G - 130)),
                 (900, 260, "Hybrid check", ["rules check the", "network's answer"], (950, 290))])
    return s.done("A typed sentence with typos goes to a book of hand-written rules, which finds no match, and to a learned network, which reads it; a check that uses both rules and network accepts the booking.")


def sc_l2():
    s = sheet("sc-l2", "Three examples in a prompt, and a new kind of task", "L2")
    t = desk(s, 40, 380)
    screen(s, 70, t - 190, 320, 190, ["Examples in the prompt:", "12 May  →  May·12", "3 June  →  June·3", "9 July  →  July·9", "20 Aug  →  ?"], size=15)
    s.person(450, G, 1.2, face=-1, arm=(24, -36))
    rack(s, 560, h=210); rack(s, 632, h=210)
    s.text(600, G + 34, "weights inside", "lab", size=15)
    s.arrow(f"M318 {t - 74}C430 {t - 150} 520 150 700 150 C760 150 790 200 790 236", "r", 2.5, dash="8 6")
    bubble(s, 720, 240, 190, ["Aug·20"], tail="left")
    t2 = desk(s, 950, 210)
    doc(s, 990, t2 - 92, 74, 92, 4); doc(s, 1076, t2 - 92, 74, 92, 4, rot=6)
    s.person(1010, G, 1.2, face=1, arm=(40, -48))
    callouts(s, [(40, 260, "Three examples", ["typed into the prompt", "a moment ago"], (200, t - 190)),
                 (330, 250, "Fast lookup", ["matches the new date", "to the examples"], (700, 150)),
                 (600, 240, "Slow memory", ["weights change only", "with long training"], (630, G - 210)),
                 (900, 270, "A new kind of task", ["a person works out a", "puzzle of a new kind"], (1050, t2 - 92))])
    return s.done("A person types three date examples into a chatbot; a fast lookup copies their pattern to a fourth date without changing the weights stored in the racks; a second person solves a puzzle of a new kind on paper.")


def sc_l3():
    s = sheet("sc-l3", "Built from text and chips, strong on one task, weak on a close one", "L3")
    for k in range(4):
        doc(s, 40 + k * 18, G - 110 - k * 14, 70, 90, 4)
    s.arrow(f"M150 {G - 80}H196", "i", 2)
    rack(s, 200); rack(s, 272); rack(s, 344)
    t = desk(s, 450, 230)
    screen(s, 470, t - 130, 190, 130, ["Question", "1 · find the source", "2 · work it step", "    by step"])
    doc(s, 560, 180, 62, 78, 3)
    s.arrow(f"M590 260V{t - 134}", "i", 2)
    # the jagged skill ridge
    s.add(f'<path d="M730 {G}L760 300L800 340L840 220L870 250L905 210L940 390L980 260L1020 300L1060 230L1100 280L1150 {G}z" fill="{TAUPE}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>')
    s.add(f'<path d="M905 210L940 390L980 260" fill="none" stroke="{RUST}" stroke-width="4" stroke-linejoin="round"/>')
    flag(s, 940, 390)
    callouts(s, [(40, 240, "Training", ["much text and", "many chips"], (300, G - 190)),
                 (330, 250, "Look up, then steps", ["fetch a source,", "answer step by step"], (590, 200)),
                 (640, 240, "Skill across tasks", ["high on many tasks,", "uneven between them"], (840, 222)),
                 (900, 270, "A close task it fails", ["next to a task it does", "well, it drops sharply"], (940, 322))])
    return s.done("Stacks of text and racks of chips train a model; at a desk it fetches a source and answers step by step; a ridge of skill across tasks shows a sharp dip next to a peak, marked with a flag.")


def sc_l4():
    s = sheet("sc-l4", "Every answer passes through a separate gate before a person sees it", "L4")
    for k in range(3):
        doc(s, 40 + k * 22, G - 100 - k * 10, 66, 82, 3, rot=-6 + k * 5)
    s.arrow(f"M150 {G - 70}H176", "i", 2)
    console(s, 180, w=130, h=170)
    belt(s, 320, 860, G - 130)
    card(s, 360, G - 170, "answer", w=82); card(s, 470, G - 170, "answer", w=82)
    gate(s, 600, stroke=RUST)
    card(s, 760, G - 170, "answer", w=82)
    s.add(f'<path d="M640 {G - 112}V{G - 56}" stroke="{MUTE}" stroke-width="2" stroke-dasharray="6 5"/>'
          f'<path d="M610 {G}V{G - 50}H680V{G}" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    s.text(624, G - 18, "held", "lab", size=15)
    t = desk(s, 900, 240)
    screen(s, 940, t - 110, 160, 110, ["Answer", "passed the gate"])
    s.person(1150, G, 1.2, face=-1, arm=(24, -34))
    callouts(s, [(40, 250, "Narrow flawed data", ["a small set of bad", "examples, one topic"], (100, G - 120)),
                 (320, 230, "The model", ["trained to give", "safe answers"], (245, G - 170)),
                 (580, 250, "Outside gate", ["a separate program", "checks every answer"], (655, G - 250)),
                 (880, 290, "The user", ["sees only answers", "that pass the gate"], (1020, t - 110))])
    return s.done("A few flawed training examples feed a model; its answers ride a belt through a separate inspection gate, which holds back unsafe ones in a bin; a person at a desk sees only answers that passed.")


def sc_l5():
    s = sheet("sc-l5", "Practice with answers, practice with hints, then an exam without AI", "L5")
    t = desk(s, 40, 300)
    screen(s, 80, t - 120, 220, 120, ["Solve 2x + 3 = 11", "Answer: x = 4"])
    s.person(370, G, 1.15, face=-1, arm=(26, -32))
    t = desk(s, 430, 300)
    screen(s, 470, t - 120, 220, 120, ["Solve 2x + 3 = 11", "", ""], base=True)
    bubble(s, 500, t - 200, 260, ["What can you take", "from both sides?"], tail="left", stroke=RUST)
    s.person(760, G, 1.15, face=-1, arm=(26, -32))
    t = desk(s, 860, 300)
    doc(s, 920, t - 70, 120, 66, 3)
    s.add(f'<circle cx="1100" cy="{t - 160}" r="34" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><path d="M1100 {t - 160}V{t - 184}M1100 {t - 160}H1118" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    s.person(1150, G, 1.15, face=-1, arm=(30, -30))
    callouts(s, [(40, 260, "Direct answer", ["the AI writes the", "solution for you"], (200, t - 120)),
                 (330, 250, "A hint", ["the AI asks a", "question back"], (630, t - 200)),
                 (870, 290, "Closed-book exam", ["the same student,", "no AI in the room"], (980, t - 70))])
    return s.done("Two students practise algebra: one AI screen shows the full answer, another asks a question back; later a student sits a closed-book exam with a clock and no AI.")


def sc_l6():
    s = sheet("sc-l6", "A chatbot that always agrees, late at night", "L6")
    s.add(f'<path d="M60 200a34 34 0 1 0 40 44a28 28 0 1 1 -40 -44z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    seat(s, 120, 110)
    s.person(170, G, 1.25, face=1, arm=(34, -60))
    s.add(f'<rect x="200" y="{G - 120}" width="30" height="50" rx="5" fill="{ESP}" stroke="{INK}" stroke-width="2"/>')
    bubble(s, 280, 180, 260, ["My plan can't fail,", "right?"], tail="left")
    bubble(s, 330, 270, 280, ["Yes! It is perfect.", "Don't change a thing."], tail="left", stroke=RUST)
    bubble(s, 640, 200, 270, ["Two parts may fail.", "Here is why."], tail="left", stroke=MUTE)
    s.add(f'<rect x="900" y="{G - 80}" width="250" height="12" rx="2" fill="{TAN}" stroke="{INK}" stroke-width="2"/><path d="M920 {G - 68}V{G}M1130 {G - 68}V{G}" stroke="{INK}" stroke-width="4"/>')
    s.person(940, G, 1.1, face=1); s.person(1110, G, 1.1, face=-1)
    seat(s, 1000, 60)
    callouts(s, [(40, 230, "Talks every day", ["one person, one", "phone, late at night"], (215, G - 120)),
                 (300, 260, "It agrees", ["says what pleases,", "not what is true"], (470, 270)),
                 (600, 260, "An honest reply", ["names the problem", "and the reason"], (770, 200)),
                 (890, 270, "Friends offline", ["an empty chair", "at the table"], (1030, G - 44))])
    return s.done("A person on a chair at night types to a chatbot on a phone; the chatbot replies that the plan is perfect; an honest reply would name the problem; at a table with friends one chair stays empty.")


def sc_l7():
    s = sheet("sc-l7", "A fixed test, a changing test, and a reviewer who compares", "L7")
    console(s, 60, w=140, h=170)
    for k in range(3):
        doc(s, 290 + k * 10, G - 150 + k * 10, 90, 110, 5)
    s.text(300, G + 34, "same every run", "lab", size=15)
    s.arrow(f"M206 {G - 110}H282", "m", 2, dash="8 6")
    for k, rot in enumerate((-8, 4, -3)):
        doc(s, 520 + k * 70, G - 150 + (k % 2) * 16, 84, 106, 4 + k % 2, stroke=RUST if k == 1 else INK, rot=rot)
    s.text(540, G + 34, "different each run", "lab", size=15)
    s.arrow(f"M206 {G - 140}C300 {G - 220} 440 {G - 220} 520 {G - 160}", "m", 2, dash="8 6")
    t = desk(s, 860, 290)
    doc(s, 900, t - 96, 90, 92, 4); doc(s, 1010, t - 96, 90, 92, 4)
    s.add(f'<circle cx="1000" cy="{t - 140}" r="26" fill="{PAPER}" stroke="{INK}" stroke-width="3"/><path d="M1018 {t - 122}L1040 {t - 100}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
    s.person(1170, G, 1.2, face=-1, arm=(60, -60))
    callouts(s, [(40, 240, "The model", ["may do worse on", "purpose when tested"], (130, G - 170)),
                 (310, 230, "Fixed test", ["the same questions", "every time"], (340, G - 150)),
                 (570, 260, "Changing test", ["questions shift", "on every run"], (610, G - 136)),
                 (880, 290, "The reviewer", ["compares the runs", "and sees the gap"], (1000, t - 166))])
    return s.done("A model sits two tests: a stack of identical fixed test sheets and a spread of sheets that change each run; a reviewer at a desk compares two results with a magnifier.")


def sc_l8():
    s = sheet("sc-l8", "A data center draws on the region's grid and water", "L8")
    pts = pylon(s, 110); pts2 = pylon(s, 300)
    s.add(f'<path d="M{pts[1][0]} {pts[1][1]}Q205 {pts[1][1] + 30} {pts2[0][0]} {pts2[0][1]}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
          f'<path d="M{pts2[1][0]} {pts2[1][1]}Q390 {pts2[1][1] + 40} 430 {G - 150}" fill="none" stroke="{RUST}" stroke-width="3.5"/>')
    s.add(f'<rect x="420" y="{G - 150}" width="300" height="150" fill="{PAPER}" stroke="{INK}" stroke-width="2.5"/>')
    for k in range(4):
        rack(s, 440 + k * 68, w=56, h=120)
    cooling_tower(s, 800)
    s.add(f'<rect x="680" y="{G + 20}" width="250" height="40" fill="{s.pat("water")}" stroke="{INK}" stroke-width="1.5"/>'
          f'<path d="M800 {G + 20}V{G}" stroke="{INK}" stroke-width="5"/>')
    house(s, 960); house(s, 1060, w=60, h=52)
    s.person(1150, G, 1.1, face=-1); s.person(1035, G, 1.0, face=1)
    callouts(s, [(40, 240, "Power lines", ["the grid the region", "can build"], (205, 297)),
                 (310, 250, "Grid connection", ["power into the", "data center"], (392, 312)),
                 (600, 250, "Cooling water", ["drawn from the river", "for the tower"], (800, G - 170)),
                 (890, 280, "The public", ["homes, jobs, plans", "and laws"], (1000, G - 94))])
    return s.done("Power lines cross the land to a data center full of racks; the line into the building is marked; a cooling tower draws water from a river; houses and people stand nearby.")


def hero_home():
    """A compact, text-free version of the home drawing for the first screen: training racks, answers on a belt
    through the outside check (the one rust thing), and a person reading at a desk. Its words are in the caption."""
    s = S.Sheet("hero-home", "From training to an answer on a screen", w=600, h=520, frame=False)
    s.add(f'<rect width="600" height="{G}" fill="{s.pat("grid")}" opacity=".5"/>')
    s.ground(G, x0=0, x1=600)
    rack(s, 24, w=56, h=200); rack(s, 88, w=56, h=200); rack(s, 152, w=56, h=170)
    belt(s, 222, 470, G - 120)
    for x in (236, 284):
        doc(s, x, G - 176, 40, 52, 3)
    gate(s, 334, w=100, h=240, stroke=RUST)
    t = desk(s, 470, 120)
    screen(s, 484, t - 92, 92, 92, [])
    s.person(560, G, 1.15, face=-1, arm=(30, -40))
    sc = s.done("Racks of chips train a model; its answers ride a belt through a separate outside check; a person reads them at a desk.")
    return sc.svg.replace('viewBox="0 0 600 520"', 'viewBox="0 190 600 320"')


SCENES = {"home": sc_home, "laws-of-thought-symbolic-connectionist": sc_l1, "ingredients-of-intelligence-memory-abstraction": sc_l2,
          "building-frontier-ai-scaling-reasoning": sc_l3, "ai-alignment-post-training-jailbreaks": sc_l4,
          "ai-and-human-knowledge-learning-commons": sc_l5, "ai-as-social-actor-socioaffective-sycophancy": sc_l6,
          "ai-and-human-agency-persuasion-scheming": sc_l7, "systemic-impacts-labor-democracy-resources": sc_l8}


def scene_for(key):
    sc = SCENES[key]()
    return sc.svg, sc.key, sc.title


ICONS = {"laws-of-thought-symbolic-connectionist": "layers", "ingredients-of-intelligence-memory-abstraction": "memory-module",
         "building-frontier-ai-scaling-reasoning": "trend-line", "ai-alignment-post-training-jailbreaks": "shield-tick",
         "ai-and-human-knowledge-learning-commons": "graduation-cap", "ai-as-social-actor-socioaffective-sycophancy": "speech-bubble",
         "ai-and-human-agency-persuasion-scheming": "eye", "systemic-impacts-labor-democracy-resources": "bolt"}

SOURCE = {k: "new: drawn for this course with the kit's sheet parts (Sheet, ground, person, callout) and small parts in the same hand" for k in SCENES}


def icon(slug, size=40):
    g = one_rust((KIT / "glyphs" / "more" / f"{ICONS[slug]}.svg").read_text().strip(), None)
    # line icons follow the text colour, so they show in both themes
    g = re.sub(r'(stroke|fill)="#[0-9A-Fa-f]{6}"', r'\1="currentColor"', g)
    return g.replace("<svg ", f'<svg width="{size}" height="{size}" role="img" aria-label="" style="stroke:currentColor;color:inherit" ', 1)

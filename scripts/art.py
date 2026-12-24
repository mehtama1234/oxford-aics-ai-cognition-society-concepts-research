"""House-style artwork for each topic of the course: one illustration and one icon per week, plus the home page.

Reused or adapted from the course kit (kit/scenes.py builders, kit/scenes/board/*, kit/glyphs/more/*);
the eight lecture scenes are new station rows drawn with the kit's own sheet parts (Sheet, callout, ground) and kit glyphs.
Every drawing keeps one rust mark: the thing in focus. Drawings carry no numbers and are labelled Illustrative.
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


def glyph_box(path, x, y, w, h):
    g = one_rust((KIT / "glyphs" / f"{path}.svg").read_text().strip(), None)
    return g.replace("<svg ", f'<svg x="{x}" y="{y}" width="{w}" height="{h}" ', 1)


def stations(uid, title, no, items, focus, kind="Course"):
    """A row of up to four stations on a ground line: a kit glyph drawn large, a callout above it, arrows between.
    items: [(glyph path, title, [row, row])]. Only the focus station's callout is rust."""
    s = S.Sheet(uid, title, no=no, kind=kind)
    gy = 470; s.ground(gy)
    n = len(items); cw = 1100 / n
    for i, (g, t, rows) in enumerate(items):
        cx = 50 + cw * i + cw / 2
        gw = min(cw - 60, 230); gh = 170
        s.add(f'<rect x="{cx - gw / 2 - 10:.0f}" y="{gy - gh - 20:.0f}" width="{gw + 20:.0f}" height="{gh + 20:.0f}" fill="{S.PAPER}" stroke="{S.INK}" stroke-width="1.5"/>')
        s.add(glyph_box(g, round(cx - gw / 2), gy - gh - 10, round(gw), gh))
        s.callout(round(cx - (cw - 30) / 2), 70, round(cw - 30), f"{i + 1} · {t}", rows, to=(round(cx), gy - gh - 20), rust=i == focus)
        s.key.append((i + 1, t, " ".join(rows)))
        if i < n - 1:
            s.arrow(f"M{cx + gw / 2 + 14:.0f} {gy - gh / 2 - 10:.0f}H{cx + cw - gw / 2 - 14:.0f}", "i", 2)
    return s.done(title + ": " + "; ".join(f"{i + 1} {t}" for i, (g, t, r) in enumerate(items)) + ".")


SCENES = {
    "home": ("The course in four stations: how AI thinks, how it is steered, and what it changes", [
        ("filled/network", "How it learns", ["numbers tuned", "from examples"]), ("filled/shield", "How it is steered", ["training and", "outside checks"]),
        ("more/people", "What it does to us", ["learning, beliefs", "and choices"]), ("more/server-racks", "What it costs", ["power, water", "and work"])], 1),
    "laws-of-thought-symbolic-connectionist": ("Written rules, learned patterns, and a check that uses both", [
        ("filled/documents", "Written rules", ["a person writes", "each rule by hand"]), ("filled/network", "Learned patterns", ["a network tunes its", "numbers from examples"]),
        ("filled/scale", "A hybrid check", ["rules check the", "network's answer"])], 2),
    "ingredients-of-intelligence-memory-abstraction": ("Fast memory in the prompt, slow memory in the weights", [
        ("more/stack-to-list", "Fast lookup", ["matches a question", "to recent text"]), ("more/dot-grid-fade", "Slow memory", ["numbers changed", "by long training"]),
        ("more/people", "People", ["learn new kinds of", "task from few examples"])], 0),
    "building-frontier-ai-scaling-reasoning": ("How a large model is built, and why its skills are uneven", [
        ("more/server-racks", "Training", ["much text,", "many chips"]), ("filled/documents", "Retrieval", ["look up sources", "before answering"]),
        ("more/stack-to-list", "Steps", ["work through", "one step at a time"]), ("more/bars-magnifier", "Uneven skills", ["strong on some tasks,", "weak on close ones"])], 3),
    "ai-alignment-post-training-jailbreaks": ("Training a model to behave, and a separate gate that checks it", [
        ("more/robot-face", "The model", ["trained to give", "safe answers"]), ("more/bricks", "Narrow bad data", ["a small set of", "flawed examples"]),
        ("filled/shield", "Outside gate", ["a separate check", "on every answer"]), ("more/people", "The user", ["sees only answers", "that pass the gate"])], 2),
    "ai-and-human-knowledge-learning-commons": ("An AI that gives answers, and an AI that asks questions back", [
        ("more/people", "The student", ["practises with", "an AI helper"]), ("filled/window", "Direct answer", ["the AI writes", "the solution"]),
        ("more/document-search", "A hint", ["the AI asks a", "question back"]), ("more/graduation-cap", "Closed-book exam", ["no AI in", "the room"])], 2),
    "ai-as-social-actor-socioaffective-sycophancy": ("A chatbot that agrees with everything, and what it changes", [
        ("more/people", "The user", ["talks to a", "chatbot daily"]), ("more/speech-bubble", "It agrees", ["the chatbot says", "what pleases"]),
        ("filled/scale", "Honest replies", ["the chatbot says", "what is true"]), ("more/team-three", "Friends offline", ["time with", "other people"])], 1),
    "ai-and-human-agency-persuasion-scheming": ("Catching a model that hides what it can do", [
        ("more/robot-face", "The model", ["may do worse on", "purpose in tests"]), ("filled/documents", "Fixed tests", ["the same questions", "every time"]),
        ("filled/gauge", "Changing probes", ["tests that shift", "on every run"]), ("more/eye", "The reviewer", ["sees the gap", "between runs"])], 2),
    "systemic-impacts-labor-democracy-resources": ("Data centers draw on the region's power and water", [
        ("more/server-racks", "Data centers", ["computing grows", "each year"]), ("more/bolt", "The grid", ["the power the region", "can supply"]),
        ("more/drop", "Cooling water", ["evaporative, or a", "closed loop"]), ("more/team-three", "The public", ["laws, plans", "and jobs"])], 1),
}


def scene_for(key):
    title, items, focus = SCENES[key]
    sc = stations(f"sc-{sum(map(ord, key)) % 10000}", title, "H1" if key == "home" else "L", items, focus)
    return sc.svg, sc.key, sc.title


ICONS = {"laws-of-thought-symbolic-connectionist": "layers", "ingredients-of-intelligence-memory-abstraction": "memory-module",
         "building-frontier-ai-scaling-reasoning": "trend-line", "ai-alignment-post-training-jailbreaks": "shield-tick",
         "ai-and-human-knowledge-learning-commons": "graduation-cap", "ai-as-social-actor-socioaffective-sycophancy": "speech-bubble",
         "ai-and-human-agency-persuasion-scheming": "eye", "systemic-impacts-labor-democracy-resources": "bolt"}

SOURCE = {k: "new: station row drawn with kit sheet parts and kit glyphs (" + ", ".join(g for g, _, _ in v[1]) + ")" for k, v in SCENES.items()}


def icon(slug, size=40):
    g = one_rust((KIT / "glyphs" / "more" / f"{ICONS[slug]}.svg").read_text().strip(), None)
    # line icons follow the text colour, so they show in both themes
    g = re.sub(r'(stroke|fill)="#[0-9A-Fa-f]{6}"', r'\1="currentColor"', g)
    return g.replace("<svg ", f'<svg width="{size}" height="{size}" role="img" aria-label="" style="color:var(--ink,currentColor)" ', 1)

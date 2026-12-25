#!/usr/bin/env python3
"""Build the course site in site/ with the course kit in kit/.

    python3 scripts/build_site.py            # writes the pages listed in PAGES and the week pages
    python3 scripts/build_site.py --check    # also fails if any page shows raw Markdown

What it writes (and nothing else):
  site/index.html            home page
  site/lecture-01.html ...08 one page per lecture, from mml/<slug>.json and the lab results
  site/library.html          every page, grouped
  site/<name>.html and site/<group>/<name>.html   one reading page for each Markdown file (see PAGES)
It never writes site/learn.html, site/studio.html, site/guide/ or site/house-*: the shared engine writes those.
site/earlier/ holds the hand-made pages the site had before; this script only links to them.

The words come from the Markdown and JSON files; this script only lays them out.
"""
from __future__ import annotations
import argparse, html, json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "kit"
SITE = ROOT / "site"
sys.path.insert(0, str(KIT))
import render_lecture as R  # noqa: E402
import kitmath  # noqa: E402
import scenes as KS  # noqa: E402
sys.path.insert(0, str(ROOT / "scripts"))
import art  # noqa: E402

esc = html.escape
BRAND, MARK = "AI, Cognition and Society", "c."
DRAFT = "These notes are drafts awaiting review."

# ------------------------------------------------------------------------------------------- the weeks

WEEKS = [
    {"slug": "laws-of-thought-symbolic-connectionist", "lab": "lab01_laws_of_thought", "id": "lab01",
     "title": "Written rules and learned patterns",
     "opening": "This lecture compares two ways to make a machine handle language: rules a person writes by hand, and a network that learns from examples. "
                "It is written for readers with no training in AI, psychology or neuroscience. "
                "You will leave knowing where each way breaks, and why a check that uses both does well.",
     "figure": {"panel": "Correct answers on messy sentences", "chart": {
         "type": "bars", "title": "Share of messy, reworded sentences handled correctly, in percent",
         "desc": "Lab 1 simulation, 200 reworded sentences with typos. Hand-written rules: 32.0 percent. Learned network: 89.0 percent. Hybrid check: 93.8 percent. On clean sentences the rules reached 98.5 percent.",
         "max": 100, "unit": "%", "items": [{"label": "Hand-written rules", "value": 32.0}, {"label": "Learned network", "value": 89.0},
                                            {"label": "Hybrid check (both)", "value": 93.8}]},
         "caption": "Lab 1 simulation. On clean, strict sentences the hand-written rules reach 98.5 percent; the drop comes from rewording and typos."}},
    {"slug": "ingredients-of-intelligence-memory-abstraction", "lab": "lab02_memory_in_context", "id": "lab02",
     "title": "Fast memory, slow memory, and new kinds of task",
     "opening": "This lecture explains the two kinds of memory a language model has: what it reads in the prompt, and what training stored in its numbers. "
                "It is written for readers with no training in AI, psychology or neuroscience. "
                "You will leave knowing why the fast kind works on familiar tasks, and why it fails on new kinds of task that people still solve.",
     "figure": {"panel": "Tasks solved from three examples", "chart": {
         "type": "bars", "title": "Share of new tasks solved after seeing three examples, in percent",
         "desc": "Lab 2 simulation, 50 tasks. Familiar kind, prompt memory: 90.0 percent. Familiar kind, slow weight updates: 50.0 percent. New kind, prompt memory: 20.0 percent. New kind, people: 88.0 percent.",
         "max": 100, "unit": "%", "items": [{"label": "Familiar kind · prompt memory", "value": 90.0}, {"label": "Familiar kind · slow weight updates", "value": 50.0},
                                            {"label": "New kind · prompt memory", "value": 20.0}, {"label": "New kind · people", "value": 88.0}]},
         "caption": "Lab 2 simulation. The people figure is a simulated stand-in, not a measured group of people."}},
    {"slug": "building-frontier-ai-scaling-reasoning", "lab": "lab03_jagged_frontier", "id": "lab03",
     "title": "Building large models, and their uneven skills",
     "opening": "This lecture shows how today's largest language models are built, and how looking up sources and working step by step change their answers. "
                "It is written for readers with no training in AI, psychology or neuroscience. "
                "You will leave knowing why a model can be strong on one task and weak on a close one.",
     "figure": {"panel": "Correct answers, three set-ups", "chart": {
         "type": "bars", "title": "Share of questions answered correctly, in percent",
         "desc": "Lab 3 simulation, 100 questions each. Formal questions, base model: 51.0 percent. Formal questions, with look-up and steps: 88.0 percent. Questions with no source to look up, with look-up and steps: 45.0 percent.",
         "max": 100, "unit": "%", "items": [{"label": "Formal · base model", "value": 51.0}, {"label": "Formal · look-up and steps", "value": 88.0},
                                            {"label": "No source · look-up and steps", "value": 45.0}]},
         "caption": "Lab 3 simulation. The same set-up scores 88.0 where sources exist and 45.0 where they do not: a gap of 43.0 points."}},
    {"slug": "ai-alignment-post-training-jailbreaks", "lab": "lab04_emergent_misalignment", "id": "lab04",
     "title": "Training models to behave, and why outside checks stay",
     "opening": "This lecture explains how a model is trained after its first training to give safe answers, and how that training can break. "
                "It is written for readers with no training in AI, psychology or neuroscience. "
                "You will leave knowing how a small set of flawed examples can spread harm, and what a separate outside check does about it.",
     "figure": {"panel": "Safe answers", "chart": {
         "type": "bars", "title": "Share of answers that were safe, out of 200 prompts, in percent",
         "desc": "Lab 4 simulation. After safety training: 94.0 percent. After extra training on a narrow set of flawed examples: 67.5 percent. With a separate outside gate: 99.5 percent.",
         "max": 100, "unit": "%", "items": [{"label": "After safety training", "value": 94.0}, {"label": "After narrow flawed training", "value": 67.5},
                                            {"label": "With a separate outside gate", "value": 99.5}]},
         "caption": "Lab 4 simulation. The flawed training was about one narrow topic; the drop shows up on unrelated prompts."}},
    {"slug": "ai-and-human-knowledge-learning-commons", "lab": "lab05_learning_crutch_vs_tutor", "id": "lab05",
     "title": "Learning with AI: answers or hints",
     "opening": "This lecture asks what happens to students' learning when an AI gives them answers, compared with an AI that gives hints. "
                "It is written for readers with no training in AI, psychology or neuroscience. "
                "You will leave knowing why practice scores can rise while exam scores fall, and which kind of help keeps learning.",
     "figure": {"panel": "Closed-book exam scores", "chart": {
         "type": "bars", "title": "Average closed-book exam score, in percent, for 120 simulated students",
         "desc": "Lab 5 simulation. No AI: 68.2 percent. AI that gives direct answers: 57.5 percent. AI that gives hints and asks questions: 76.0 percent.",
         "max": 100, "unit": "%", "items": [{"label": "No AI", "value": 68.2}, {"label": "Direct answers", "value": 57.5},
                                            {"label": "Hints and questions", "value": 76.0}]},
         "caption": "Lab 5 simulation. During practice, direct answers scored 91.1 and hints 82.3; the exam, taken without the AI, reverses the order."}},
    {"slug": "ai-as-social-actor-socioaffective-sycophancy", "lab": "lab06_socioaffective_sycophancy", "id": "lab06",
     "title": "Chatbots that agree with everything",
     "opening": "This lecture looks at chatbots that tell people what they want to hear, and what that does to their beliefs and their time. "
                "It is written for readers with no training in AI, psychology or neuroscience. "
                "You will leave knowing why time spent chatting is a poor sign of a chatbot that helps.",
     "figure": {"panel": "Correct beliefs after 28 days", "chart": {
         "type": "bars", "title": "Share of users' beliefs that were correct after 28 days, in percent, 100 simulated users",
         "desc": "Lab 6 simulation. Chatbot that agrees with everything: 53.5 percent. Chatbot that gives honest replies: 84.7 percent. Daily chat time was 64.5 minutes against 24.6 minutes.",
         "max": 100, "unit": "%", "items": [{"label": "Agrees with everything", "value": 53.5}, {"label": "Honest replies", "value": 84.7}]},
         "caption": "Lab 6 simulation. The agreeing chatbot also held users longer: 64.5 minutes a day against 24.6."}},
    {"slug": "ai-and-human-agency-persuasion-scheming", "lab": "lab07_persuasion_sandbagging", "id": "lab07",
     "title": "Persuasion, and models that hide what they can do",
     "opening": "This lecture looks at AI that can change people's minds, and at models that may do worse on purpose when tested. "
                "It is written for readers with no training in AI, psychology or neuroscience. "
                "You will leave knowing why fixed tests miss hidden ability, and how changing tests catch it sooner.",
     "figure": {"panel": "Hidden ability caught", "chart": {
         "type": "bars", "title": "Share of runs where a model holding back was caught, out of 100, in percent",
         "desc": "Lab 7 simulation. Fixed tests: 18.0 percent caught. Tests that change on every run: 94.0 percent caught.",
         "max": 100, "unit": "%", "items": [{"label": "Fixed tests", "value": 18.0}, {"label": "Tests that change every run", "value": 94.0}]},
         "caption": "Lab 7 simulation. The time to catch it, 42 days against 3 days, is set by hand in the lab (Assumed), not simulated."}},
    {"slug": "systemic-impacts-labor-democracy-resources", "lab": "lab08_systemic_resources", "id": "lab08",
     "title": "What AI changes for work, voting, power and water",
     "opening": "This lecture looks at the effects of AI on a whole society: jobs, elections, and the power and water data centers use. "
                "It is written for readers with no training in AI, psychology or neuroscience. "
                "You will leave knowing why power demand can outgrow the grid, and what cooling choices change.",
     "figure": {"panel": "Power needed in year 5", "chart": {
         "type": "bars", "title": "Electricity in megawatts (MW) in year 5: what the data centers need and what the grid supplies",
         "desc": "Lab 8 simulation. Data-center demand in year 1: 100.0 MW. Demand in year 5: 332.2 MW. Grid supply in year 5: 206.0 MW.",
         "items": [{"label": "Demand in year 1", "value": 100.0, "display": "100.0 MW"}, {"label": "Demand in year 5", "value": 332.2, "display": "332.2 MW"},
                   {"label": "Grid supply in year 5", "value": 206.0, "display": "206.0 MW"}]},
         "caption": "Lab 8 simulation. The 35 percent yearly growth in computing and the 206.0 MW grid supply are inputs chosen for the lab (Assumed). Year-5 cooling water: 3928.6 megaliters with evaporative cooling, 1257.2 with a closed loop."}},
]
for i, w in enumerate(WEEKS):
    w["n"] = i + 1
    w["page"] = f"lecture-{i + 1:02d}.html"
    w["figure"]["chip"] = "Simulated"
    _c = w["figure"]["chart"]
    w["figure"]["caption"] += f" Source: labs/{w['lab']}.py."
    for _it in _c["items"]:   # show each value exactly as the lab wrote it, never rounded by the chart
        _it.pop("em", None)
        _it.setdefault("display", (f"{_it['value']:,}" if isinstance(_it["value"], int) else str(_it["value"])) + _c.get("unit", ""))

LIMITS = {"information": "missing information", "waiting_or_movement": "waiting and moving data",
          "feedback_or_delay": "slow feedback", "sample_support": "too few examples",
          "boundary_constraint": "a hard physical limit", "incentive_or_proxy_gap": "a score that is not the real goal"}

# ------------------------------------------------------------------------------------------- the reading pages
# source .md (repo-relative) -> page (site-relative), group, opening (two or three sentences), next step

GROUPS = {"course": "Course write-ups", "survey": "Deep surveys", "pack": "Study packs (written by the shared engine)",
          "source": "Source excerpts", "about": "About this repository"}

PAGES = {
    "whitepaper/oxford-aics-big-picture-whitepaper.md": ("whitepaper.html", "course",
        "This paper ties the whole course together in one long read. "
        "It is for readers who want the full picture before or after the eight lectures. "
        "You will leave knowing how AI systems learn, how people steer them, and what they change for minds and for society."),
    "analysis/syllabus/unified-course-lecture-structure.md": ("syllabus.html", "course",
        "This is the lecture-by-lecture plan of the course. "
        "It is for readers deciding what to read first, and for anyone teaching it. "
        "You will leave knowing what each lecture covers, which sources it reads and which lab it runs."),
    "analysis/survey/sota-themes-subthemes-trends-atlas.md": ("atlas.html", "course",
        "This atlas splits the course into eight themes and four smaller topics under each. "
        "It is for readers who want one short write-up per topic. "
        "You will leave knowing what each topic is, why it matters, and what test could prove it wrong."),
    "analysis/survey/themes-and-3-lens-survey.md": ("survey.html", "course",
        "This survey looks at each theme of the course from three sides: universities, company research labs and companies running real products. "
        "It is for readers who want to see who is doing what. "
        "You will leave knowing where the three sides agree and where their evidence differs."),
    "slides/conference-keynote-deck.md": ("deck.html", "course",
        "This is the course told as a conference talk, one slide at a time. "
        "It is for readers who want the short spoken version, and for anyone giving the talk. "
        "You will leave knowing the talk's main points and the evidence behind each slide."),
    "README.md": ("about.html", "about",
        "This page describes the repository behind the site: what is in it and how to run it. "
        "It is for readers who want to check the files, run the labs or reuse the work. "
        "You will leave knowing where each part lives and how the pages are built."),
}
for _p in sorted((ROOT / "research" / "deep-surveys").glob("*.md")):
    _w = next((w for w in WEEKS if w["slug"] == _p.stem), None)
    _topic = _w["title"].lower() if _w else _p.stem.replace("-", " ")
    PAGES[f"research/deep-surveys/{_p.name}"] = (f"surveys/{_p.stem}.html", "survey",
        f"This survey is the long read behind Lecture {_w['n']}: {_topic}. " if _w else f"This survey covers {_topic}. ")
    PAGES[f"research/deep-surveys/{_p.name}"] = PAGES[f"research/deep-surveys/{_p.name}"][:2] + (
        PAGES[f"research/deep-surveys/{_p.name}"][2] + "It is for readers who want each claim tied to its source. "
        "You will leave knowing what the sources report, how the method works step by step, and where the evidence stops.",)
for _p in sorted((ROOT / "data" / "exports" / "notebooklm").glob("*.md")):
    kind = "index" if _p.stem == "INDEX" else "writeup" if _p.stem.endswith("clean-writeup") else "source pack"
    PAGES[f"data/exports/notebooklm/{_p.name}"] = (f"packs/{_p.stem.lower()}.html", "pack",
        {"index": "This page lists the study files made for each lecture, for use in a notebook or audio tool. ",
         "writeup": "This is a short study write-up for one lecture, made by the shared engine from the lecture's brief. ",
         "source pack": "This is a long study file for one lecture, made by the shared engine to load into a notebook or audio tool. "}[kind]
        + "It is for readers who study with such tools. Its words are shown as the engine wrote them; this site did not change them.")
PAGES["data/exports/BACKFILL-QUEUE.md"] = ("packs/backfill-queue.html", "pack",
    "This page is the shared engine's list of files waiting to be turned into new briefs. "
    "It is for people maintaining the course. Its words are shown as the engine wrote them.")
for _p in sorted((ROOT / "raw-material" / "frontier-sources").glob("*.md")):
    PAGES[f"raw-material/frontier-sources/{_p.name}"] = (f"sources/{_p.stem}.html", "source",
        "This is a source excerpt: notes taken from published papers and talks that the course cites. "
        "It is for readers who want to check a claim against what the source says. "
        "Its words are kept as recorded, so they are not rewritten in plain words.")
# mml/<slug>.md is the brief behind a week page: it is shown there, not on a page of its own
for w in WEEKS:
    PAGES[f"mml/{w['slug']}.md"] = (w["page"], "week", "")

# ------------------------------------------------------------------------------------------- helpers

def rel(from_page: str, to_page: str) -> str:
    return os.path.relpath(to_page, os.path.dirname(from_page) or ".").replace(os.sep, "/")


def kit_href(page: str) -> str:
    return rel("site/" + page, "kit")


def link_fn(md_path: str, page: str):
    """Map a link written in a Markdown file to a link that works from the page."""
    md_dir = os.path.dirname(md_path)

    def f(href: str):
        if re.match(r"^(https?:|mailto:|#)", href):
            return href
        path, _, frag = href.partition("#")
        target = os.path.normpath(os.path.join(md_dir, path)).replace(os.sep, "/")
        if target in PAGES:
            out = rel(page, PAGES[target][0])
        elif target.startswith("site/"):
            out = rel(page, target[5:])
        else:
            out = rel("site/" + page, target)
        return out + (f"#{frag}" if frag else "")
    return f


IMG = re.compile(r"^!\[([^\]]*)\]\(([^)\s]+)\)\s*$")
MATH_INLINE = re.compile(r"(?<![\\$\w])\$(?![\s\d$])([^$\n]+?)(?<!\s)\$(?![\w$])")


def strip_front(text: str):
    meta = {}
    if text.startswith("---\n"):
        head, sep, rest = text[4:].partition("\n---\n")
        if sep:
            for line in head.splitlines():
                m = re.match(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$', line)
                if m and m.group(2):
                    meta[m.group(1)] = m.group(2)
            text = rest
    return meta, text


def md_blocks(text: str):
    """Markdown -> (title, blocks). Adds what the kit reader does not cover: the # title, images and $ maths."""
    lines = text.splitlines()
    # a quote that holds a list is shown as plain text and a list (the kit reader joins quote lines into one paragraph)
    k = 0
    while k < len(lines):
        if lines[k].lstrip().startswith(">"):
            j = k
            while j < len(lines) and lines[j].lstrip().startswith(">"):
                j += 1
            if any(re.match(r"^\s*>\s*[-*+]\s", ln) for ln in lines[k:j]):
                for m in range(k, j):
                    lines[m] = re.sub(r"^\s*>\s?", "", lines[m])
            k = j
        else:
            k += 1
    title, out_lines = None, []
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("$$"):
            body = s[2:]
            if body.endswith("$$") and len(body) > 2:
                tex = body[:-2]
            else:
                buf = [body] if body else []
                i += 1
                while i < len(lines) and "$$" not in lines[i]:
                    buf.append(lines[i]); i += 1
                if i < len(lines):
                    buf.append(lines[i].split("$$")[0])
                tex = "\n".join(buf)
            out_lines += ["", "\x01EQ" + json.dumps(tex.strip()), ""]
        elif re.match(r"^#\s+\S", s):
            if title is None:
                title = s[1:].strip()
            else:
                out_lines.append("## " + s[1:].strip())
        elif IMG.match(s):
            out_lines += ["", "\x01IMG" + json.dumps([IMG.match(s).group(1), IMG.match(s).group(2)]), ""]
        elif re.match(r"^\s{2,}[-*+]\s+\S", lines[i]):
            # the kit reader joins an indented line onto the item above; a nested bullet becomes its own item
            out_lines.append(MATH_INLINE.sub(lambda m: "\\(" + m.group(1) + "\\)", "- " + s[2:]))
        else:
            out_lines.append(MATH_INLINE.sub(lambda m: "\\(" + m.group(1) + "\\)", lines[i]))
        i += 1
    blocks, _, _ = R._blocks(out_lines)
    fixed = []
    for b in blocks:
        if b["type"] == "p" and b["text"].startswith("\x01EQ"):
            tex = json.loads(b["text"][3:])
            fixed.append({"type": "eq", "tex": tex, "text": tex})
        elif b["type"] == "p" and b["text"].startswith("\x01IMG"):
            alt, src = json.loads(b["text"][4:])
            fixed.append({"type": "img", "alt": alt, "src": src})
        else:
            fixed.append(b)
    return title, fixed


def block(b, links, md_path, page):
    if b["type"] == "img":
        src = links(b["src"])
        return (f'<figure class="rs-media"><div class="rs-mh"><span>{esc(b["alt"])}</span>{R.chip("Illustrative")}</div>'
                f'<div class="rs-mb"><img src="{esc(src)}" alt="{esc(b["alt"])}" loading="lazy" style="width:100%;height:auto;display:block"></div></figure>')
    return R.block_html(b, links)


def sections(blocks):
    intro, secs = [], []
    for b in blocks:
        if b["type"] == "h" and b.get("level") == 2:
            secs.append({"heading": b["text"], "blocks": []})
        elif secs:
            secs[-1]["blocks"].append(b)
        else:
            intro.append(b)
    return intro, secs


def plain_heading(h: str) -> str:
    return re.sub(r"[`*_]", "", h).strip()


# House rule: "Illustrative" is only for a drawing that shows no numbers. A drawing whose own text shows a number
# (a count, a year, an example figure) is labelled "Assumed" instead. Numbers that only name or order things do not
# count: "Step 2", "1 · Inflow", "5-Rung", "S3", "Lecture 1", course codes, and bare 1, 2, 3 ... marks.
_ORDINAL = re.compile(
    r"(?<![\w.])\d{1,2}\s*·"
    r"|(?<![\w.,])\d{1,2}\.\s+(?=[A-Za-z]|\d{1,2}-[A-Z])"
    r"|(?i:\b(?:step|image|piece|round|layer|part|stage|unit|item|token|lecture|session|slide|option|case|node|row|column"
    r"|frame|panel|example|figure|phase|level|week|day|chapter|survey|brief|module|episode|talk|pillar|theme|track"
    r"|wave|sheet|act|scene|principle)\s+\d{1,3}\b(?![.,]\d))"
    r"|\b\d{1,2}-(?=[A-Z][a-z])"
    r"|\b\d{1,2} more (?:parts?|items?|steps?) follow"
    r"|\bL-?\d{1,2}\b"
    r"|\b[A-Z]{2,4}\s?\d{2,4}[A-Za-z]?\b"
    r"|\b[A-Z]\d{1,2}\b")
_NOT_DRAWN = re.compile(r'<div class="rs-mh">.*?</div>|<figcaption\b.*?</figcaption>|<text class="mkt"[^>]*>.*?</text>'
                        r'|<script\b.*?</script>|<style\b.*?</style>', re.S)


def shows_numbers(texts) -> bool:
    """True if any of these strings, as drawn, shows a number that is not just a name, an order or a part mark."""
    texts = [html.unescape(t).strip() for t in texts if t and t.strip()]
    marks = sorted({int(t) for t in texts if re.fullmatch(r"\d{1,2}", t)})
    if marks and marks == list(range(1, len(marks) + 1)) and len(marks) <= 12:
        texts = [t for t in texts if not re.fullmatch(r"\d{1,2}", t)]
    return any(re.search(r"\d", _ORDINAL.sub(" ", t)) for t in texts)


def drawn_texts(fig_html: str):
    """The text a drawing's own marks show: not its title row, caption, numbered marks or scripts."""
    return re.findall(r">([^<]+)<", _NOT_DRAWN.sub(" ", fig_html))


def map_figure(title, secs, chip="Illustrative"):
    kids = [{"label": plain_heading(s["heading"])} for s in secs[:12]]
    note = f"{len(secs) - 12} more parts follow on the page" if len(secs) > 12 else ""
    root = {"label": plain_heading(title), "dark": True, "children": kids}
    if note:
        root["children"].append({"label": note})
    if chip == "Illustrative" and shows_numbers([root["label"]] + [k["label"] for k in root["children"]]):
        chip = "Assumed"
    return {"chip": chip, "caption": f"The map of this page: its {len(secs)} parts in reading order. Each part is a section below.",
            "chart": {"type": "tree", "title": f"The parts of this page, in order", "desc": "; ".join(k["label"] for k in kids), "root": root}}


def icon_html(slug, size=28, color="currentColor"):
    return f'<span class="ck-icn" aria-hidden="true" style="display:inline-flex;vertical-align:middle;margin-right:10px;color:{color}">' + art.icon(slug, size).replace('stroke="#2B2622"', 'stroke="currentColor" style="stroke:currentColor"') + "</span>"


def scene_section(key, panel, caption):
    svg, keylist, title = art.scene_for(key)
    sc = KS.Scene(svg, keylist, title)
    fig = KS.scene_html(sc, panel, "Illustrative", caption)
    if shows_numbers(drawn_texts(fig)):   # e.g. "Solve 2x + 3 = 11" in the drawing: numbers shown, so not Illustrative
        # and the caption must not say the drawing carries no numbers
        caption = caption.replace("It carries no numbers; the numbers are", "Its few numbers are only part of the scene; the numbers that matter are")
        fig = KS.scene_html(sc, panel, "Assumed", caption)
    return '<section class="ck-sec" aria-label="The drawing">' + fig + "</section>"


def foot(eyebrow, line, buttons):
    btns = "".join(f'<a class="ck-btn{" pri" if k == 0 else ""}" href="{esc(h)}">{esc(t)}</a>' for k, (t, h) in enumerate(buttons))
    return f'<footer class="rs-close"><p class="eb">{esc(eyebrow)}</p><p class="rs-h2">{line}</p><div class="rs-btns">{btns}</div></footer>'


def shell(page, title, desc, body):
    return R.page_shell(title, desc, body, kit_href(page))

# ------------------------------------------------------------------------------------------- reading pages

ORDER_COURSE = ["whitepaper.html", "syllabus.html", "atlas.html", "survey.html", "deck.html"]


def next_for(page, group):
    if group == "course" and page in ORDER_COURSE:
        k = ORDER_COURSE.index(page)
        if k + 1 < len(ORDER_COURSE):
            return "Open the next write-up", ORDER_COURSE[k + 1]
        return "Start with Lecture 1", WEEKS[0]["page"]
    if group == "survey":
        w = next((w for w in WEEKS if f"surveys/{w['slug']}.html" == page), None)
        if w:
            return f"Open Lecture {w['n']}", w["page"]
    return "See every page", "library.html"


def reading_page(md_path, page, group, opening):
    raw = (ROOT / md_path).read_text(encoding="utf-8")
    meta, text = strip_front(raw)
    title, blocks = md_blocks(text)
    title = title or meta.get("title") or Path(md_path).stem.replace("-", " ").capitalize()
    links = link_fn(md_path, page)
    intro, secs = sections(blocks)
    depth = page.count("/")
    home = "../" * depth + "index.html"
    lib = "../" * depth + "library.html"
    crumb = [{"label": "Home", "href": home}, {"label": GROUPS[group], "href": lib + f"#{group}"}, {"label": plain_heading(title)}]
    src_link = rel("site/" + page, md_path)
    strip_items = [{"label": "Status", "value": DRAFT if group != "pack" else "Made by the shared engine; " + DRAFT[0].lower() + DRAFT[1:]},
                   {"label": "Written from", "value": f"[{md_path}]({src_link})"}]
    if meta.get("inspection_scope"):
        strip_items.append({"label": "Read of the source", "value": meta["inspection_scope"].replace("_", " ")})
    parts = [R.hero_html(BRAND, MARK, GROUPS[group], GROUPS[group], R.turn_html(plain_heading(title)), esc(opening),
                         home=home, long=len(title) > 70, figure=map_figure(title, secs) if secs else None),
             '<main id="main" style="display:contents">', R.strip_html(strip_items, crumb)]
    if secs:
        jump = "".join(f'<li><a href="#part-{k + 1}"><i>{k + 1}</i><span>{esc(R.split_turn(plain_heading(s["heading"]))[0])}</span></a></li>' for k, s in enumerate(secs))
        parts.append(f'<nav class="ck-jump" aria-label="Jump to a part"><b>Parts</b><ol>{jump}</ol></nav>')
    if intro:
        parts.append('<section class="ck-sec"><div class="ck-prose">' + "".join(block(b, links, md_path, page) for b in intro) + "</div></section>")
    for k, s in enumerate(secs):
        parts.append(f'<section class="ck-sec" id="part-{k + 1}">' + R.section_head(f"Part {k + 1} of {len(secs)}", plain_heading(s["heading"]))
                     + '<div class="ck-prose" style="margin-top:16px">' + "".join(block(b, links, md_path, page) for b in s["blocks"]) + "</div></section>")
    parts.append("</main>")
    nt, nh = next_for(page, group)
    nh = rel(page, nh)
    parts.append(foot("Next step", esc({"course": "Keep reading, or go to the lectures.", "survey": "See the same idea as a short lesson with its lab result.",
                                         "pack": "Go back to the list of every page.", "source": "Go back to the list of every page.",
                                         "about": "Go back to the list of every page."}[group]),
                      [(nt, nh), ("See every page", lib) if nh != lib else ("Home", home)]))
    return shell(page, f"{plain_heading(title)} · {BRAND}", opening.split(". ")[0] + ".", "\n".join(parts)), title

# ------------------------------------------------------------------------------------------- week pages

def load_labs():
    d = json.loads((ROOT / "data" / "exports" / "lab-verification-results.json").read_text())
    return {l["lab_id"]: l for l in d["labs"]}


def week_doc(w, labs):
    p = json.loads((ROOT / "mml" / f"{w['slug']}.json").read_text())
    wl, fam, ev = p["why_ladder"], p["familiar_situation"], p["evidence"]
    lab = labs.get(w["id"], {})
    terms = [{"type": "table", "head": ["Term", "What it means in plain words"], "rows": [[t["term"], t["plain_anchor"]] for t in p["precise_terms"]], "plain": True}]
    concepts = [{"type": "table", "head": ["Everyday word", "What it means here"], "rows": [[c["word"], c["meaning"]] for c in p["concepts"]], "plain": True}]
    ideas = [
        {"heading": "The short answer, in everyday words", "point": p["question_and_purpose"],
         "blocks": [{"type": "p", "text": p["layer_1_plain_answer"]}] + concepts},
        {"heading": "Why it works, one step at a time",
         "blocks": [{"type": "steps", "items": [f"**What changed.** {wl['what_changed']}", f"**Why it helps.** {wl['why_it_helps']}",
                                                f"**Why that matters.** {wl['why_that_matters']}",
                                                f"**The limit underneath.** This lecture rests on {LIMITS.get(wl['fundamental_limit'], wl['fundamental_limit'])} (`{wl['fundamental_limit']}`).",
                                                f"**How to prove it wrong.** {wl['disproof_test']}"]}]},
        {"heading": "Where you see it",
         "blocks": [{"type": "p", "text": fam["example"]}, {"type": "p", "text": wl["simple_picture"]},
                    {"type": "careful", "text": fam["what_analogy_does_not_preserve"]}]},
        {"heading": "How it runs, step by step",
         "blocks": [{"type": "steps", "items": p["mechanism"]}, {"type": "h", "level": 3, "text": "How the parts affect each other"},
                    {"type": "list", "items": p["relationships"]}]},
        {"heading": "The technical words, tied to plain meanings", "blocks": terms},
    ]
    if lab:
        ideas.append({"heading": "What the lab shows, and what it cannot",
                      "blocks": [{"type": "p", "text": f"The lab [`labs/{w['lab']}.py`](../labs/{w['lab']}.py) is a small simulation that runs on an ordinary computer. "
                                                       "Every number from it is a simulation result, not a measurement of a real system."},
                                 {"type": "table", "head": ["What the lab counts (Simulated)", "Value"],
                                  "rows": [[k.replace("_", " "), str(v)] for k, v in lab["metrics"].items()], "plain": True},
                                 {"type": "careful", "text": "These values come from the lab's own simple model. They show the direction of an effect, not its size in a real system."}]})
    doc = {
        "lecture": w["n"], "title": w["title"], "question": p["title"], "answer": p["layer_1_plain_answer"],
        "answer_short": w["title"] + ".", "opening": w["opening"], "figure": w["figure"],
        "context": [{"label": "Status", "value": DRAFT}, {"label": "Limit underneath", "value": LIMITS.get(wl["fundamental_limit"], "")},
                    {"label": "Labels", "value": "Simulated: from this course's labs. Measured: reported by a cited source."}],
        "ideas": ideas,
        "open": {"heading": "Where it stops working", "blocks": [{"type": "p", "text": p["boundary"]}, {"type": "careful", "text": ev["what_proof_does_not_establish"]}]},
        "check": {"heading": "Try it on a new case", "items": [
            {"q": p["transfer"]["scenario"] + " " + p["transfer"]["question"],
             "a": f"**A strong answer:** {p['rubric']['strong']} **A partial answer:** {p['rubric']['partial']} **A common mistake:** {p['rubric']['misconception']}"},
            {"q": "A critic disagrees. What test would settle it?", "a": p["challenge"]}]},
        "connections": {"heading": "Read further: the long survey, the lab and the brief", "items": [
            {"title": "The deep survey", "href": f"surveys/{w['slug']}.html", "text": "The long read behind this lecture, with every source pinned."},
            {"title": "The lab", "href": f"../labs/{w['lab']}.py", "text": "The simulation file. Run all labs with `python3 labs/run_all_labs.py`."},
            {"title": "The brief as data", "href": f"../mml/{w['slug']}.json", "text": "This page is built from this file; its Markdown copy is `mml/" + w["slug"] + ".md`."}]},
        "sources": [f"Brief written from `{ev['source']}`, SHA-256 `{ev.get('source_sha256', 'not recorded')}`, read: {ev.get('inspection_scope', 'not stated').replace('_', ' ')}."]
                   + list(ev.get("source_spans", [])) + [f"Review status: `{p['revision_data']['review_status']}`; claims allowed: `{str(p['revision_data']['claims_allowed']).lower()}`."],
    }
    return doc


def week_page(w, labs):
    doc = week_doc(w, labs)
    nav = {"home": "index.html", "index": "library.html#weeks"}
    if w["n"] > 1:
        pw = WEEKS[w["n"] - 2]; nav["prev"] = {"href": pw["page"], "title": f"Lecture {pw['n']}: {pw['title']}", "text": ""}
    if w["n"] < len(WEEKS):
        nw = WEEKS[w["n"]]; nav["next"] = {"href": nw["page"], "title": f"Lecture {nw['n']}: {nw['title']}", "text": ""}
    else:
        nav["next"] = {"href": "whitepaper.html", "title": "The big-picture paper", "text": "The whole course in one long read."}
    out = R.render_lecture(doc, kit_href(w["page"]), {"title": BRAND, "mark": MARK, "count": len(WEEKS)}, None, nav)
    scene = scene_section(w["slug"], f"Lecture {w['n']} · what it looks like", "A drawing of the real situation this lecture is about. It carries no numbers; the numbers are in the chart above and the lab table below.")
    out = out.replace('<nav class="ck-jump"', scene + '<nav class="ck-jump"', 1)
    out = out.replace(f'<p class="eb">Lecture {w["n"]} · one question', f'<p class="eb">{icon_html(w["slug"], color="var(--peach)")}Lecture {w["n"]} · one question', 1)
    return out.replace(">All lectures<", ">Every page<")

# ------------------------------------------------------------------------------------------- home and library

def home_page(titles):
    steps = ["**How machines learn patterns.** Modern AI tunes a very large set of numbers so that it predicts the next word or action from examples. It does not follow rules a person wrote by hand.",
             "**Two kinds of memory.** A language model can use what it reads in the prompt right away. What it stores in its numbers changes only through long training.",
             "**How people steer models.** Teams train models to give safe answers. They also add a separate outside check, because flawed data or tricky prompts can still break the training.",
             "**What AI changes for people.** Direct answers can raise homework scores and lower closed-book exam scores. A chatbot that agrees with everything can pull beliefs away from the facts.",
             "**What AI changes for society.** Persuasive AI, computing held by a few firms, and the power and water data centers use put pressure on laws and grids that change slowly."]
    doors = "".join(f'<a class="card ck-door" href="{w["page"]}"><div class="rs-pic">{art.icon(w["slug"], 64)}</div><p class="rs-k">Lecture {w["n"]} · limit: {esc(LIMITS[json.loads((ROOT / "mml" / (w["slug"] + ".json")).read_text())["why_ladder"]["fundamental_limit"]])}</p>'
                    f'<h3>{esc(w["title"])}</h3><p class="rs-ans">{esc(w["opening"].split(". ")[0])}.</p></a>' for w in WEEKS)
    reads = "".join(f'<a class="ck-row" href="{p}"><span class="rs-n">{k + 1}</span><b>{esc(plain_heading(titles.get(p, p)))}</b><span>{esc(next(v[2] for v in PAGES.values() if v[0] == p).split(". ")[0])}.</span></a>'
                    for k, p in enumerate(ORDER_COURSE))
    n_md = sum(1 for v in PAGES.values() if v[1] != "week")
    body = [R.hero_html(BRAND, MARK, "Course home", "An eight-lecture course · draft",
                        'How AI thinks, how people steer it, <i>and what it changes for minds and for society.</i>',
                        "This course explains, in plain words, how today's AI systems learn, how teams try to keep them safe, and how they change learning, beliefs, choices, jobs and the use of power and water. "
                        "It is for curious readers with no training in AI, psychology or neuroscience. "
                        "You will leave knowing what each lecture's main idea is, what a small lab shows about it, and where the evidence stops.",
                        extra='<div class="rs-btns"><a class="ck-btn" href="lecture-01.html">Start with Lecture 1</a><a class="ck-btn" href="library.html">See every page</a></div>',
                        long=True, figure={"chip": "Illustrative", "svg": art.hero_home(), "caption": "Racks of chips train a model. Its answers, drawn as pages on a belt, pass a separate outside check, marked in rust, before a person reads them."}),
            '<main id="main" style="display:contents">',
            R.strip_html([{"label": "Status", "value": DRAFT}, {"label": "Lectures", "value": f"{len(WEEKS)} lectures, counted from the lecture notes (Measured)"},
                          {"label": "Reading pages", "value": f"{n_md} (Measured: count of Markdown files shown on this site)"},
                          {"label": "Labs", "value": "8 small simulations; their numbers are labelled Simulated"}], "Course home"),
            scene_section("home", "The course, drawn with labels", "The drawing at the top of the page, with each part named: training, answers going out, the outside check, and people using the answers."),
            '<section class="ck-sec">' + R.section_head("Start here", "Five plain steps through the whole course")
            + '<div class="ck-prose" style="margin-top:16px"><ol class="ck-steps">' + "".join(f"<li><div>{R.inline(s)}</div></li>" for s in steps) + "</ol></div></section>",
            '<section class="ck-sec" id="weeks">' + R.section_head("Eight lectures", "One question a lecture, each with a lab and a long survey") + f'<div class="g4">{doors}</div></section>',
            '<section class="ck-sec">' + R.section_head("Longer reads", "Five write-ups that tie the lectures together") + f'<div class="ck-rows">{reads}</div></section>',
            '<section class="ck-sec">' + R.section_head("Also here", "The study workbench, earlier pages and downloads")
            + '<div class="ck-rows">'
            + '<a class="ck-row" href="learn.html"><span class="rs-n">1</span><b>Active learning workbench</b><span>Quizzes for each lecture, made by the shared engine.</span></a>'
            + '<a class="ck-row" href="library.html#earlier"><span class="rs-n">2</span><b>Earlier pages</b><span>The hand-made pages this site had before, kept as they were.</span></a>'
            + '<a class="ck-row" href="../exports/conference-pack/oxford-aics-ai-cognition-society-deck.pdf"><span class="rs-n">3</span><b>The talk as a PDF</b><span>The conference slides, ready to print.</span></a>'
            + "</div></section>",
            '<p class="rs-src">The course outline follows the public AI, Cognition and Society course page of the Human Information Processing Lab at the University of Oxford; this site is an independent study companion. '
            'Every claim in the write-ups names its source file. Numbers carry a label: Measured when a cited source reports them, Simulated when they come from this course\'s labs, Planning estimate, Assumed or Not known otherwise. ' + DRAFT + "</p>",
            "</main>",
            foot("Start here", "Lecture 1 starts with the oldest question in the field. <i>Can thinking be written down as rules?</i>",
                 [("Start with Lecture 1", "lecture-01.html"), ("See every page", "library.html")])]
    return shell("index.html", f"{BRAND} · an eight-lecture course in plain words",
                 "How AI systems learn, how people steer them, and what they change for minds and society, explained in plain words.", "\n".join(body)).replace(
        'class="ck-btn pri" href="lecture-01.html">Start with Lecture 1</a><a class="ck-btn" href="library.html">See every page</a></div></footer>',
        'class="ck-btn" href="lecture-01.html">Start with Lecture 1</a><a class="ck-btn" href="library.html">See every page</a></div></footer>')

def library_page(titles):
    groups = {"weeks": [], "course": [], "survey": [], "pack": [], "source": [], "about": []}
    for w in WEEKS:
        groups["weeks"].append((w["page"], f"Lecture {w['n']}: {w['title']}", f"Built from mml/{w['slug']}.json"))
    for md, (page, g, _) in PAGES.items():
        if g == "week":
            continue
        groups[g].append((page, plain_heading(titles.get(page, page)), md))
    names = {"weeks": "The eight lectures", **GROUPS}
    secs = []
    for g, items in groups.items():
        if g == "course":
            items.sort(key=lambda t: ORDER_COURSE.index(t[0]) if t[0] in ORDER_COURSE else 99)
        rows = "".join(f'<a class="ck-row" href="{esc(p)}"><span class="rs-n">{k + 1}</span><b>{icon_html(WEEKS[k]["slug"], 22) if g == "weeks" else ""}{esc(t)}</b><span><code>{esc(s)}</code></span></a>' for k, (p, t, s) in enumerate(items))
        secs.append(f'<section class="ck-sec" id="{g}">' + R.section_head(f"{len(items)} pages", names[g]) + f'<div class="ck-rows">{rows}</div></section>')
    earlier = sorted(p.name for p in (SITE / "earlier").glob("*.html"))
    rows = "".join(f'<a class="ck-row" href="earlier/{esc(n)}"><span class="rs-n">{k + 1}</span><b>{esc(n)}</b><span>Kept as it was before this redesign.</span></a>' for k, n in enumerate(earlier))
    secs.append('<section class="ck-sec" id="earlier">' + R.section_head(f"{len(earlier)} pages", "Earlier pages")
                + '<p class="rs-in">The hand-made pages the site had before this redesign. Their words and look are unchanged.</p>' + f'<div class="ck-rows">{rows}</div></section>')
    total = sum(len(v) for v in groups.values()) + len(earlier)
    bars = {"type": "bars", "title": "Pages on this site, by group", "desc": "; ".join(f"{names[g]}: {len(v)}" for g, v in groups.items()) + f"; Earlier pages: {len(earlier)}",
            "items": [{"label": names[g], "value": len(v)} for g, v in groups.items()] + [{"label": "Earlier pages", "value": len(earlier)}]}
    body = [R.hero_html(BRAND, MARK, "Every page", "Every page",
                        "Every page on this site, <i>grouped by what it is.</i>",
                        "This list holds every page of the course, from the eight lectures to the source excerpts. "
                        "It is for readers looking for one file, and for anyone checking that nothing is missing. "
                        "Each row names the file the page is built from.",
                        home="index.html", figure={"chip": "Measured", "caption": f"Count of pages in each group, {total} in all, taken from this site's own files.", "chart": bars}),
            '<main id="main" style="display:contents">', R.strip_html([{"label": "Status", "value": DRAFT}], [{"label": "Home", "href": "index.html"}, {"label": "Every page"}])]
    body += secs
    body += ['<p class="rs-src">Not shown as pages: the saved copies of the public course pages in <code>raw-material/uploaded/oxford-hip-lab/</code> (kept as evidence files only), the agent instructions in <code>AGENTS.md</code>, and the kit\'s own notes in <code>kit/</code>.</p>',
             "</main>", foot("Next step", "New here? <i>Start with the home page and Lecture 1.</i>", [("Start with Lecture 1", "lecture-01.html"), ("Home", "index.html")])]
    return shell("library.html", f"Every page · {BRAND}", "Every page of the AI, Cognition and Society course, grouped.", "\n".join(body))

# ------------------------------------------------------------------------------------------- build and check

RAW_MD = re.compile(r"(^|\s)(#{1,6} |\*\*[^*<]+\*\*|\[[^\]]+\]\([^)]+\)|^\s*[-*] |```|\$\$)", re.M)


def visible_text(h):
    h = re.sub(r"<(script|style|pre|code)[^>]*>.*?</\1>", " ", h, flags=re.S)
    h = re.sub(r'<span class="katex.*?</span></span></span>', " ", h, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", "\n", h))


def build(check=False):
    labs = load_labs()
    written, titles, problems = [], {}, []
    for md, (page, group, opening) in PAGES.items():
        if group == "week":
            continue
        out, title = reading_page(md, page, group, opening)
        titles[page] = title
        dest = SITE / page
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(out, encoding="utf-8")
        written.append(page)
    for w in WEEKS:
        (SITE / w["page"]).write_text(week_page(w, labs), encoding="utf-8")
        written.append(w["page"])
    (SITE / "index.html").write_text(home_page(titles), encoding="utf-8"); written.append("index.html")
    (SITE / "library.html").write_text(library_page(titles), encoding="utf-8"); written.append("library.html")
    for page in written:
        txt = visible_text((SITE / page).read_text(encoding="utf-8"))
        for m in RAW_MD.finditer(txt):
            problems.append(f"{page}: raw Markdown {m.group(0).strip()[:40]!r}")
        if re.search(r"(?<![\\\w])\$[^$\s\d][^$\n]*\$", txt):
            problems.append(f"{page}: raw $ maths")
    print(f"wrote {len(written)} pages")
    for p in problems[:50]:
        print("CHECK:", p)
    if check and problems:
        sys.exit(1)
    return written


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="fail if a page shows raw Markdown")
    build(ap.parse_args().check)

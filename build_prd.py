"""Builds the Google-style PRD as a .docx (opens as a Google Doc when uploaded to Drive)."""
import os
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import docx.opc.constants as C

D = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(D, "shots", "doc")
BLUE, INK, MUTED, GREEN, RED = RGBColor(0x1A, 0x73, 0xE8), RGBColor(0x20, 0x21, 0x24), RGBColor(0x5F, 0x63, 0x68), RGBColor(0x13, 0x73, 0x33), RGBColor(0xC5, 0x22, 0x1F)

doc = Document()
for s in doc.sections:
    s.left_margin = s.right_margin = Inches(0.9); s.top_margin = s.bottom_margin = Inches(0.8)
st = doc.styles["Normal"]; st.font.name = "Arial"; st.font.size = Pt(10.5); st.font.color.rgb = INK
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
st.paragraph_format.space_after = Pt(6); st.paragraph_format.line_spacing = 1.15

def shade(cell, hex_):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hex_); tcPr.append(sh)

def link(par, text, url, bold=False):
    part = par.part
    r_id = part.relate_to(url, C.RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
    h = OxmlElement("w:hyperlink"); h.set(qn("r:id"), r_id)
    r = OxmlElement("w:r"); rPr = OxmlElement("w:rPr")
    c = OxmlElement("w:color"); c.set(qn("w:val"), "1A73E8"); rPr.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rPr.append(u)
    if bold: rPr.append(OxmlElement("w:b"))
    r.append(rPr); t = OxmlElement("w:t"); t.text = text; t.set(qn("xml:space"), "preserve"); r.append(t); h.append(r)
    par._p.append(h)

def rich(par, parts):
    """parts: list of str | ('b', text) | ('l', text, url) | ('i', text)"""
    for p in parts:
        if isinstance(p, str): par.add_run(p)
        elif p[0] == "b": par.add_run(p[1]).bold = True
        elif p[0] == "i":
            r = par.add_run(p[1]); r.italic = True; r.font.color.rgb = MUTED
        elif p[0] == "l": link(par, p[1], p[2])
    return par

def P(*parts, style=None):
    return rich(doc.add_paragraph(style=style), parts)

def H(n, text):
    h = doc.add_heading(level=n); r = h.add_run(text)
    r.font.name = "Arial"; r.font.color.rgb = INK if n > 1 else BLUE
    r.font.size = Pt({1: 17, 2: 13.5, 3: 11.5}[n]); r.bold = True
    h.paragraph_format.space_before = Pt(18 if n == 1 else 12); h.paragraph_format.space_after = Pt(6)
    return h

def bullets(items, style="List Bullet"):
    for it in items:
        rich(doc.add_paragraph(style=style), it if isinstance(it, list) else [it])

def table(headers, rows, widths=None, head="E8F0FE"):
    t = doc.add_table(rows=1, cols=len(headers)); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = ""; r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(9.5); shade(c, head)
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""; p = cells[i].paragraphs[0]
            rich(p, v if isinstance(v, list) else [v])
            for r in p.runs: r.font.size = Pt(9.5)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths): row.cells[i].width = Inches(w)
    doc.add_paragraph()
    return t

def callout(text_parts, fill="FEF7E0"):
    t = doc.add_table(rows=1, cols=1); c = t.rows[0].cells[0]; shade(c, fill); c.text = ""
    rich(c.paragraphs[0], text_parts); doc.add_paragraph()

def figure(fname, caption, width=6.2):
    doc.add_picture(os.path.join(IMG, fname), width=Inches(width))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    c = doc.add_paragraph(); c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = c.add_run(caption); r.italic = True; r.font.size = Pt(9); r.font.color.rgb = MUTED


PROTO = "https://ashu0852.github.io/take-me-back/app/"
REPO = "https://github.com/ashu0852/take-me-back"

def ac(lines):
    """Given/When/Then block as a list paragraph."""
    for k, v in lines:
        rich(doc.add_paragraph(style="List Bullet"), [("b", k + " "), v])

# ------------------------------------------------------------------ title block
t = doc.add_paragraph(); r = t.add_run("Take Me Back"); r.font.size = Pt(28); r.bold = True; r.font.color.rgb = INK
s = doc.add_paragraph(); r = s.add_run("Retrace the exact road you came on, in Google Maps"); r.font.size = Pt(14); r.font.color.rgb = MUTED
s = doc.add_paragraph(); r = s.add_run("Product Requirements Document  ·  Concept, not affiliated with Google"); r.font.size = Pt(9.5); r.font.color.rgb = BLUE; r.bold = True

meta = [
    ("Author", "Ashutosh Singh"),
    ("Status", "Draft v3 · ready for Problem Review"),
    ("Last updated", "10 Dec 2026"),
    ("Product area", "Google Maps · Navigation · India first"),
    ("Try it", [("l", "Live prototype (opens in any browser, no install)", PROTO)]),
    ("Source", [("l", "GitHub: prototype code, screenshots, evidence sheet", REPO)]),
    ("Reviewers", "Eng lead: TBD · UX: TBD · UX Research: TBD · Privacy: TBD · Trust & Safety: TBD"),
    ("Approvals", "☐ Product   ☐ Engineering   ☐ Privacy   ☐ Legal   ☐ Accessibility"),
]
mt = doc.add_table(rows=0, cols=2); mt.style = "Table Grid"
for k, v in meta:
    c = mt.add_row().cells; c[0].text = ""; rr = c[0].paragraphs[0].add_run(k); rr.bold = True; rr.font.size = Pt(9.5); shade(c[0], "F1F3F4")
    c[1].text = ""; rich(c[1].paragraphs[0], v if isinstance(v, list) else [v])
    for run in c[1].paragraphs[0].runs: run.font.size = Pt(9.5)
for row in mt.rows: row.cells[0].width = Inches(1.4); row.cells[1].width = Inches(5.2)
doc.add_paragraph()

H(2, "Contents")
toc = ["TL;DR", "1. Objective", "2. Background and problem", "3. Users and Critical User Journeys", "4. Goals and non-goals",
       "5. User stories and acceptance criteria", "6. Functional requirements", "7. Non-functional requirements", "8. Design",
       "9. Edge cases and error states", "10. How it will be built", "11. Instrumentation", "12. Success metrics and experiment",
       "13. Impact", "14. Competitive landscape", "15. Privacy, legal, safety and accessibility", "16. Rollout plan",
       "17. Launch checklist", "18. Caveats and limitations", "19. Risks and pre-mortem", "20. Dependencies and open questions",
       "21. Validation plan", "22. FAQ", "Appendices"]
half = (len(toc) + 1) // 2
tt = doc.add_table(rows=1, cols=2); a, b = tt.rows[0].cells; a.text = b.text = ""
for i, x in enumerate(toc):
    cell = a if i < half else b
    p = cell.paragraphs[0] if not cell.paragraphs[0].text else cell.add_paragraph()
    rr = p.add_run(x); rr.font.size = Pt(9.5)
doc.add_paragraph()

# ------------------------------------------------------------------ TL;DR
H(1, "TL;DR")
callout([("b", "Problem. "), "On village roads, new layouts and trek routes, Google Maps often doesn't know the road, so people reach a place by asking locals. Getting back is the same problem in reverse, and Maps can't help: \"directions home\" plans a fresh route, not the road you just took.\n\n",
         ("b", "Proposal. "), "A one-tap ", ("b", "Track me"), " that records the road you actually take, and a ", ("b", "Take me back"), " button that guides you along that same road in reverse, with your own landmarks read back and a warning if you stray.\n\n",
         ("b", "Why Google, why now. "), "Timeline already stores routes on the device (since Dec 2024). 320 people asked for this on Google's own help forum. Apple shipped a watch-only version in 2022.\n\n",
         ("b", "Ask. "), "Approval to run a 10-rider field test and a dogfood build (Section 21), then a staged India launch behind a flag (Section 16)."], fill="E8F0FE")
figure("0-storyboard.jpg", "Figure 1. The whole flow in five screens, in today's Google Maps design (working prototype, demo trip on a real road south-west of Pune)", width=6.6)

# ------------------------------------------------------------------ 1 Objective
H(1, "1. Objective")
P("Get anyone who has travelled off the mapped network back to where they started, along the road they actually took, with one tap and without relying on the base map or mobile data.")

# ------------------------------------------------------------------ 2 Background
H(1, "2. Background and problem")
H(2, "2.1 What happens today")
bullets([
    [("b", "Navigation replans. "), "Asking for directions back gives the fastest route Maps knows, which may not be the road you came on, and may be the very road that misled you."],
    [("b", "Timeline is a diary, not navigation. "), ("l", "Timeline", "https://support.google.com/maps/answer/14169818"), " records where you went, but you can only look at it afterwards; you can't navigate along it."],
    [("b", "Rural roads are thin on the map. "), "A government official told ", ("l", "ThePrint", "https://theprint.in/india/govts-ambitious-country-roads-project-name-digitally-code-every-road-in-indias-6-lakh-villages/2963810/"), " that commercial maps largely stop tracking roads once they enter village settlements. India has about 6 lakh villages."],
])
H(2, "2.2 Evidence that users want this")
table(["Signal", "What it shows", "Strength"], [
    [[("l", "Google Maps Community: \"How can I reverse my route?\"", "https://support.google.com/maps/thread/14807989/how-can-i-reverse-my-route?hl=en")], "320 people clicked \"I have the same question\" (2019). A reply: \"an incredibly common use case… should be a one button press\". Thread locked; nothing shipped.", "Strong"],
    [[("l", "Apple Watch Backtrack", "https://support.apple.com/en-gw/guide/watch/apd25bfcec3f/watchos")], ["Apple built breadcrumb retracing in 2022, so a major platform judged the need real. Users ", ("l", "complain", "https://forums.macrumors.com/threads/lost-how-to-use-backtrack-on-apple-watch-to-retrace-your-steps.2364129/page-4"), " it has no map and must be started by hand."], "Strong"],
    [[("l", "Team-BHP: \"When Google Maps takes you to the road less travelled\"", "https://www.team-bhp.com/forum/travelogues/188649-when-google-maps-takes-you-road-less-travelled-3.html")], "Indian drivers sent down village lanes, told by villagers to turn back.", "Medium"],
    [[("l", "DIYnot forum: \"Google Maps: Retrace Journey\"", "https://www.diynot.com/diy/threads/google-maps-retrace-journey.536895/")], "\"Go home\" doesn't offer the route people came in on; workaround is adding waypoints by hand.", "Medium"],
    [[("l", "Paid apps: Retrace AR", "https://apps.apple.com/us/app/retrace-ar/id1085848459"), ", ", ("l", "tripReturn", "https://apps.apple.com/bn/app/tripreturn/id852915831")], "People pay $0.99 for this today.", "Medium"],
    [[("l", "Medium: designer's \"Backtrack\" concept for Maps", "https://medium.com/@workforjaskaran14/lost-your-way-home-i-redesigned-google-maps-to-find-your-way-back-0c3622998d56")], "Others feel the need. This PRD goes further: India focus, working prototype, build plan, metrics and rollout.", "Medium"],
], widths=[2.3, 3.4, 0.9])
callout([("b", "Still to collect: "), "10 Reddit and X posts (search links are in the evidence sheet). Reddit and X block automated reading, so these will be added by hand."])

H(2, "2.3 Why now")
bullets([
    [("b", "Data is already on the device. "), "Since Dec 2024 Timeline is stored on the phone (", ("l", "Google support", "https://support.google.com/maps/answer/14169818"), "), so no new server data is needed."],
    [("b", "India-first roadmap. "), "Google already ships India-specific Maps features like two-wheeler mode and flyover alerts (", ("l", "Google India blog", "https://blog.google/intl/en-in/products/explore-communicate/google-maps-in-india-supercharged-with-gemini-and-new-india-first-features/"), ")."],
    [("b", "Safety. "), "After the ", ("l", "Bareilly bridge deaths (Nov 2024)", "https://gizmodo.com/three-men-die-after-google-maps-reportedly-told-them-to-drive-over-an-unfinished-bridge-2000530998"), ", guiding people on unverified roads is a known risk. Retracing a road the user drove safely an hour ago is lower risk than a new route."],
])

# ------------------------------------------------------------------ 3 Users & CUJs
H(1, "3. Users and Critical User Journeys")
P(("i", "Google teams describe products through a small set of Critical User Journeys (CUJs) and measure each one's health ("), ("l", "Mind the Product", "https://www.mindtheproduct.com/product-development-and-ux-critical-user-journeys/"), ("i", ", "), ("l", "Google SRE", "https://sre.google/resources/practices-and-processes/product-focused-reliability-for-sre/"), ("i", "). The personas below are hypotheses to test in Section 21."))
table(["#", "Critical User Journey", "Who", "Pain today"], [
    ["CUJ 1", "Ride to a village the map doesn't fully know, then return home the same way", "Two-wheeler rider visiting relatives, sites or customers", "Asks locals again on the way back, often after dark"],
    ["CUJ 2", "Drive to a fort, waterfall or trailhead with weak signal, then get back to the highway", "Weekend driver or trekker", "No signal to replan; the map's road may not exist"],
    ["CUJ 3", "Return to a site visited once before, next week", "Field worker: sales, survey, agri, delivery", "No way to save a road that works"],
    ["CUJ 4", "Walk back through unfamiliar lanes to the hotel or parked car", "Tourist", "Map draws lanes badly; fastest route ≠ the safe one they walked"],
], widths=[0.6, 2.4, 1.8, 1.8])

# ------------------------------------------------------------------ 4 Goals
H(1, "4. Goals and non-goals")
gt = doc.add_table(rows=1, cols=2); gt.style = "Table Grid"
g, n = gt.rows[0].cells
shade(g, "E6F4EA"); shade(n, "FCE8E6"); g.text = n.text = ""
rich(g.paragraphs[0], [("b", "Goals")]); rich(n.paragraphs[0], [("b", "Non-goals (v1)")])
for x in ["Return a user to their start along the road they came, with one tap.", "Work on roads the base map does not have.", "Work with no mobile data.", "Keep recordings on the device unless the user chooses to share."]:
    g.add_paragraph(x, style="List Bullet")
for x in ["Not a hiking or fitness tracker (no stats, no social feed).", "Not a replacement for normal navigation on mapped roads.", "No base-map edits from a single trip.", "No multi-stop trip planning or sharing a road with others in v1."]:
    n.add_paragraph(x, style="List Bullet")
doc.add_paragraph()

# ------------------------------------------------------------------ 5 User stories
H(1, "5. User stories and acceptance criteria")
P(("i", "Written as Given / When / Then so engineering and QA can turn each one into a test. Numbers are proposed thresholds, to be tuned in the field test."))
stories = [
    ("US-1  Start recording in one tap (P0)", "As a rider leaving the main road, I want to start recording in one tap, so I don't have to plan anything before I go.", [
        ("Given", "Maps is open on Explore or in navigation,"),
        ("When", "I tap Track me and choose Start,"),
        ("Then", "recording starts within 2 seconds, a 'Recording your road' banner is shown, and a persistent notification appears while Maps is in the background."),
        ("And", "no destination is asked for."),
    ]),
    ("US-2  Record the real road (P0)", "As a rider, I want the road I actually take to be saved, even where the map has no road.", [
        ("Given", "recording is on,"),
        ("When", "I move along any path, mapped or not,"),
        ("Then", "fixes with accuracy worse than 35 m are dropped, points closer than 4 m are merged, and the drawn line stays within 15 m of my true path on at least 95% of its length (measured against a reference GPS logger)."),
        ("And", "the line is kept if the app is closed or the phone restarts mid-trip."),
    ]),
    ("US-3  Add a landmark (P1)", "As a rider, I want to note 'left at the Hanuman temple', so I can recognise the turn on the way back.", [
        ("Given", "recording is on,"),
        ("When", "I tap Landmark and type, pick a suggestion or speak,"),
        ("Then", "the note is pinned at my current position in under 1 second, and shown on the map."),
    ]),
    ("US-4  Arrive and review (P0)", "As a rider who has arrived, I want to see the road I took before I head back.", [
        ("Given", "I have recorded at least 50 m,"),
        ("When", "I tap Arrived,"),
        ("Then", "recording stops, and I see the whole road, its length, time by bike, car and walk, and the number of landmarks, with Start, Save road and Landmarks buttons."),
        ("And", "if I recorded less than 50 m, Arrived explains that there is nothing to retrace yet."),
    ]),
    ("US-5  Take me back (P0)", "As a rider, I want Maps to guide me home along the same road.", [
        ("Given", "a recorded road,"),
        ("When", "I tap Start,"),
        ("Then", "guidance starts within 2 seconds, shows the reversed road in the navigation layout, and updates the arrow, distance left and ETA on every fix."),
        ("And", "each landmark is announced 150 m before it, with the note that left and right are swapped on the way back."),
        ("And", "the trip ends with 'You're back where you started' when I am within 30 m of the start."),
    ]),
    ("US-6  Warn me when I stray (P0)", "As a rider who missed a turn, I want to know at once.", [
        ("Given", "Take me back is running,"),
        ("When", "I am more than 40 m from the recorded road for 3 fixes in a row,"),
        ("Then", "the banner turns red, says how far off I am, and a dotted line points to the nearest point of the road."),
        ("And", "when I am back within 25 m, the red state clears and guidance resumes from that point (no restart from the beginning)."),
    ]),
    ("US-7  Save a road for later (P1)", "As a field worker, I want to reuse a road next week.", [
        ("Given", "a finished recording,"),
        ("When", "I tap Save road,"),
        ("Then", "it appears under 'Your saved roads' with date, length and landmark count, and can be started again from there."),
        ("And", "I can delete one road or all roads, and deleted roads are gone from the device at once."),
    ]),
    ("US-8  Works without data (P1)", "As a trekker, I want this to work where there is no signal.", [
        ("Given", "no mobile data during the return,"),
        ("When", "I tap Start,"),
        ("Then", "guidance, the road line, landmarks and the off-road warning all work from GPS alone; only base-map tiles that were never cached may be blank."),
    ]),
]
for title_, story, crit in stories:
    H(3, title_)
    P(("i", story))
    ac(crit)

# ------------------------------------------------------------------ 6 Requirements
H(1, "6. Functional requirements")
P(("i", "P0 = must have for launch · P1 = should have · P2 = later. The last column shows what the "), ("l", "prototype", PROTO), ("i", " already does."))
table(["Pri", "Requirement", "Acceptance criteria", "Prototype"], [
    [[("b", "P0")], "One-tap Track me from Explore and from navigation", "US-1", "✅"],
    [[("b", "P0")], "Record a clean track, mapped or unmapped", "US-2", "✅"],
    [[("b", "P0")], "Arrive and review the recorded road", "US-4", "✅"],
    [[("b", "P0")], "Take me back along the reversed track", "US-5", "✅"],
    [[("b", "P0")], "Off-road warning with rejoin line", "US-6", "✅"],
    [[("b", "P0")], "Recording survives app close and phone restart", "US-2", "—"],
    [[("b", "P0")], "On-device by default, delete anytime", "Nothing uploaded without an explicit opt-in; delete one or all", "✅ (local only)"],
    [[("b", "P1")], "Landmarks with swapped left/right hint", "US-3, US-5", "✅"],
    [[("b", "P1")], "Save and reuse a road", "US-7", "✅"],
    [[("b", "P1")], "Offline guidance", "US-8", "—"],
    [[("b", "P1")], "Voice prompts in Hindi, Marathi, Kannada, Tamil, Telugu, Bengali", "Prompts and landmark read-back in the device language", "—"],
    [[("b", "P1")], "Turn-by-turn from the track's own shape", "Turns over 35° are announced as 'turn left/right' 100 m ahead", "—"],
    [[("b", "P2")], "Auto-suggest Track me", "Prompt once when the user leaves mapped roads (top complaint about Apple's Backtrack)", "—"],
    [[("b", "P2")], "Share a missing road", "Opt-in, per road, sent to map editing for review", "—"],
    [[("b", "P2")], "Wear OS and Android Auto", "Same guidance on the watch and car screen", "—"],
], widths=[0.5, 2.3, 2.9, 0.9])

# ------------------------------------------------------------------ 7 NFRs
H(1, "7. Non-functional requirements")
table(["Area", "Requirement (proposed target)", "How we check"], [
    ["Battery", "Recording adds no more than 6% battery per hour on a mid-range Android phone, screen off", "Lab drain test on 3 reference devices"],
    ["Accuracy", "Track within 15 m of truth on 95% of length; return ends within 30 m of start on 90% of trips", "Field test against a reference GPS logger"],
    ["Latency", "Start and Arrived respond in under 2 s; position updates at least once a second while moving", "Automated UI tests"],
    ["Storage", "Under 1 MB per hour of recording after simplification; old roads auto-deleted after the retention period", "Unit tests on the store"],
    ["Offline", "All guidance works with data off", "Airplane-mode test runs"],
    ["Low-end devices", "Works on Android Go devices with 2 GB RAM", "Device lab"],
    ["Reliability", "Recording survives process death and reboot on 99% of test runs", "Chaos tests (kill app mid-trip)"],
    ["Accessibility", "TalkBack labels on every control; 48 dp touch targets; colour is never the only signal (red banner also changes icon and text)", "Accessibility review"],
    ["Localisation", "All strings translatable; distances in km/m; works in right-to-left languages for later markets", "i18n review"],
], widths=[1.2, 3.4, 2.0])

# ------------------------------------------------------------------ 8 Design
H(1, "8. Design")
P("The concept is built on the Google Maps Android app as it looks today (Dec 2026). Colours, type (Google Sans), icons and layout were matched to screenshots of the live app: the green map, the 'Ask Maps' chip row, the teal Directions button, the teal navigation banner with its 'Then' strip, the round side buttons, Report, and the ETA sheet. Take Me Back adds one chip and reuses every other pattern, so there is nothing new to learn.")
figure("0b-compare.jpg", "Figure 2. Today's Google Maps (left, screenshot from my phone) and the same screen with Take Me Back (right)", width=5.4)
H(2, "8.1 Design principles")
bullets([
    [("b", "One tap, no planning. "), "No destination, no settings before the trip."],
    [("b", "Reuse Maps patterns. "), "The banner, 'Then' strip, ETA sheet and Directions layout are the ones users already know."],
    [("b", "Honest wording. "), "'The road you came on', never 'recommended route'."],
    [("b", "The user's words win. "), "Landmarks are in the user's own language and words; Maps does not rename them."],
])
H(2, "8.2 Screens")
P("Numbered callouts explain each decision.")
for f, cap in [("1-explore.jpg", "Figure 3. Entry point: a 'Track me' chip next to Ask Maps, introduced once by a tooltip"),
               ("2-recording.jpg", "Figure 4. Recording the road, with landmarks in the user's own words"),
               ("3-arrived.jpg", "Figure 5. Arrival: the road, its time and its landmarks, in the Directions layout"),
               ("4-nav.jpg", "Figure 6. Take me back: the same road in reverse, in the navigation layout"),
               ("5-offroad.jpg", "Figure 7. The off-road warning")]:
    figure(f, cap, width=5.6)

# ------------------------------------------------------------------ 9 Edge cases
H(1, "9. Edge cases and error states")
table(["Situation", "What the user sees", "Behaviour"], [
    ["Location permission off", "A sheet explaining why location is needed, with a button to settings", "No recording starts without permission; 'While using the app' is enough when the foreground notification is shown"],
    ["GPS weak or lost (tunnel, forest, dense lanes)", "'Weak GPS, still recording' chip", "Gap is bridged with a straight dashed segment and marked as uncertain on the way back"],
    ["App closed or phone restarts mid-trip", "Notification 'Still recording your road'; on reopen the trip continues", "Recording runs in a foreground service; points are written to disk every 10 s"],
    ["Phone battery under 15%", "'Battery low. Save your road now?'", "Offer to stop and save; guidance switches to a lower sampling rate"],
    ["User forgets to tap Arrived and drives home on another road", "On return, 'You seem to be back. End this road?'", "Auto-stop suggestion after 15 min stationary or when near the start"],
    ["The road out was a loop (start and end close together)", "Choice: 'Retrace the loop' or 'Go straight to start'", "Default to retrace; straight option only if Maps has a mapped road"],
    ["Retraced road is one-way in reverse (city streets)", "'This part may be one-way. Maps suggests this detour'", "Where the base map knows a one-way rule, use a short mapped detour, then rejoin the recorded road"],
    ["Road now blocked (flood, gate, closed bridge)", "Report button; 'Find another way' with normal navigation", "Never forces the user down the recorded road"],
    ["User starts Take me back far from the road's end", "'You're 2 km from your road. Navigate to where it ends?'", "Normal navigation to the nearest point of the recorded road, then hand over"],
    ["Very long recording (over 6 hours or 300 km)", "Hint to save and start a new road", "Simplify older parts more strongly to stay within storage budget"],
    ["Recorded while walking, returning by bike (or the other way)", "Mode tabs on the Arrived screen", "ETA changes; guidance is the same road"],
    ["Night", "Dark theme; landmark prompts read out louder and earlier", "Same guidance; safety copy reminds users to stop before using the phone"],
], widths=[1.8, 2.3, 2.5])

# ------------------------------------------------------------------ 10 How it will be built
H(1, "10. How it will be built")
P(("i", "A proposal from outside Google. Component names below are public Android and iOS APIs; how Maps is built inside is not public, so the internal pieces are described by what they need to do."))
H(2, "10.1 Architecture")
table(["Component", "What it does", "Built on"], [
    ["Recorder", "Collects location fixes, filters noise, writes points to disk", "Android: FusedLocationProviderClient inside a foreground service of type 'location'. iOS: Core Location with background location updates"],
    ["Track store", "Keeps recorded roads and landmarks, encrypted, on the device", "The same on-device store Timeline uses since Dec 2024; a local encrypted database as fallback"],
    ["Track cleaner", "Removes spikes, simplifies the line, snaps to known roads where they exist", "Accuracy and speed filters, Ramer–Douglas–Peucker simplification, map matching (HMM, as in Newson and Krumm 2009) only where a mapped road is within 15 m"],
    ["Reverser", "Turns the recorded road into a return route", "Reverse point order; derive turns from heading changes over 35°; swap left/right on landmark hints"],
    ["Guidance engine", "Finds where the user is on the road and what comes next", "Project each fix onto the nearest segment within a moving window; distance left from cumulative length; off-road state with 40 m enter, 25 m exit, 3-fix hysteresis"],
    ["Navigation UI", "Shows banner, ETA sheet, off-road state", "Existing Maps navigation components (banner, 'Then' strip, ETA sheet, recenter)"],
    ["Voice", "Speaks turns and landmarks", "Existing Maps voice guidance with on-device text to speech in the user's language"],
    ["Offline tiles", "Keeps the map visible with no data", "When recording starts on data, cache tiles in a 500 m corridor around the road as it is recorded"],
    ["Telemetry", "Counts usage and success, never the road itself", "Existing Maps logging with the events in Section 11, aggregated and without coordinates"],
], widths=[1.3, 2.4, 2.9])
H(2, "10.2 Data model")
table(["Object", "Fields"], [
    ["Road", "id, created_at, name (optional), mode (walk / two-wheeler / car), length_m, duration_s, points[], landmarks[], saved (bool), expires_at"],
    ["Point", "lat, lng, accuracy_m, timestamp, speed, uncertain (bool, for GPS gaps)"],
    ["Landmark", "id, point index, text, language, created_at, source (typed / suggested / voice)"],
], widths=[1.3, 5.3])
H(2, "10.3 What the prototype proves and what it doesn't")
table(["Already proven in the prototype", "Still needed for production"], [
    [["Recording, filtering and drawing a road; reversal; guidance with distance and ETA; off-road warning and rejoin line; landmarks; saving roads; the full UI in today's Maps design. ", ("l", "Try it", PROTO), "."],
     "Background recording and process death; battery tuning; map matching; turn instructions from track shape; offline tiles; voice in Indian languages; iOS; accessibility pass; privacy review."],
], widths=[3.3, 3.3])
H(2, "10.4 Team and milestones (rough estimate)")
P(("i", "A sizing for planning, not a commitment. Real numbers come from the engineering lead after the design review."))
table(["Milestone", "Scope", "Rough time"], [
    ["M0 Design review", "This PRD, UX flows, privacy design doc, eng design doc", "3 weeks"],
    ["M1 Recorder + store", "Background recording, filters, encrypted store, delete", "6 weeks"],
    ["M2 Guidance", "Reverser, guidance engine, off-road state, ETA", "6 weeks (parallel with M1 after week 3)"],
    ["M3 Dogfood", "Internal build in Bengaluru and Pune; battery and accuracy tuning", "4 weeks"],
    ["M4 Field-ready", "Landmarks, voice in 3 languages, offline tiles, accessibility", "6 weeks"],
    ["M5 Trusted testers → beta", "See Section 16", "8 to 12 weeks"],
], widths=[1.6, 3.3, 1.7])
P(("b", "Team: "), "1 PM, 1 UX designer, 1 UX researcher (part time), 3 Android engineers, 1 iOS engineer (from M4), 1 navigation engineer, 1 data scientist (part time), plus privacy, legal and accessibility reviewers.")

# ------------------------------------------------------------------ 11 Instrumentation
H(1, "11. Instrumentation")
P("Events are counted, never the road itself. No coordinates or landmark text leave the device.")
table(["Event", "When", "Properties (no location)"], [
    ["track_me_tapped", "User taps the chip", "entry point (Explore / navigation / suggestion)"],
    ["recording_started", "Recording begins", "mode, on mapped road (y/n), online (y/n)"],
    ["landmark_added", "Landmark saved", "source (typed / suggested / voice)"],
    ["recording_ended", "Arrived or stop", "length bucket, duration bucket, % unmapped, ended by (user / auto)"],
    ["take_me_back_started", "Start tapped", "from (arrived / saved road), online (y/n)"],
    ["off_road_entered / off_road_cleared", "Off-road state changes", "distance bucket, seconds to recover"],
    ["return_completed", "Within 30 m of start", "% of road completed, number of off-road events"],
    ["return_abandoned", "Exit before the start", "% completed, reason if given"],
    ["road_saved / road_deleted", "Save or delete", "count of saved roads bucket"],
    ["post_trip_rating", "After a return", "1 to 5"],
], widths=[2.0, 1.6, 3.0])

# ------------------------------------------------------------------ 12 Metrics
H(1, "12. Success metrics and experiment")
P(("i", "Organised with Google's HEART framework ("), ("l", "Rodden, Hutchinson and Fu, Google Research", "https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/"), ("i", "). Targets are proposals to validate, not research findings."))
table(["HEART", "Goal", "Signal", "Metric (proposed)"], [
    ["Happiness", "Users trust it to get them home", "Post-trip rating", "CSAT ≥ 4.3 / 5 after a return trip"],
    ["Engagement", "Used when needed", "Return trips started", "Take me back trips per week (north star)"],
    ["Adoption", "Found by the right users", "Track me starts off mapped roads", "% of off-network trips with Track me on"],
    ["Retention", "Comes back next time", "Repeat use", "% of users who use it again within 60 days"],
    ["Task success", "Actually gets them back", "Trip end point; off-road recoveries", "≥ 90% end within 30 m of start; ≥ 80% of off-road warnings recovered within 2 min"],
], widths=[1.0, 1.7, 1.8, 2.1])
P(("b", "North star: "), "completed Take me back trips per week. It only grows when people both record and actually make it home.")
P(("b", "Guardrails (must not get worse): "), "battery per hour of recording; Maps crash rate; navigation session length and rating for users in the test group; support contacts about wrong guidance; uninstalls.")
H(2, "12.1 Experiment design")
bullets([
    "Randomised by user in the India beta: treatment sees the Track me chip and tooltip; control sees today's Maps.",
    "Primary metric: share of users with at least one off-network trip who complete a return trip in 28 days.",
    "Secondary: Maps 28-day retention among two-wheeler mode users; navigation CSAT.",
    "Guardrails as above, with automatic stop if crash rate or battery complaints rise beyond agreed limits.",
    "Run until the primary metric reaches the sample size the data scientist sets for a 95% confidence level; no early peeking calls.",
])

# ------------------------------------------------------------------ 13 Impact
H(1, "13. Impact")
table(["Who", "Expected impact", "How we'd know"], [
    ["Riders and drivers off the map", "Get home on a road they know works, without asking around, with or without data", "Task success, CSAT, return trips per week"],
    ["Field workers", "Reuse roads to sites; less time lost finding the way", "Saved-road reuse rate"],
    ["Google Maps", "A reason to open Maps where it is weakest today (unmapped rural roads), which builds trust in the places Maps is growing", "Retention of two-wheeler mode users in the test group; navigation sessions started off-network"],
    ["Map quality (P2, opt-in only)", "Shared roads show where the map is missing roads, at no extra cost", "Opt-in share rate; roads accepted by map editing"],
    ["Safety", "Fewer people guided onto unknown or unsafe new routes when returning", "Reports of wrong guidance on return trips"],
], widths=[1.6, 3.0, 2.0])
H(2, "13.1 How to size it")
P("The size of the opportunity is a funnel. The inputs are internal Maps data, so this PRD gives the formula, not a made-up number:")
callout([("b", "Weekly return trips = "), "Maps users in India  ×  share who take at least one trip off mapped roads a week  ×  share of those who come back the same way  ×  adoption of Track me"], fill="F1F3F4")
P("The field test (Section 21) measures the last two terms for one city. Maps data gives the first two.")
H(2, "13.2 What could get worse")
bullets([
    "Battery: background recording costs power. Guardrail metric, adaptive sampling.",
    "Clutter: one more chip in a busy row. The chip can be moved into the Directions sheet if it hurts other chips' taps.",
    "Trust: if guidance fails once on a dark village road, users may blame Maps as a whole. Hence the strict accuracy bar before launch.",
])

# ------------------------------------------------------------------ 14 Competitive
H(1, "14. Competitive landscape")
table(["Product", "Retraces the exact road?", "Gap"], [
    [[("l", "Google Maps", "https://www.google.com/maps")], "No", "Timeline is after the fact; navigation always replans"],
    [[("l", "Apple Watch Backtrack", "https://support.apple.com/en-gw/guide/watch/apd25bfcec3f/watchos")], "Yes", "Watch only; no map; must be started manually"],
    [[("l", "OsmAnd", "https://osmand.net/docs/user/plugins/trip-recording/")], "Yes (reverse track)", "Buried in a plugin; enthusiasts only"],
    [[("l", "Retrace AR", "https://apps.apple.com/us/app/retrace-ar/id1085848459")], "Yes", "Paid, iOS only, small"],
    [[("l", "Mappls (MapmyIndia)", "https://about.mappls.com/app")], "Not found", "Developer tracking SDK only"],
    [[("l", "Google My Tracks (closed 2016)", "https://en.wikipedia.org/wiki/My_Tracks")], "Recorded tracks", "Separate hobbyist app, shut down 30 Apr 2016"],
], widths=[2.0, 1.4, 3.2])
callout([("b", "Why this isn't My Tracks again: "), "My Tracks was a separate app for people who like recording tracks. Take Me Back is one button inside the navigation people already use, built for the moment they need it, on data Maps already keeps."])

# ------------------------------------------------------------------ 15 Privacy etc.
H(1, "15. Privacy, legal, safety and accessibility")
table(["Area", "Position"], [
    ["Privacy", "Recordings stay on the device, like Timeline. A clear indicator and notification while recording. Delete per road or all at once. Default retention 30 days for unsaved roads (open question). Sharing is opt-in per road. Telemetry has no coordinates or landmark text."],
    ["India data law", ["Design follows the purpose-limitation and consent ideas of India's ", ("l", "Digital Personal Data Protection Act, 2023", "https://en.wikipedia.org/wiki/Digital_Personal_Data_Protection_Act,_2023"), ": data used only to guide the user back, consent before any sharing. Legal to confirm."]],
    ["Legal / liability", "Guidance only along a road the user just travelled. Copy says 'the road you came on', never 'recommended route'. Never suggests new unmapped roads. Terms note that recorded roads are not verified by Google."],
    ["Safety", "Off-road warning at 40 m; works without data; one-way and closure handling (Section 9); no typing prompts while moving (voice or suggestions only above walking speed)."],
    ["Shared phones", "Recorded roads are visible to anyone using the phone. Saved roads can be hidden behind the device lock, and Incognito mode disables recording."],
    ["Accessibility", "Full TalkBack support, voice-first landmark entry, high-contrast banner states, no colour-only signals."],
], widths=[1.4, 5.2])

# ------------------------------------------------------------------ 16 Rollout
H(1, "16. Rollout plan")
P("Shipped behind a server-side flag so it can be turned up, down or off without an app release.")
table(["Phase", "Who", "Size", "Go / no-go to next phase"], [
    ["0. Field test", "10 riders outside Pune with the prototype (Section 21)", "10", "≥ 6 of 10 would use it monthly; ≥ 8 of 10 returns within 30 m"],
    ["1. Dogfood", "Googlers in Bengaluru and Pune", "Hundreds", "No P0 bugs; ≥ 90% of returns within 30 m; battery within target"],
    ["2. Trusted testers", "Two-wheeler riders in Maharashtra and Karnataka", "~500", "CSAT ≥ 4.0; no safety incidents; privacy review passed"],
    ["3. India beta (A/B)", "Android two-wheeler mode users, 1% → 5% → 20%", "Experiment", "Primary metric up with guardrails flat (Section 12.1)"],
    ["4. India GA", "All Android users in India, then iOS", "100%", "Launch review sign-off; support ready in Indian languages"],
    ["5. Next markets", "Markets with many two-wheelers and thinly mapped rural roads (to be chosen from Maps data)", "Per market", "Local language voice; legal review per country"],
], widths=[1.2, 2.3, 0.9, 2.2])
H(2, "16.1 Safety nets")
bullets([
    [("b", "Kill switch: "), "the flag turns the feature off for everyone within minutes; recorded roads stay on the device and can still be deleted."],
    [("b", "Staged percentages "), "with a 7-day hold at each step to watch crash rate and battery."],
    [("b", "Rollback rule: "), "any confirmed safety incident caused by return guidance pauses the rollout until reviewed."],
])
H(2, "16.2 Go-to-market")
bullets([
    "In-app: one-time tooltip on the chip (as in the prototype) for users who leave mapped roads; no push notifications.",
    "Help Center article and a short video in Hindi and English; Google India blog post at GA.",
    "Support team briefed with the edge cases in Section 9.",
    "Local Guides community invited to try it first in Phase 2.",
])

# ------------------------------------------------------------------ 17 Launch checklist
H(1, "17. Launch checklist")
table(["Review", "Owner", "Status"], [
    ["Privacy design review", "Privacy", "☐"], ["Security review (on-device store, encryption)", "Security", "☐"],
    ["Legal review (liability copy, DPDP Act)", "Legal", "☐"], ["Accessibility review", "Accessibility", "☐"],
    ["Localisation (6 Indian languages)", "i18n", "☐"], ["Battery and performance sign-off", "Eng", "☐"],
    ["Reliability (process death, reboot)", "Eng / SRE", "☐"], ["Experiment plan and guardrails", "Data science", "☐"],
    ["Help Center and support readiness", "Support", "☐"], ["Comms plan", "Marketing", "☐"],
], widths=[3.6, 1.8, 1.2])

# ------------------------------------------------------------------ 18 Caveats
H(1, "18. Caveats and limitations")
P("What this PRD and prototype do not prove, stated plainly:")
bullets([
    [("b", "It is a concept from outside Google. "), "It has no access to Maps usage data, internal architecture or cost numbers. Targets and estimates are proposals."],
    [("b", "Demand evidence is directional. "), "320 forum votes, competitor features and forum stories show the need exists. They don't show how many people would use it; the field test and Maps data must answer that."],
    [("b", "The prototype simulates movement. "), "On a laptop the ride is simulated along real roads (OSRM routing on OpenStreetMap). Real GPS in dense lanes, battery drain and background recording are not tested yet."],
    [("b", "The map in the prototype is OpenStreetMap, "), "recoloured to look like Google Maps. It is not Google's map data."],
    [("b", "Retracing is not always the best way back. "), "If the outbound road was a mistake, retracing repeats it. The design offers normal navigation when Maps knows a better road (open question 2)."],
    [("b", "GPS limits. "), "Under heavy tree cover, in narrow lanes between tall buildings and in tunnels, accuracy can be worse than the 40 m warning threshold, so false warnings are possible."],
    [("b", "Personas are hypotheses. "), "They have not been tested with research yet."],
])

# ------------------------------------------------------------------ 19 Risks
H(1, "19. Risks and pre-mortem")
table(["Risk", "Likelihood", "Mitigation"], [
    ["Battery drain makes users turn it off", "Medium", "Adaptive sampling; battery guardrail; stop-and-save prompt at 15%"],
    ["Low frequency of need, so users forget it exists", "High", "Lives inside Maps, not a separate app; P2 auto-suggest when leaving mapped roads"],
    ["GPS drift causes false off-road warnings", "Medium", "3-fix hysteresis, 40 m threshold tuned on real trips"],
    ["Liability if a retraced road has become unsafe", "Low", "Only the user's own road; clear copy; Report and 'Find another way' always visible"],
    ["Privacy concern about recording location", "Medium", "On-device only, clear indicator, delete anytime, Incognito disables it"],
    ["Clutter in the chip row hurts other features", "Low", "Measure other chips' taps; fall back to the Directions sheet"],
], widths=[2.6, 1.0, 3.0])
H(2, "19.1 Pre-mortem: 'It's a year later and this failed. Why?'")
bullets([
    "Nobody found it: the chip was ignored and the moment of need is far from the moment of setup. → Auto-suggest is the most important P2; test it in dogfood.",
    "It worked in Pune but not in hill roads with switchbacks, where GPS jumps between bends. → Include hill routes in the field test.",
    "Users recorded but never tapped Start, because they remembered the way. → That's fine for safety, but track 'recorded, not used' so the metric isn't misread.",
])

# ------------------------------------------------------------------ 20 Dependencies & open questions
H(1, "20. Dependencies and open questions")
H(2, "20.1 Dependencies")
table(["Team", "What we need"], [
    ["Navigation", "Reuse of the banner, ETA sheet, voice guidance and off-route components"],
    ["Timeline / location platform", "Access to the on-device store and its delete and retention controls"],
    ["Offline maps", "Corridor tile caching while recording"],
    ["Map editing (P2)", "A path for opt-in shared roads to be reviewed"],
    ["Privacy, Legal, Accessibility", "Reviews in the launch checklist"],
], widths=[2.2, 4.4])
H(2, "20.2 Open questions")
bullets(["Should Track me start automatically when the user leaves mapped roads, or only suggest it?",
         "If Maps knows a faster road back, should it offer it, or always prefer the recorded road?",
         "How long should unsaved recordings be kept by default: 24 hours, 7 days or 30 days?",
         "Should landmarks be voice-first for two-wheeler riders, who can't type while riding?",
         "Is the entry point best as a chip on Explore, inside the Directions sheet, or both?"], style="List Number")

# ------------------------------------------------------------------ 21 Validation
H(1, "21. Validation plan")
bullets(["Ride it: record a real trip to a village outside Pune and back; film a 60-second demo.",
         "10 riders for one week: two-wheeler riders who often visit villages; 8-question survey before and after (in the evidence sheet).",
         "Include at least 2 hill or ghat routes and 2 night returns.",
         "Pass bar: ≥ 6 of 10 would use it monthly or more, and ≥ 8 of 10 returns end within 30 m of the start.",
         "Collect 10 Reddit or X posts using the prepared search links."], style="List Number")

# ------------------------------------------------------------------ 22 FAQ
H(1, "22. FAQ")
faq = [
    ("Why not just use Timeline?", "Timeline shows where you went after the fact. You can't navigate along it, and it isn't built for the moment you're standing at a village crossroads wanting to go back."),
    ("Why not just plan a route home?", "Navigation plans the fastest road Maps knows. Off the mapped network, that may not exist, may need data, or may be the road that misled you on the way in."),
    ("Doesn't Apple already do this?", "Backtrack is on the Apple Watch only, has no map and must be started by hand. Take Me Back is on the phone, inside the navigation people already use."),
    ("Is my location sent to Google?", "No. Roads stay on the phone unless you choose to share one."),
    ("Does it work without internet?", "Yes for guidance. The map background shows only for areas cached while you had data."),
    ("Why India first?", "Many two-wheelers, many villages with thinly mapped roads, and Google already ships India-first Maps features."),
]
for q, a_ in faq:
    p = doc.add_paragraph(); rr = p.add_run(q); rr.bold = True; p.paragraph_format.space_after = Pt(2)
    P(a_)

# ------------------------------------------------------------------ Appendix
H(1, "Appendix A. How this PRD follows Google practice")
bullets([
    [("b", "Header with status, reviewers and approvals, "), "including privacy and legal sign-off, which ", ("l", "Edo van Royen's review of Google's PRD template", "https://www.edovanroyen.com/p/the-ultimate-collection-of-prd-templates"), " calls out as its distinctive fields."],
    [("b", "Critical User Journeys "), "to define scope (", ("l", "Mind the Product", "https://www.mindtheproduct.com/product-development-and-ux-critical-user-journeys/"), ")."],
    [("b", "P0 / P1 / P2 priorities "), "with testable acceptance criteria."],
    [("b", "HEART metrics "), "(", ("l", "Google Research", "https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/"), ")."],
    [("i", "Google's internal template isn't public; this structure is built from the public sources above.")],
])
H(1, "Appendix B. Glossary")
table(["Term", "Meaning"], [
    ["Track me", "Start recording the road you take"], ["Take me back", "Guidance along the recorded road in reverse"],
    ["Off-road", "More than 40 m from the recorded road"], ["CUJ", "Critical User Journey"],
    ["HEART", "Happiness, Engagement, Adoption, Retention, Task success"], ["Fix", "One location reading from GPS"],
    ["Hysteresis", "Different thresholds to enter and leave a state, so it doesn't flicker"],
], widths=[1.6, 5.0])
H(1, "Appendix C. Links")
bullets([[("l", "Live prototype", PROTO)], [("l", "Source code, screenshots and evidence sheet on GitHub", REPO)]])
H(1, "Appendix D. Change log")
table(["Date", "Change"], [
    ["10 Dec 2026", "v1 draft: research, prototype, annotated designs"],
    ["10 Dec 2026", "v2: prototype and all screens rebuilt on the current Google Maps design, matched to real app screenshots"],
    ["10 Dec 2026", "v3: user stories with acceptance criteria, non-functional requirements, edge cases, build plan, instrumentation, impact, rollout, launch checklist, caveats, pre-mortem, FAQ; public prototype link"],
], widths=[1.4, 5.2])

out = os.path.join(D, "Take-Me-Back-PRD.docx")
doc.save(out); print(out)

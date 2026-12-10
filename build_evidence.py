"""Builds evidence.xlsx: the research log behind the Take Me Back PRD."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

EVIDENCE = [
    # (source, type, date, link, what it shows, strength, status)
    ("Google Maps Help Community: 'How can I reverse my route?'", "User demand (Google's own forum)", "Sep 2019",
     "https://support.google.com/maps/thread/14807989/how-can-i-reverse-my-route?hl=en",
     "320 people clicked 'I have the same question'. A reply calls it 'an incredibly common use case' that should be one button. Thread locked, no feature shipped.",
     "Strong", "Read in browser 2026-12-10"),
    ("Google Maps Help Community: 'Is there a way to trace a route on Google Maps?'", "User demand (Google's own forum)", "n/a",
     "https://support.google.com/maps/thread/131889523/is-there-a-way-to-trace-a-route-on-google-maps?hl=en",
     "Answer: not in a reliable way; Timeline sometimes reflects the journey, sometimes not.",
     "Medium", "Seen in search snippet; open to confirm count"),
    ("DIYnot forum: 'Google Maps: Retrace Journey'", "User demand (UK forum)", "n/a",
     "https://www.diynot.com/diy/threads/google-maps-retrace-journey.536895/",
     "User says 'go home' does not always offer the route they came in on; workaround is adding waypoints by hand.",
     "Medium", "Seen in search snippet; site blocks bots"),
    ("NewsBytes: 'Viral tweet highlights what's wrong with Google Maps'", "Social proof (X, India)", "n/a",
     "https://www.newsbytesapp.com/news/india/man-requests-google-maps-for-much-needed-feature/story",
     "Indian news story about a viral tweet requesting a Maps feature. NOT YET CONFIRMED that it is this feature: open and check.",
     "Unverified", "Could not read (403)"),
    ("Medium: 'Lost your way home? I redesigned Google Maps to find your way back'", "Prior concept by a designer", "n/a",
     "https://medium.com/@workforjaskaran14/lost-your-way-home-i-redesigned-google-maps-to-find-your-way-back-0c3622998d56",
     "Someone already published a 'Backtrack' concept for Google Maps. Shows the need is felt; also means our pitch must go further (India, working prototype, metrics).",
     "Medium", "Could not read (403); title only"),
    ("Apple Watch Compass: Backtrack", "Competitor validation", "2022 (watchOS 9)",
     "https://support.apple.com/en-gw/guide/watch/apd25bfcec3f/watchos",
     "Apple built a breadcrumb 'retrace your steps' feature, so a large platform judged the need real.",
     "Strong", "Apple support page"),
    ("MacRumors forum on Backtrack", "User feedback on competitor", "2022-2023",
     "https://forums.macrumors.com/threads/lost-how-to-use-backtrack-on-apple-watch-to-retrace-your-steps.2364129/page-4",
     "Users call it 'almost useless' without a map and want it always running; one says it saved them in a forest with no signal. Gap: no map, manual start.",
     "Medium", "Seen in search snippet"),
    ("Retrace AR (iOS, $0.99)", "Paid competitor", "n/a", "https://apps.apple.com/us/app/retrace-ar/id1085848459",
     "People pay for GPS tracing with return directions, offline.", "Medium", "App Store listing"),
    ("tripReturn (iOS, $0.99)", "Paid competitor", "n/a", "https://apps.apple.com/bn/app/tripreturn/id852915831",
     "Retrace steps to start or a stored location.", "Weak", "App Store listing"),
    ("find my way back now (iOS, $2.99)", "Paid competitor", "n/a", "https://apps.apple.com/app/id722136225",
     "Pointer back to a saved spot, no road trace.", "Weak", "App Store listing"),
    ("Track n Travel (iOS)", "Competitor", "n/a", "https://apps.apple.com/us/app/id1340220393",
     "Saves tracked routes; navigate back to a point on them.", "Weak", "App Store listing"),
    ("OsmAnd trip recording + reverse track", "Competitor (free)", "current", "https://osmand.net/docs/user/plugins/trip-recording/",
     "Closest full solution today, but buried in a plugin; few mainstream users will find it.", "Strong", "Docs"),
    ("GetBack GPS (Android, open source)", "Competitor (free)", "n/a", "https://f-droid.org/en/packages/com.github.ruleant.getback_gps/",
     "Finds the way back to a stored point. Not the road.", "Weak", "F-Droid"),
    ("Google My Tracks (discontinued 2016)", "Google history", "2009-2016", "https://en.wikipedia.org/wiki/My_Tracks",
     "Google itself once shipped a GPS track recorder, then shut it down. Precedent, and the obvious question: why would it work now?",
     "Strong", "Wikipedia"),
    ("Google Maps Timeline moved on-device", "Google platform fact", "Dec 2024", "https://support.google.com/maps/answer/14169818",
     "Timeline now lives on the phone only. The route data a 'Take me back' button needs already exists on-device, which also helps privacy.",
     "Strong", "Google support page"),
    ("Android Authority: Timeline web access ending", "Google platform fact", "2024",
     "https://www.androidauthority.com/google-maps-killing-timeline-web-access-3449017",
     "Only up to 90 days moved to device; older data deleted. Timeline is a diary, not navigation.", "Medium", "News"),
    ("ThePrint: plan to name and code every village road", "India market gap", "2025-2026",
     "https://theprint.in/india/govts-ambitious-country-roads-project-name-digitally-code-every-road-in-indias-6-lakh-villages/2963810/",
     "Official quoted: commercial maps largely stop tracking roads past highways into village settlements. India has about 6 lakh villages.",
     "Strong", "News"),
    ("Team-BHP: 'When Google Maps takes you to the road less travelled'", "India user stories", "various",
     "https://www.team-bhp.com/forum/travelogues/188649-when-google-maps-takes-you-road-less-travelled-3.html",
     "Drivers sent down village lanes; villagers tell them to go back. The 'ask locals' problem in users' words.",
     "Medium", "Seen in search snippet"),
    ("Bareilly bridge deaths, Nov 2024 (Gizmodo)", "Risk / safety context", "Nov 2024",
     "https://gizmodo.com/three-men-die-after-google-maps-reportedly-told-them-to-drive-over-an-unfinished-bridge-2000530998",
     "Three men died after following Maps onto an unfinished bridge. Shows the liability risk of guiding people on unverified roads, and why retracing a road you already drove safely is lower risk.",
     "Strong", "News"),
    ("Google India blog: India-first Maps features", "Google strategy fit", "2024-2025",
     "https://blog.google/intl/en-in/products/explore-communicate/google-maps-in-india-supercharged-with-gemini-and-new-india-first-features/",
     "Google ships India-first features (two-wheeler mode since 2017, flyover and narrow-road alerts). This idea fits that roadmap.",
     "Medium", "Google blog"),
]

COMPETITORS = [
    ("Google Maps", "No", "Timeline only (after the fact)", "Yes", "Free", "Huge", "https://www.google.com/maps"),
    ("Apple Watch Backtrack", "Yes", "No map, compass only", "Yes", "Needs Apple Watch", "Apple Watch owners", "https://support.apple.com/en-gw/guide/watch/apd25bfcec3f/watchos"),
    ("OsmAnd", "Yes (reverse track)", "Yes", "Yes", "Free / paid tiers", "Enthusiasts", "https://osmand.net/docs/user/plugins/trip-recording/"),
    ("Retrace AR", "Yes", "Yes", "Yes", "$0.99", "Niche", "https://apps.apple.com/us/app/retrace-ar/id1085848459"),
    ("Mappls (MapmyIndia)", "Not found for consumers", "Developer tracking SDK only", "Partly", "Free", "India", "https://about.mappls.com/app"),
    ("Take Me Back (this prototype)", "Yes, one tap", "Yes, plus landmarks and off-road warning", "Yes, on-device", "Free", "India-first", "http://localhost:8766/app/"),
]

TO_COLLECT = [
    ("Reddit", "google maps same route back", "https://www.reddit.com/search/?q=google+maps+same+route+back"),
    ("Reddit", "retrace my route", "https://www.reddit.com/search/?q=retrace+my+route+app"),
    ("Reddit r/india", "google maps village road wrong", "https://www.reddit.com/r/india/search/?q=google+maps+village+road&restrict_sr=1"),
    ("Reddit r/CarsIndia", "google maps", "https://www.reddit.com/r/CarsIndia/search/?q=google+maps+route&restrict_sr=1"),
    ("Reddit r/hiking", "find way back trail", "https://www.reddit.com/r/hiking/search/?q=find+way+back+app&restrict_sr=1"),
    ("X", "google maps 'same route back'", "https://x.com/search?q=%22google%20maps%22%20%22same%20route%22%20back&f=live"),
    ("X", "@googlemaps 'way back'", "https://x.com/search?q=%40googlemaps%20%22way%20back%22&f=live"),
    ("X", "google maps 'ask locals'", "https://x.com/search?q=%22google%20maps%22%20%22ask%20locals%22&f=live"),
    ("Google Maps Community", "reverse route", "https://support.google.com/maps/search?q=reverse+route"),
    ("Play Store", "backtrack / retrace apps: note installs and rating", "https://play.google.com/store/search?q=retrace%20route&c=apps"),
]

SURVEY = [
    "In the last 6 months, have you gone somewhere where Google Maps did not have the road or gave a wrong route? (Yes / No)",
    "What did you do? (Asked locals / Called someone / Guessed / Turned back / Other)",
    "On the way back, did you want to take the exact road you came on? (Yes / No / Didn't matter)",
    "How did you find your way back? (open text)",
    "If Google Maps had a one-tap 'Take me back the same road' button, how often would you use it? (Weekly / Monthly / A few times a year / Never)",
    "What do you travel on most? (Two-wheeler / Car / Walking / Bus or auto)",
    "Where were you going? (Village or farm / New area in a city / Trek or trail / Tourist place / Other)",
    "Would you leave GPS recording on for that trip if it used a little more battery? (Yes / Depends / No)",
]

METRICS = [
    ("North star", "Completed 'Take me back' trips per week", "Proposed; baseline unknown"),
    ("Adoption", "% of navigation-less trips where 'Track me' is started", "Proposed"),
    ("Success", "% of 'Take me back' trips that reach within 30 m of the start", "Proposed target: 90%+"),
    ("Guidance quality", "Off-road warnings per km, and % recovered within 2 minutes", "Proposed"),
    ("Map gaps found", "Km of recorded road not in the base map (Google side benefit)", "Proposed"),
    ("Guardrail", "Battery used per hour of recording", "Proposed cap: under 8% per hour, to measure"),
    ("Guardrail", "Opt-in rate to share recorded roads for map fixes", "Proposed"),
]

wb = Workbook()
H = Font(bold=True, color="FFFFFF"); FILL = PatternFill("solid", fgColor="1A73E8")

def sheet(ws, headers, rows, widths):
    ws.append(headers)
    for c in ws[1]:
        c.font = H; c.fill = FILL; c.alignment = Alignment(vertical="center", wrap_text=True)
    for r in rows:
        ws.append(list(r))
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
            if isinstance(c.value, str) and c.value.startswith("http"):
                c.hyperlink = c.value; c.font = Font(color="1A73E8", underline="single")
    ws.freeze_panes = "A2"

ws = wb.active; ws.title = "Evidence log"
sheet(ws, ["#", "Source", "Type", "Date", "Link", "What it shows", "Strength", "Status"],
      [(i + 1, *e[:3], e[3], e[4], e[5], e[6]) for i, e in enumerate(EVIDENCE)], [4, 38, 22, 12, 40, 70, 11, 26])
sheet(wb.create_sheet("Competitors"), ["Product", "Retrace the exact road?", "Map view", "Works offline / on-device", "Price", "Who uses it", "Link"],
      COMPETITORS, [28, 24, 32, 22, 18, 20, 42])
sheet(wb.create_sheet("Reddit & X to collect"), ["Platform", "Search", "Open this link", "Post link (paste)", "Quote (under 15 words)", "Upvotes / likes", "Date"],
      [(*t, "", "", "", "") for t in TO_COLLECT], [20, 34, 50, 40, 40, 14, 12])
sheet(wb.create_sheet("Survey (10 riders)"), ["#", "Question"], [(i + 1, q) for i, q in enumerate(SURVEY)], [4, 110])
sheet(wb.create_sheet("Metrics"), ["Kind", "Metric", "Note"], METRICS, [16, 60, 36])
wb.save("evidence.xlsx")
print("saved evidence.xlsx")

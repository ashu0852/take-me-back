"""The PRD's content, written once and rendered to .docx (for Google Docs) and HTML (for the PDF).

House style for this document
1. No colons and no em or en dashes in the text. Use a plain dash ( - ) instead.
2. Every list is numbered. No bullet dots.
3. Simple words, short sentences.
"""

PROTO = "https://ashu0852.github.io/take-me-back/app/"
REPO = "https://github.com/ashu0852/take-me-back"

L = lambda t, u: ("l", t, u)
B = lambda t: ("b", t)
I = lambda t: ("i", t)

STORY_W = [0.4, 2.1, 2.9, 0.65, 0.55]
STORY_H = ["#", "User story", "Acceptance criteria", "Priority", "Size"]

DOC = [
    ("title", "Take Me Back"),
    ("subtitle", "Retrace the road you came on, in Google Maps"),
    ("lead", ["In India's villages, new layouts and hill roads, Google Maps often does not know the road. People get there by asking around, and then have no way to get back the same way. ",
              B("Take Me Back records the road you actually take and, with one tap, guides you back along it, even with no network."),
              " For Google, it makes Maps useful where it is weakest today, keeps riders in Maps instead of asking strangers, and shows where the map is missing roads."]),
    ("kv", [
        ("Try it", [L("Open the working prototype", PROTO), " (any browser, nothing to install)"]),
        ("Code and screens", [L("github.com/ashu0852/take-me-back", REPO)]),
        ("Author", "Ashutosh Singh"),
        ("Date", "December 2026"),
        ("Note", "An independent concept. Not affiliated with or endorsed by Google."),
    ]),
    ("figure", "0-storyboard.jpg", "The whole flow in five screens - start recording, add a landmark, arrive, ride back, and get warned after a wrong turn.", 6.6),

    ("h1", "Contents"),
    ("numbered", [
        "The problem", "Who it is for", "Goals and non-goals", "How we will measure success", "The solution",
        "Scope", "Epics and user stories", "Requirements", "Prioritisation", "How we would build it",
        "People and roles (RACI)", "Privacy, safety and legal", "Rollout and go to market", "Impact",
        "Assumptions, risks and limits", "Other options we looked at", "Open questions", "Next step - a field test",
    ]),

    # ------------------------------------------------------------------
    ("h1", "1. The problem"),
    ("h2", "1.1 Problem statement"),
    ("p", [B("People who travel on roads that Google Maps does not know well have no easy way to get back along the road they came on. "),
           "They have to ask for directions again, often after dark, or trust a new route that may not exist."]),
    ("p", ["When you ask Maps for the way back, it plans the fastest route it knows. It does not remember the road you just took. On a highway that is fine. On a village road, a lane in a new layout or a ghat road up to a fort, the road you took is often the only one you trust, and sometimes the only one that exists."]),
    ("p", [L("Timeline", "https://support.google.com/maps/answer/14169818"), " does record where you went, but only to look at later. You cannot navigate along it."]),
    ("p", ["The gap is widest in rural India. A government official told ", L("ThePrint", "https://theprint.in/india/govts-ambitious-country-roads-project-name-digitally-code-every-road-in-indias-6-lakh-villages/2963810/"),
           " that commercial maps largely stop tracking roads once they enter village settlements, and India has about 6 lakh villages."]),

    ("h2", "1.2 Google Maps users are asking for it"),
    ("table", ["#", "Where", "What the person wanted", "Signal"], [
        ["1", [L("Google Maps Help, Sep 2019 - \"How can I reverse my route?\"", "https://support.google.com/maps/thread/14807989/how-can-i-reverse-my-route?hl=en")], "A reversed route to get back to the starting point", "320 people pressed \"I have the same question\". Thread locked, no fix."],
        ["2", [L("Google Maps Help, Oct 2021 - \"How do I replicate a driving route from my Timeline?\"", "https://support.google.com/maps/thread/130191830/how-do-i-replicate-a-driving-route-from-my-timeline?hl=en")], "To drive a Timeline route again as navigation", "180 people pressed \"I have the same question\". Thread locked."],
        ["3", [L("Team-BHP travelogue thread", "https://www.team-bhp.com/forum/travelogues/188649-when-google-maps-takes-you-road-less-travelled-3.html")], "Indian drivers sent down village lanes and told by villagers to turn back", "First-hand stories"],
        ["4", [L("DIYnot forum - \"Google Maps Retrace Journey\"", "https://www.diynot.com/diy/threads/google-maps-retrace-journey.536895/")], "The route they came in on, not the route Maps picks", "Workaround is adding stops by hand"],
    ], [0.35, 2.3, 2.3, 1.65]),
    ("p", ["That is 500 people on two threads that Google locked without a fix, and they are only the people who went looking for a help forum."]),

    ("h2", "1.3 The apps that try, and where people get stuck"),
    ("table", ["#", "App", "What went wrong for users", "Source"], [
        ["1", "Apple Watch Backtrack", "Once started, it could not be paused. None of the buttons worked, and the only fix was resetting the watch (Sep 2022).", [L("MacRumors forum", "https://forums.macrumors.com/threads/series-6-compass-backtracking-issues.2359022")]],
        ["2", "Apple Watch Backtrack", "It shows an arrow but no map. Users asked for a map and a proper route back, like Garmin's (Oct 2022).", [L("MacRumors forum", "https://forums.macrumors.com/threads/lost-how-to-use-backtrack-on-apple-watch-to-retrace-your-steps.2364129/page-4")]],
        ["3", "OsmAnd", "Reversing a route kept the old roundabout exits, so the way back was wrong. The suggested fix is very slow on long tracks (Dec 2023).", [L("GitHub #18792", "https://github.com/osmandapp/OsmAnd/discussions/18792")]],
        ["4", "OsmAnd", "After a missed turn while following a track, the app showed \"recalculating\" and never finished.", [L("GitHub #20015", "https://github.com/osmandapp/OsmAnd/discussions/20015")]],
        ["5", "OsmAnd", "A user could not find how to follow a recorded track in reverse. The option is hidden in navigation settings (Jul 2014).", [L("OsmAnd user group", "https://groups.google.com/g/osmand/c/MZpQPGwupEw")]],
        ["6", "Retrace AR and tripReturn", "People pay for a separate app just to find their way back.", [L("Retrace AR", "https://apps.apple.com/us/app/retrace-ar/id1085848459"), " and ", L("tripReturn", "https://apps.apple.com/bn/app/tripreturn/id852915831")]],
    ], [0.35, 1.35, 3.5, 1.4]),

    ("h2", "1.4 What exists today"),
    ("table", ["#", "Product", "Follows your own road back?", "Limitation"], [
        ["1", [L("Google Maps", "https://www.google.com/maps")], "No", "Navigation always plans a new route. Timeline is only for looking back."],
        ["2", [L("Apple Watch Backtrack", "https://support.apple.com/en-gw/guide/watch/apd25bfcec3f/watchos")], "Yes", "Watch only, no map, started by hand"],
        ["3", [L("OsmAnd", "https://osmand.net/docs/user/plugins/trip-recording/")], "Yes", "Inside a plugin, built for enthusiasts"],
        ["4", [L("Retrace AR", "https://apps.apple.com/us/app/retrace-ar/id1085848459")], "Yes", "Paid, iPhone only, small user base"],
        ["5", [L("Mappls (MapmyIndia)", "https://about.mappls.com/app")], "Not found", "Tracking is offered to businesses, not to riders"],
    ], [0.35, 1.8, 1.6, 2.85]),
    ("p", ["Google has been close before. ", L("My Tracks", "https://en.wikipedia.org/wiki/My_Tracks"),
           " recorded GPS tracks and was shut down in April 2016. It was a separate app for people who like recording trips. Take Me Back is different. It is one button inside the navigation people already use, at the moment they need it."]),

    ("h2", "1.5 Why now"),
    ("numbered", [
        ["Since December 2024, Timeline is stored on the phone (", L("Google support", "https://support.google.com/maps/answer/14169818"), "). The data this needs is already on the device, so nothing new goes to a server."],
        ["Google already builds Maps features for India first, like two-wheeler mode and flyover alerts (", L("Google India blog", "https://blog.google/intl/en-in/products/explore-communicate/google-maps-in-india-supercharged-with-gemini-and-new-india-first-features/"), ")."],
        ["After the ", L("Bareilly bridge deaths in November 2024", "https://gizmodo.com/three-men-die-after-google-maps-reportedly-told-them-to-drive-over-an-unfinished-bridge-2000530998"), ", sending people down unchecked roads is a known risk. Guiding someone back on a road they drove safely an hour ago is a safer default."],
    ]),

    # ------------------------------------------------------------------
    ("h1", "2. Who it is for"),
    ("h2", "2.1 Personas"),
    ("table", ["#", "Persona", "Who they are", "What they need", "What goes wrong today"], [
        ["1", "Ravi, the village rider", "Rides a scooter to see family and customers in villages around Pune", "Get home on the same lane, even after dark", "Asks for directions again on the way back"],
        ["2", "Neha, the weekend driver", "Drives to forts, waterfalls and trailheads with friends", "Get back to the highway when there is no signal", "No signal to plan a route, and the map's road may not exist"],
        ["3", "Imran, the field worker", "Visits farms, shops or survey sites for work", "Go back to a site he visited once before", "No way to save a road that worked"],
        ["4", "Anna, the tourist", "Walks through old city lanes from her hotel", "Walk back the way she felt safe", "The fastest route is not the one she walked"],
    ], [0.35, 1.25, 1.75, 1.6, 1.65]),
    ("p", [I("These personas are hypotheses. The field test in section 18 checks them.")]),

    ("h2", "2.2 The main journey, today and with Take Me Back"),
    ("table", ["#", "Step", "Today", "With Take Me Back"], [
        ["1", "Leave the main road", "Maps loses the road. Ravi starts asking people.", "Ravi taps Track me. Maps starts drawing his road."],
        ["2", "Reach the village", "He has to remember every turn himself.", "He taps Arrived and sees his road and the time to get back."],
        ["3", "Start back after dark", "He asks again, or guesses.", "He taps Start. Maps guides him on the same road."],
        ["4", "Take a wrong turn", "Nobody tells him.", "The banner turns red and points back to his road."],
        ["5", "Reach the main road", "Relief, if he finds it.", "Normal Maps navigation takes over."],
    ], [0.35, 1.5, 2.3, 2.45]),

    # ------------------------------------------------------------------
    ("h1", "3. Goals and non-goals"),
    ("h2", "3.1 Goals"),
    ("table", ["#", "Goal", "For", "How we will know", "Target"], [
        ["1", "Bring someone back to where they started, on the road they came, in one tap", "User", "Return trips that end within 30 m of the start", "90% or more"],
        ["2", "Work on roads the map does not have", "User", "Share of return trips on roads missing from the map", "Measured in the beta"],
        ["3", "Work with no mobile data", "User", "Return trips completed while offline", "Same success rate as online"],
        ["4", "Keep recordings on the phone unless the user chooses to share", "User", "Roads sent to a server without opt-in", "Zero"],
        ["5", "Make Maps the app people open in places where it is weak today", "Google", "Return trips completed per week", "Grows month on month"],
        ["6", "Learn where the map is missing roads", "Google", "Roads shared by users and accepted by map editing", "Set after the beta"],
    ], [0.35, 2.4, 0.7, 2.0, 1.15]),

    ("h2", "3.2 Non-goals"),
    ("table", ["#", "We will not", "Why"], [
        ["1", "Build a fitness or hiking tracker with stats and a feed", "Strava and others already do this. It would pull focus from getting home."],
        ["2", "Replace normal navigation on mapped roads", "Maps already does this well. Take Me Back is for roads it does not know."],
        ["3", "Change the base map from one person's trip", "One trip is not enough proof that a road is safe or public."],
        ["4", "Plan multi-stop trips or share roads with friends", "Useful later, but not needed to solve the core problem."],
    ], [0.35, 2.8, 3.45]),

    # ------------------------------------------------------------------
    ("h1", "4. How we will measure success"),
    ("p", ["Metrics follow Google's ", L("HEART framework", "https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/"), ". The targets are starting points to test, not findings."]),
    ("table", ["#", "Area", "Goal", "Metric", "Target"], [
        ["1", "Happiness", "People trust it to get them home", "Rating after a return trip", "4.3 out of 5 or better"],
        ["2", "Engagement", "Used when it is needed", "Completed return trips per week", "North star metric"],
        ["3", "Adoption", "Found by the right people", "Share of off-map trips with Track me on", "Grows month on month"],
        ["4", "Retention", "Used again next time", "Users who use it again within 60 days", "Set after the beta"],
        ["5", "Task success", "Actually gets them back", "Returns ending within 30 m of the start", "90% or more"],
    ], [0.35, 1.1, 1.85, 2.0, 1.3]),
    ("h2", "4.1 North star metric"),
    ("p", [B("Completed return trips per week. "), "It only grows when people both record a road and make it home on it."]),
    ("h2", "4.2 Guardrails - things that must not get worse"),
    ("numbered", ["Battery use", "Maps crash rate", "Navigation ratings", "Support contacts about wrong guidance", "Uninstalls"]),
    ("h2", "4.3 What we log"),
    ("p", ["We count events like recording started, wrong-turn warning shown and return completed. We never log the road itself, coordinates or landmark text."]),
    ("h2", "4.4 Experiment"),
    ("p", ["In the India beta, users are split at random. One group sees the Track me chip and its tooltip. The other sees today's Maps. The main measure is the share of users with at least one off-map trip who complete a return within 28 days. The test runs to the sample size the data scientist sets, and stops on its own if crashes or battery complaints rise."]),

    # ------------------------------------------------------------------
    ("h1", "5. The solution"),
    ("p", ["Two buttons do the work. ", B("Track me"), " starts recording the road you take, with no destination needed. ", B("Take me back"), " guides you along that same road in reverse."]),
    ("numbered", [
        "Tap Track me before you leave the main road, or any time during a trip.",
        "Ride the way you know, or ask locals. Tap Landmark to note \"left at the Hanuman temple\".",
        "When you get there, tap Arrived to see the road you took, how long it is and how long the way back will take.",
        "Tap Start. Maps guides you back on the same road and reads out your landmarks, reminding you that left and right are swapped now.",
        "If you take a wrong turn, the banner turns red, tells you how far off you are and points back to your road.",
    ]),
    ("p", ["The design copies the Google Maps Android app as it looks today. Colours, fonts, icons and layout were matched to screenshots of the live app. Take Me Back adds one chip next to Ask Maps and reuses what people already know - the navigation banner, the \"Then\" strip, the ETA sheet and the Directions layout."]),
    ("figure", "0b-compare.jpg", "Today's Google Maps (left, a screenshot from my phone) and the same screen with Take Me Back (right).", 5.0),
    ("pair", ("1-explore.jpg", "Start - one chip, introduced once by a tooltip"), ("2-recording.jpg", "Recording the road, with landmarks in your own words")),
    ("pair", ("3-arrived.jpg", "Arrived - your road, its time and its landmarks"), ("4-nav.jpg", "Take me back - the same road in reverse")),
    ("figure", "5-offroad.jpg", "Wrong turn - a red banner and a dotted line back to your road.", 3.2),
    ("p", ["Try every step in the ", L("prototype", PROTO), ". On a laptop, tap the map to ride. On a phone it can record with real GPS."]),

    # ------------------------------------------------------------------
    ("h1", "6. Scope"),
    ("table", ["#", "In the first launch (MVP)", "Later", "Not planned"], [
        ["1", "Record the road in one tap", "Landmarks read out by voice", "Fitness stats and feeds"],
        ["2", "Keep recording in the background", "Saved roads you can use again", "Multi-stop trip planning"],
        ["3", "Review the road on arrival", "Work fully offline", "Editing the base map directly"],
        ["4", "Guide back on the same road", "Voice in 6 Indian languages", "Sharing roads with friends"],
        ["5", "Warn after a wrong turn", "Suggest Track me when you leave mapped roads", ""],
        ["6", "Private by default, delete any time", "Share a missing road, Wear OS and Android Auto", ""],
    ], [0.35, 2.15, 2.4, 1.7]),

    # ------------------------------------------------------------------
    ("h1", "7. Epics and user stories"),
    ("p", ["The work is split into 8 epics. Each user story is written as \"As a ..., I want ..., so that ...\". Each story has acceptance criteria in a Given, When, Then form, a priority and a rough size. S is under a week, M is 1 to 2 weeks and L is 3 weeks or more."]),
    ("table", ["#", "Epic", "What it delivers", "Priority", "Requirements"], [
        ["E1", "Record the road", "A clean line of the road the user takes, mapped or not", "Must", "R1, R2, R3"],
        ["E2", "Review on arrival", "A summary of the road and the time to get back", "Must", "R4"],
        ["E3", "Guide me back", "Turn by turn guidance on the same road in reverse", "Must", "R5, R6, R12"],
        ["E4", "Privacy and control", "The user decides what is kept and what is shared", "Must", "R7"],
        ["E5", "Landmarks", "Notes in the user's own words, read out on the way back", "Should", "R8"],
        ["E6", "Offline and Indian languages", "Works with no data and speaks the user's language", "Should", "R10, R11"],
        ["E7", "Saved roads and smart start", "Use a road again, and a prompt to start recording", "Should and Could", "R9, R13"],
        ["E8", "Help the map and other screens", "Share missing roads, and use it on a watch or in a car", "Could", "R14, R15"],
    ], [0.4, 1.5, 2.6, 0.9, 1.2]),

    ("h2", "E1. Record the road"),
    ("table", STORY_H, [
        ["1.1", "As a rider leaving the main road, I want to start recording in one tap, so that I do not have to plan anything.", "Given I am on Explore or in navigation, when I tap Track me, then recording starts within 2 seconds and a banner shows it is on. I am not asked for a destination.", "Must", "M"],
        ["1.2", "As a rider on a road the map does not know, I want my real road recorded, so that the way back is correct.", "Given weak or patchy GPS, when I ride, then readings worse than 35 m are dropped and the line stays within 15 m of my real road on 95% of its length.", "Must", "L"],
        ["1.3", "As a rider who locks the phone, I want recording to keep going, so that I do not lose the road.", "Given recording is on, when Maps is closed or the phone restarts, then recording carries on and a notification shows it. 99% of test trips survive this.", "Must", "L"],
        ["1.4", "As a rider with low battery, I want a warning, so that I can save my road before the phone dies.", "Given battery falls below 15% while I am recording, then I see \"Battery low. Save your road now?\" and recording uses less power.", "Must", "S"],
    ], STORY_W),

    ("h2", "E2. Review on arrival"),
    ("table", STORY_H, [
        ["2.1", "As a rider who has arrived, I want to see the road I took, so that I know I can get back.", "Given I tap Arrived, then I see the road on the map, its length, the time back by bike, car and on foot, and how many landmarks I saved.", "Must", "M"],
        ["2.2", "As a rider who tapped Arrived too early, I want to be told, so that I am not confused.", "Given less than 50 m is recorded, when I tap Arrived, then I see that there is nothing to retrace yet.", "Must", "S"],
        ["2.3", "As a rider who forgot to tap Arrived, I want a nudge, so that the recording does not run forever.", "Given I have been still for 15 minutes or I am back near the start, then I see \"You seem to be back. End this road?\"", "Must", "S"],
    ], STORY_W),

    ("h2", "E3. Guide me back"),
    ("table", STORY_H, [
        ["3.1", "As a rider going home, I want to be guided on the same road, so that I do not have to ask anyone.", "Given I tap Start, then guidance begins within 2 seconds. The arrow, distance left and ETA update with every reading. The trip ends within 30 m of the start.", "Must", "L"],
        ["3.2", "As a rider who missed a turn, I want to know at once, so that I do not get lost.", "Given I am more than 40 m off the road for 3 readings in a row, then the banner turns red, shows the distance and draws a line back. When I am within 25 m again, it clears.", "Must", "M"],
        ["3.3", "As a rider, I want turns announced before I reach them, so that I can slow down in time.", "Given a bend of more than 35 degrees ahead, then I hear \"turn left\" or \"turn right\" 100 m before it.", "Should", "M"],
        ["3.4", "As a rider far from where my road ends, I want help to reach it, so that I can start the way back.", "Given I am more than 200 m from the road, when I tap Start, then normal navigation takes me to the road and then hands over.", "Must", "M"],
        ["3.5", "As a rider on a road that is now blocked, I want another way, so that I am never forced down it.", "Given I tap Report, then I can choose \"Find another way\" and Maps plans a route on mapped roads.", "Must", "S"],
    ], STORY_W),

    ("h2", "E4. Privacy and control"),
    ("table", STORY_H, [
        ["4.1", "As a user, I want my roads to stay on my phone, so that nobody else can see where I go.", "Given I never opt in, then no road, coordinate or landmark leaves the phone. Checked in the privacy review.", "Must", "M"],
        ["4.2", "As a user, I want to delete my roads, so that I stay in control.", "Given I open my roads, then I can delete one road or all of them in one step, and they are gone from the phone.", "Must", "S"],
        ["4.3", "As a user on a shared phone, I want my roads protected, so that others cannot see them.", "Given Incognito mode is on, then Track me is off. Saved roads can be locked behind the phone's lock.", "Must", "S"],
    ], STORY_W),

    ("h2", "E5. Landmarks"),
    ("table", STORY_H, [
        ["5.1", "As a rider, I want to pin a landmark in my own words, so that I remember the turn.", "Given recording is on, when I tap Landmark, then I can type, pick a suggestion or speak, and the pin is saved in under 1 second.", "Should", "M"],
        ["5.2", "As a rider going back, I want landmarks read out, so that I do not need to look at the screen.", "Given a landmark is 150 m ahead, then it is read out with a reminder that left and right are now swapped.", "Should", "M"],
    ], STORY_W),

    ("h2", "E6. Offline and Indian languages"),
    ("table", STORY_H, [
        ["6.1", "As a rider with no signal, I want guidance to keep working, so that I can still get home.", "Given mobile data is off, then guidance, the road line, landmarks and warnings all work from GPS alone, and map tiles near my road are already saved.", "Should", "L"],
        ["6.2", "As a rider who does not read English well, I want prompts in my language, so that I understand them.", "Given my phone is set to Hindi, Marathi, Kannada, Tamil, Telugu or Bengali, then every prompt and landmark is read in that language.", "Should", "L"],
    ], STORY_W),

    ("h2", "E7. Saved roads and smart start"),
    ("table", STORY_H, [
        ["7.1", "As a field worker, I want to save a road, so that I can use it next week.", "Given I tap Save, then the road shows in my roads with date, length and landmarks, and I can start it from the home screen.", "Should", "M"],
        ["7.2", "As a rider who forgets to start recording, I want Maps to suggest it, so that I do not lose the road.", "Given I leave mapped roads, then I see one prompt to start Track me. It is shown once per trip and never as a push notification.", "Could", "M"],
    ], STORY_W),

    ("h2", "E8. Help the map and other screens"),
    ("table", STORY_H, [
        ["8.1", "As a rider, I want to share a road the map is missing, so that the map gets better for others.", "Given I choose to share one road, then it is sent to map editing for review, and nothing else is shared.", "Could", "L"],
        ["8.2", "As a rider with a watch or car screen, I want the same guidance there, so that I do not hold the phone.", "Given Wear OS or Android Auto is connected, then the same arrow, distance and warnings show there.", "Could", "L"],
    ], STORY_W),

    # ------------------------------------------------------------------
    ("h1", "8. Requirements"),
    ("h2", "8.1 Functional requirements"),
    ("p", ["P0 is needed for launch, P1 soon after and P2 later. Each line has the test that says it is done."]),
    ("table", ["#", "Requirement", "Priority", "Done when", "In prototype"], [
        ["R1", "Start recording in one tap, from Explore or during navigation", "P0", "Recording starts within 2 s, a banner stays on screen, and a notification shows while Maps is in the background. No destination is asked for.", "Yes"],
        ["R2", "Record the real road, mapped or not", "P0", "Readings worse than 35 m are dropped and points under 4 m apart are merged. The line stays within 15 m of a reference GPS logger on 95% of its length.", "Yes"],
        ["R3", "Keep recording if Maps is closed or the phone restarts", "P0", "99% of test trips survive a forced close and a reboot.", "No"],
        ["R4", "Review the road on arrival", "P0", "Arrived shows the road, its length, time by bike, car and on foot, and the number of landmarks. Under 50 m recorded, it says there is nothing to retrace yet.", "Yes"],
        ["R5", "Guide back along the same road", "P0", "Guidance starts within 2 s. The arrow, distance left and ETA update with every reading. The trip ends within 30 m of the start.", "Yes"],
        ["R6", "Warn after a wrong turn", "P0", "More than 40 m off for 3 readings in a row turns the banner red, with the distance and a line to the road. Under 25 m it clears.", "Yes"],
        ["R7", "Private by default", "P0", "Nothing leaves the phone without an opt-in. One road or all roads can be deleted at once.", "Yes"],
        ["R8", "Landmarks", "P1", "A note is pinned in under 1 s by typing, a suggestion or voice. On the way back it is read out 150 m ahead, with a reminder that left and right are swapped.", "Yes"],
        ["R9", "Save a road and use it again", "P1", "Saved roads show date, length and landmarks, and start from the home screen.", "Yes"],
        ["R10", "Work offline", "P1", "With data off, guidance, the road line, landmarks and warnings all work from GPS alone.", "No"],
        ["R11", "Voice in Indian languages", "P1", "Prompts and landmarks read in Hindi, Marathi, Kannada, Tamil, Telugu and Bengali.", "No"],
        ["R12", "Turns from the road's shape", "P1", "Bends over 35 degrees are announced as left or right turns 100 m ahead.", "No"],
        ["R13", "Suggest Track me when leaving mapped roads", "P2", "One prompt when the user leaves the road network, so nobody has to remember to start it.", "No"],
        ["R14", "Share a missing road", "P2", "Opt-in, one road at a time, sent to map editing for review.", "No"],
        ["R15", "Wear OS and Android Auto", "P2", "The same guidance on the watch and the car screen.", "No"],
    ], [0.45, 1.7, 0.6, 2.95, 0.9]),

    ("h2", "8.2 Non-functional requirements (quality bar)"),
    ("table", ["#", "Area", "Target", "How we check"], [
        ["1", "Battery", "Recording adds no more than 6% per hour on a mid-range Android phone with the screen off", "Drain test on 3 reference phones"],
        ["2", "Accuracy", "90% of return trips end within 30 m of the start", "Field test with a reference GPS logger"],
        ["3", "Speed", "Start and Arrived respond in under 2 s. Position updates at least once a second while moving.", "Automated UI tests"],
        ["4", "Storage", "Under 1 MB per hour of recording. Unsaved roads are deleted after the retention period.", "Tests on the on-device store"],
        ["5", "Low-end phones", "Works on Android Go phones with 2 GB of RAM", "Device lab"],
        ["6", "Accessibility", "TalkBack labels on every control, 48 dp touch targets, and colour is never the only signal", "Accessibility review"],
    ], [0.35, 1.2, 3.3, 1.75]),

    ("h2", "8.3 Edge cases"),
    ("table", ["#", "Situation", "What the user sees", "What happens"], [
        ["1", "GPS drops in a tunnel, forest or narrow lane", "\"Weak GPS, still recording\"", "The gap is bridged with a dashed line and flagged on the way back"],
        ["2", "Maps is closed or the phone restarts mid-trip", "\"Still recording your road\" notification", "Recording runs as a foreground service and saves every 10 s"],
        ["3", "Battery below 15%", "\"Battery low. Save your road now?\"", "Offers to stop and save, and records less often"],
        ["4", "User forgets to tap Arrived and goes home another way", "\"You seem to be back. End this road?\"", "Suggested after 15 minutes still, or near the start"],
        ["5", "Part of the road is one-way in reverse", "\"This part may be one-way\" with a short detour", "Uses the map's one-way data where it has it, then rejoins the road"],
        ["6", "The road is now blocked (flood, gate, closed bridge)", "Report, and \"Find another way\"", "Never forces the user down the recorded road"],
        ["7", "User starts far from where the road ends", "\"You're 2 km from your road. Go to where it ends?\"", "Normal navigation to the road, then hands over"],
        ["8", "Went on foot, coming back by bike", "Mode tabs on the Arrived screen", "Same road, different ETA"],
    ], [0.35, 2.0, 2.1, 2.15]),

    # ------------------------------------------------------------------
    ("h1", "9. Prioritisation"),
    ("p", ["We decide what goes first in three steps."]),
    ("numbered", [
        [B("MoSCoW"), " decides what must be in the first launch and what can wait."],
        [B("RICE"), " ranks the items that can wait, so we build the most valuable ones first."],
        [B("Dependencies"), " set the final build order, because some parts need others to exist first."],
    ]),

    ("h2", "9.1 MoSCoW"),
    ("table", ["#", "Bucket", "What it means", "Items"], [
        ["1", "Must have", "Without it the feature does not solve the problem or is not safe to launch", "R1 Record in one tap, R2 Record the real road, R3 Keep recording in the background, R4 Review on arrival, R5 Guide back, R6 Wrong-turn warning, R7 Private by default"],
        ["2", "Should have", "Makes it much better, but the first launch works without it", "R8 Landmarks, R9 Saved roads, R10 Offline, R11 Indian languages, R12 Turns from the road's shape"],
        ["3", "Could have", "Nice to add once the core works well", "R13 Suggest Track me, R14 Share a missing road, R15 Wear OS and Android Auto"],
        ["4", "Won't have (for now)", "Out of scope, see the non-goals", "Fitness stats, multi-stop trips, sharing with friends, editing the base map"],
    ], [0.35, 1.2, 2.3, 2.75]),

    ("h2", "9.2 RICE scores for the Should and Could items"),
    ("p", ["RICE score = Reach × Impact × Confidence ÷ Effort. Reach is how many of every 100 beta users would use the item each month. Impact is 3 for huge, 2 for high, 1 for medium and 0.5 for low. Confidence is how sure we are of the other numbers. Effort is in person-months."]),
    ("p", [I("These are my estimates from outside Google. The team would redo them with real Maps data.")]),
    ("table", ["Rank", "Item", "Reach", "Impact", "Confidence", "Effort", "Score"], [
        ["1", "R8 Landmarks", "70", "2", "70%", "1.5", "65"],
        ["2", "R11 Voice in Indian languages", "60", "2", "70%", "2", "42"],
        ["3", "R10 Work offline", "50", "3", "80%", "3", "40"],
        ["4", "R13 Suggest Track me", "80", "2", "50%", "2", "40"],
        ["5", "R12 Turns from the road's shape", "90", "1", "60%", "1.5", "36"],
        ["6", "R9 Saved roads", "40", "1", "60%", "1", "24"],
        ["7", "R15 Wear OS and Android Auto", "15", "1", "50%", "4", "2"],
        ["8", "R14 Share a missing road", "10", "1", "50%", "3", "2"],
    ], [0.5, 2.35, 0.65, 0.65, 0.95, 0.65, 0.65]),
    ("p", ["Landmarks win because they are cheap and nearly every rider uses them. Offline scores the same as Suggest Track me, but it moves up in the build order because riders in the places we target often have no signal. Sharing roads and watch support score low, so they wait."]),

    ("h2", "9.3 Kano check"),
    ("p", ["Kano sorts features by how users feel about them. It checks that we are not missing something users expect."]),
    ("table", ["#", "Type", "What it means", "Items"], [
        ["1", "Basic (expected)", "Users are upset if it is missing, but do not praise it", "Accurate recording, background recording, privacy, low battery use"],
        ["2", "Performance (more is better)", "The better it works, the happier users are", "Accuracy of the way back, speed of the wrong-turn warning, offline support"],
        ["3", "Delighter (unexpected)", "Users do not ask for it, but love it", "Landmarks in your own words, the left and right swap reminder, suggest Track me"],
    ], [0.35, 1.6, 2.3, 2.35]),

    ("h2", "9.4 Final build order"),
    ("table", ["#", "Release", "What ships", "Why this order"], [
        ["1", "Release 1 (MVP)", "R1, R2, R3, R4, R5, R6, R7", "The Must haves. Recording has to exist before anything can be guided back."],
        ["2", "Release 2", "R8 Landmarks, R10 Offline, R12 Turns", "Highest RICE score, plus offline because our users often have no signal"],
        ["3", "Release 3", "R11 Indian languages, R9 Saved roads", "Needed before a wide India launch"],
        ["4", "Release 4", "R13 Suggest Track me", "Only once the core is trusted, so the prompt does not annoy people"],
        ["5", "Later", "R14 Share a missing road, R15 Wear OS and Android Auto", "Low score today. Look again after launch."],
    ], [0.35, 1.3, 2.4, 2.55]),

    # ------------------------------------------------------------------
    ("h1", "10. How we would build it"),
    ("p", ["This is written from outside Google, so it names public Android and iOS building blocks and describes the internal pieces by what they need to do. The prototype already does the recording, the reversal, the guidance and the warning in the browser. What is left is making it work well on a real phone."]),
    ("h2", "10.1 Architecture"),
    ("table", ["#", "Part", "Its job", "Approach"], [
        ["1", "Recorder", "Collect location readings and save them", "Android FusedLocationProviderClient in a foreground service of type location. iOS Core Location with background updates."],
        ["2", "Road store", "Keep roads and landmarks on the phone, encrypted", "The on-device store Timeline already uses"],
        ["3", "Clean-up", "Remove jumps, simplify the line, snap to known roads", "Accuracy filters, Ramer-Douglas-Peucker simplification, and map matching (Newson and Krumm, 2009) only where a mapped road is within 15 m"],
        ["4", "Reverser", "Turn the recording into a way back", "Reverse the points, find turns from heading changes over 35 degrees, and swap left and right in landmark hints"],
        ["5", "Guidance", "Know where the user is on the road and what is next", "Match each reading to the nearest stretch of road ahead. 40 m to warn, 25 m to clear, 3 readings in a row so it does not flicker."],
        ["6", "Screens and voice", "Show and speak the guidance", "Existing Maps navigation banner, ETA sheet and voice guidance"],
        ["7", "Offline map", "Keep the map visible with no data", "While recording on data, save map tiles in a 500 m band around the road"],
    ], [0.35, 1.15, 2.1, 3.0]),

    ("h2", "10.2 Dependencies"),
    ("table", ["#", "We depend on", "For", "Risk if late"], [
        ["1", "Timeline on-device store team", "Saving roads safely on the phone", "High. We would need our own store."],
        ["2", "Navigation team", "The banner, ETA sheet and voice guidance", "Medium. We can launch with a simpler banner."],
        ["3", "Offline maps team", "Saving map tiles around the road", "Medium. Offline would slip to a later release."],
        ["4", "Text to speech team", "Voice in Indian languages", "Low. English and Hindi first."],
        ["5", "Privacy and legal", "Sign-off before any beta", "High. Nothing ships without it."],
    ], [0.35, 1.9, 2.4, 1.95]),

    ("h2", "10.3 Plan and team"),
    ("table", ["#", "Stage", "Scope", "Rough time"], [
        ["1", "Design review", "This PRD, UX flows, privacy and engineering design docs", "3 weeks"],
        ["2", "Recorder and store", "Background recording, filters, encrypted store, delete", "6 weeks"],
        ["3", "Guidance", "Reverser, guidance, wrong-turn warning, ETA", "6 weeks, starting in week 3"],
        ["4", "Dogfood", "Internal build in Bengaluru and Pune, battery and accuracy tuning", "4 weeks"],
        ["5", "Field-ready", "Landmarks, voice in 3 languages, offline map, accessibility", "6 weeks"],
        ["6", "Testers to beta", "See section 13", "8 to 12 weeks"],
    ], [0.35, 1.5, 3.3, 1.45]),
    ("p", ["A rough team size is 1 PM, 1 designer, a part-time researcher, 3 Android engineers, 1 iOS engineer from the field-ready stage, 1 navigation engineer and a part-time data scientist. The engineering lead would set the real numbers after the design review."]),

    # ------------------------------------------------------------------
    ("h1", "11. People and roles (RACI)"),
    ("p", ["R is responsible and does the work. A is accountable and makes the final call, only one per row. C is consulted and gives input first. I is informed and is told after."]),
    ("table", ["#", "Activity", "PM", "Design", "Eng lead", "Data science", "Privacy and legal", "Maps India lead"], [
        ["1", "Write and own the PRD", "A, R", "C", "C", "C", "C", "I"],
        ["2", "UX flows and screens", "C", "A, R", "C", "I", "C", "I"],
        ["3", "Technical design", "C", "C", "A, R", "C", "C", "I"],
        ["4", "Build and test", "C", "C", "A, R", "I", "I", "I"],
        ["5", "Metrics and experiment design", "A", "I", "C", "R", "C", "I"],
        ["6", "Privacy review", "R", "C", "C", "I", "A", "I"],
        ["7", "Go or no-go for each rollout stage", "R", "C", "C", "C", "C", "A"],
        ["8", "Launch communication", "A, R", "C", "I", "I", "C", "C"],
    ], [0.35, 1.9, 0.6, 0.65, 0.7, 0.75, 0.85, 0.8]),

    # ------------------------------------------------------------------
    ("h1", "12. Privacy, safety and legal"),
    ("table", ["#", "Area", "Approach"], [
        ["1", "Privacy", "Roads stay on the phone, like Timeline. A clear sign while recording. Delete one road or all of them. Unsaved roads are deleted after a set period. Sharing is opt-in, one road at a time."],
        ["2", "India's data law", ["Built around the consent and purpose rules of the ", L("Digital Personal Data Protection Act, 2023", "https://en.wikipedia.org/wiki/Digital_Personal_Data_Protection_Act,_2023"), ". The data is used only to guide the user back. Legal to confirm."]],
        ["3", "Liability", "Guidance only follows a road the user just travelled. The wording is \"the road you came on\", never \"recommended route\". It never suggests new unmapped roads."],
        ["4", "Safety", "Wrong-turn warning at 40 m, works without data, and handles one-way streets and closures. No typing while moving, only voice or suggestions."],
        ["5", "Shared phones", "Saved roads can sit behind the phone's lock. Incognito mode turns recording off."],
    ], [0.35, 1.3, 4.95]),

    # ------------------------------------------------------------------
    ("h1", "13. Rollout and go to market"),
    ("p", ["The feature ships behind a server flag, so it can be widened, narrowed or switched off without an app update."]),
    ("table", ["#", "Stage", "Who", "Move on when"], [
        ["1", "Field test", "10 riders around Pune, using the prototype", "6 of 10 would use it monthly, and 8 of 10 returns end within 30 m"],
        ["2", "Dogfood", "Googlers in Bengaluru and Pune", "No launch-blocking bugs, 90% of returns within 30 m, battery on target"],
        ["3", "Trusted testers", "About 500 two-wheeler riders in Maharashtra and Karnataka", "Rating of 4.0 or more, no safety incidents, privacy review passed"],
        ["4", "India beta", "Android two-wheeler mode users at 1%, then 5%, then 20%", "Main metric up, guardrails flat"],
        ["5", "India launch", "All Android users in India, then iPhone", "Launch reviews signed off, support ready in Indian languages"],
        ["6", "Next markets", "Countries with many two-wheelers and thinly mapped rural roads", "Local voice prompts and a legal review in each country"],
    ], [0.35, 1.2, 2.5, 2.55]),
    ("h2", "13.1 Safety net"),
    ("numbered", [
        "Each stage waits 7 days to watch crashes and battery.",
        "The flag can switch the feature off for everyone within minutes.",
        "Recorded roads stay on the phone, so people can still delete them.",
        "Any confirmed safety incident pauses the rollout until it is reviewed.",
    ]),
    ("h2", "13.2 Go to market"),
    ("numbered", [
        "Launch reviews for privacy, security, legal, accessibility, localisation, performance and reliability.",
        "A Help Center article and a short video in Hindi and English.",
        "A one-time tooltip for people who leave mapped roads. No push notifications.",
        "A post on the Google India blog, timed with the India launch.",
    ]),

    # ------------------------------------------------------------------
    ("h1", "14. Impact"),
    ("table", ["#", "For", "What changes", "How we would see it"], [
        ["1", "Riders and drivers off the map", "They get home on a road they know works, without asking around, with or without data", "Return trips, task success, ratings"],
        ["2", "Field workers", "They reuse roads to sites and lose less time finding the way", "Saved roads used again"],
        ["3", "Google Maps", "A reason to open Maps where it is weakest today, which builds trust where Maps is growing", "Retention of two-wheeler mode users in the test group"],
        ["4", "The map (P2, opt-in)", "Shared roads show where the map is missing roads", "Roads shared and accepted by map editing"],
        ["5", "Safety", "Fewer people sent down unknown roads on the way home", "Reports of wrong guidance on return trips"],
    ], [0.35, 1.55, 2.85, 1.85]),
    ("p", ["Sizing needs Maps data, so here is the formula rather than a guess. Weekly return trips = Maps users in India × the share who leave mapped roads in a week × the share who come back the same way × adoption. The field test measures the last two for one city."]),
    ("p", ["What could get worse - battery life, one more chip in a busy row, and trust in Maps as a whole if guidance fails once on a dark village road. That is why the accuracy bar comes before any launch."]),

    # ------------------------------------------------------------------
    ("h1", "15. Assumptions, risks and limits"),
    ("h2", "15.1 Assumptions"),
    ("table", ["#", "We assume", "How we will check"], [
        ["1", "Many riders in India come back the same way they went", "Field test survey and beta data"],
        ["2", "Phone GPS is accurate enough on village roads to guide someone back", "Field test with a reference GPS logger"],
        ["3", "People will remember to tap Track me, or accept a prompt", "Adoption in the beta, and R13 if it is low"],
        ["4", "Recording does not drain the battery enough to put people off", "Drain tests on 3 reference phones"],
    ], [0.35, 3.6, 2.65]),
    ("h2", "15.2 Risks"),
    ("table", ["#", "Risk", "Likelihood", "What we do about it"], [
        ["1", "People forget it exists, because it is needed only now and then", "High", "It lives inside Maps, not in a separate app, and R13 suggests it when someone leaves mapped roads"],
        ["2", "Battery drain makes people turn it off", "Medium", "Adaptive sampling, a battery guardrail and a save prompt at 15%"],
        ["3", "GPS drift triggers false warnings in dense lanes", "Medium", "3 readings in a row before warning, with limits tuned on real trips"],
        ["4", "People worry about being tracked", "Medium", "On the phone only, a clear sign while recording, and delete any time"],
        ["5", "A retraced road has become unsafe", "Low", "Report and \"Find another way\" are always on screen"],
    ], [0.35, 2.3, 0.95, 3.0]),
    ("h2", "15.3 Limits of this document"),
    ("numbered", [
        "It is written from outside Google, without Maps usage data, so the targets, RICE scores and estimates are proposals.",
        "The forum threads show that the need is real, not how many people have it.",
        "The prototype simulates the ride on a laptop and uses OpenStreetMap styled to look like Google Maps. Battery, background recording and GPS in dense lanes still need real-world testing.",
        "Retracing is not always best. If the road in was a mistake, Maps should offer a better mapped road when it knows one.",
    ]),

    # ------------------------------------------------------------------
    ("h1", "16. Other options we looked at"),
    ("table", ["#", "Option", "Why we did not pick it"], [
        ["1", "Let users navigate along a Timeline trip", "Timeline only saves trips after the fact and does not record landmarks. Good for later, but it does not help on the day."],
        ["2", "A separate app, like My Tracks", "Google shut My Tracks down in 2016. People will not install an app for a need they have only now and then."],
        ["3", "Better map coverage of village roads", "Needed in the long run, but slow. Take Me Back helps today and also shows where the gaps are."],
        ["4", "Share live location with family instead", "It tells others where you are, but does not guide you back."],
    ], [0.35, 2.3, 3.95]),

    ("h1", "17. Open questions"),
    ("numbered", [
        "Should Track me start on its own when someone leaves mapped roads, or only suggest it?",
        "If Maps knows a faster road back, should it offer it, or always prefer the recorded road?",
        "How long should unsaved roads be kept - a day, a week or a month?",
        "Should landmarks be voice-first for riders, who cannot type while riding?",
        "Where does the entry point work best - a chip on Explore, in the Directions sheet, or both?",
    ]),

    ("h1", "18. Next step - a field test"),
    ("numbered", [
        "Record a real trip to a village outside Pune and back, and film a 60-second demo.",
        "Give the prototype to 10 two-wheeler riders who often visit villages, for one week, with a short survey before and after.",
        "Include at least 2 hill or ghat roads and 2 returns after dark.",
        "Pass if 6 of 10 riders would use it monthly or more, and 8 of 10 returns end within 30 m of the start.",
    ]),

    ("h1", "Sources"),
    ("numbered", [
        [L("Google Maps Help - How can I reverse my route? (2019)", "https://support.google.com/maps/thread/14807989/how-can-i-reverse-my-route?hl=en")],
        [L("Google Maps Help - How do I replicate a driving route from my Timeline? (2021)", "https://support.google.com/maps/thread/130191830/how-do-i-replicate-a-driving-route-from-my-timeline?hl=en")],
        [L("Google support - Timeline on your device", "https://support.google.com/maps/answer/14169818")],
        [L("ThePrint - digitally coding every road in India's villages", "https://theprint.in/india/govts-ambitious-country-roads-project-name-digitally-code-every-road-in-indias-6-lakh-villages/2963810/")],
        [L("Apple - Backtrack on Apple Watch", "https://support.apple.com/en-gw/guide/watch/apd25bfcec3f/watchos")],
        [L("MacRumors - Series 6 Compass backtracking issues", "https://forums.macrumors.com/threads/series-6-compass-backtracking-issues.2359022")],
        [L("MacRumors - Backtrack discussion", "https://forums.macrumors.com/threads/lost-how-to-use-backtrack-on-apple-watch-to-retrace-your-steps.2364129/page-4")],
        [L("OsmAnd discussion #18792", "https://github.com/osmandapp/OsmAnd/discussions/18792")],
        [L("OsmAnd discussion #20015", "https://github.com/osmandapp/OsmAnd/discussions/20015")],
        [L("OsmAnd user group - Reverse a GPX track", "https://groups.google.com/g/osmand/c/MZpQPGwupEw")],
        [L("Google India blog - India-first Maps features", "https://blog.google/intl/en-in/products/explore-communicate/google-maps-in-india-supercharged-with-gemini-and-new-india-first-features/")],
        [L("Rodden, Hutchinson and Fu - the HEART framework (Google Research)", "https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/")],
        [L("Working prototype", PROTO)],
        [L("Code and screens on GitHub", REPO)],
    ]),
]

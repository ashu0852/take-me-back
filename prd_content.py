"""The PRD's content, written once and rendered to .docx (for Google Docs) and HTML (for the PDF)."""

PROTO = "https://ashu0852.github.io/take-me-back/app/"
REPO = "https://github.com/ashu0852/take-me-back"

L = lambda t, u: ("l", t, u)
B = lambda t: ("b", t)
I = lambda t: ("i", t)

DOC = [
    ("title", "Take Me Back"),
    ("subtitle", "Retrace the road you came on, in Google Maps"),
    ("lead", ["In India's villages, new layouts and hill roads, Google Maps often doesn't know the road, so people get there by asking around, and then have no way to get back the same way. ",
              B("Take Me Back records the road you actually take and, with one tap, guides you back along it, even with no network."),
              " For Google, it makes Maps useful in the places where it is weakest today, keeps riders in Maps instead of asking strangers for directions, and shows where the map is missing roads."]),
    ("kv", [
        ("Try it", [L("Open the working prototype", PROTO), " (any browser, nothing to install)"]),
        ("Code and screens", [L("github.com/ashu0852/take-me-back", REPO)]),
        ("Author", "Ashutosh Singh"),
        ("Date", "December 2026"),
        ("Note", "An independent concept. Not affiliated with or endorsed by Google."),
    ]),
    ("figure", "0-storyboard.jpg", "The whole flow in five screens: start recording, add a landmark, arrive, ride back, and get warned after a wrong turn.", 6.6),

    # ------------------------------------------------------------------
    ("h1", "1. The problem"),
    ("p", ["When you ask Maps for the way back, it plans the fastest route it knows. It doesn't remember the road you just took. On a highway that's fine. On a village road, a lane through a new layout or a ghat road up to a fort, the road you took is often the only one you trust, and sometimes the only one that exists."]),
    ("p", [L("Timeline", "https://support.google.com/maps/answer/14169818"), " does record where you went, but only to look at later. You can't navigate along it."]),
    ("p", ["The gap is widest in rural India. A government official told ", L("ThePrint", "https://theprint.in/india/govts-ambitious-country-roads-project-name-digitally-code-every-road-in-indias-6-lakh-villages/2963810/"),
           " that commercial maps largely stop tracking roads once they enter village settlements, and India has about 6 lakh villages. Getting there takes a few stops to ask the way. Getting back means asking again, often after dark."]),

    ("h2", "1.1 Google Maps users are asking for it"),
    ("table", ["Where", "What the person wanted", "Signal"], [
        [[L("Google Maps Help, Sep 2019: \"How can I reverse my route?\"", "https://support.google.com/maps/thread/14807989/how-can-i-reverse-my-route?hl=en")], "A reversed route to get back to the starting point", "320 people pressed \"I have the same question\". Thread locked, no fix."],
        [[L("Google Maps Help, Oct 2021: \"How do I replicate a driving route from my Timeline?\"", "https://support.google.com/maps/thread/130191830/how-do-i-replicate-a-driving-route-from-my-timeline?hl=en")], "To start a drive from Timeline again as navigation, because Maps wouldn't suggest that road on its own", "180 people pressed \"I have the same question\". Thread locked."],
        [[L("Team-BHP, travelogue thread", "https://www.team-bhp.com/forum/travelogues/188649-when-google-maps-takes-you-road-less-travelled-3.html")], "Indian drivers sent down village lanes and told by villagers to turn back", "First-hand stories"],
        [[L("DIYnot forum: \"Google Maps: Retrace Journey\"", "https://www.diynot.com/diy/threads/google-maps-retrace-journey.536895/")], "The route they came in on; Maps only offers its own route home", "Workaround: adding waypoints by hand"],
    ], [2.4, 2.4, 1.8]),
    ("p", ["That is 500 people on two threads that Google locked without a fix, and they are only the people who went looking for a help forum."]),

    ("h2", "1.2 The apps that try, and where people get stuck"),
    ("p", ["Other products have built this. People still run into the same walls: no map, a feature buried in settings, or guidance that breaks the moment you leave the track."]),
    ("table", ["App", "What went wrong for users", "Source"], [
        ["Apple Watch Backtrack", "Once started, Backtrack couldn't be paused. None of the buttons worked, and the only fix was resetting the watch (Sep 2022).", [L("MacRumors forum", "https://forums.macrumors.com/threads/series-6-compass-backtracking-issues.2359022")]],
        ["Apple Watch Backtrack", "It shows an arrow but no map. Users asked for maps on the watch and a proper route back, like Garmin's (Oct 2022).", [L("MacRumors forum", "https://forums.macrumors.com/threads/lost-how-to-use-backtrack-on-apple-watch-to-retrace-your-steps.2364129/page-4")]],
        ["OsmAnd", "Reversing a route kept the original roundabout crossing points, so the way back was wrong. The suggested fix is very slow on long tracks (Dec 2023).", [L("GitHub #18792", "https://github.com/osmandapp/OsmAnd/discussions/18792")]],
        ["OsmAnd", "While following a track, after a missed turn the app showed \"recalculating\" and never finished.", [L("GitHub #20015", "https://github.com/osmandapp/OsmAnd/discussions/20015")]],
        ["OsmAnd", "A user who had recorded a track couldn't find how to navigate it in reverse. The option sits behind the navigation settings (Jul 2014).", [L("OsmAnd user group", "https://groups.google.com/g/osmand/c/MZpQPGwupEw")]],
        ["Retrace AR, tripReturn", "People pay for a separate app just to find their way back.", [L("Retrace AR", "https://apps.apple.com/us/app/retrace-ar/id1085848459"), ", ", L("tripReturn", "https://apps.apple.com/bn/app/tripreturn/id852915831")]],
    ], [1.4, 3.8, 1.4]),

    ("h2", "1.3 What exists today"),
    ("table", ["Product", "Follows your own road back?", "Limitation"], [
        [[L("Google Maps", "https://www.google.com/maps")], "No", "Navigation always plans a new route; Timeline is for looking back only"],
        [[L("Apple Watch Backtrack", "https://support.apple.com/en-gw/guide/watch/apd25bfcec3f/watchos")], "Yes", "Watch only, no map, started by hand"],
        [[L("OsmAnd", "https://osmand.net/docs/user/plugins/trip-recording/")], "Yes", "Inside a plugin, built for enthusiasts"],
        [[L("Retrace AR", "https://apps.apple.com/us/app/retrace-ar/id1085848459")], "Yes", "Paid, iPhone only, small user base"],
        [[L("Mappls (MapmyIndia)", "https://about.mappls.com/app")], "Not found", "Tracking is offered to developers, not to riders"],
    ], [1.9, 1.7, 3.0]),
    ("p", ["Google has been close before. ", L("My Tracks", "https://en.wikipedia.org/wiki/My_Tracks"),
           " recorded GPS tracks and was shut down in April 2016. It was a separate app for people who like recording trips. This is different: one button inside the navigation people already use, at the moment they need it, on data Maps already keeps on the phone."]),

    ("h2", "1.4 Why now"),
    ("bullets", [
        ["Since December 2024, Timeline is stored on the phone (", L("Google support", "https://support.google.com/maps/answer/14169818"), "). The data this needs is already on the device, so nothing new goes to a server."],
        ["Google already builds Maps features for India first, like two-wheeler mode and flyover alerts (", L("Google India blog", "https://blog.google/intl/en-in/products/explore-communicate/google-maps-in-india-supercharged-with-gemini-and-new-india-first-features/"), ")."],
        ["After the ", L("Bareilly bridge deaths in November 2024", "https://gizmodo.com/three-men-die-after-google-maps-reportedly-told-them-to-drive-over-an-unfinished-bridge-2000530998"), ", sending people down unverified roads is a known risk. Guiding someone back along a road they drove safely an hour ago is a safer default than a new route."],
    ]),

    # ------------------------------------------------------------------
    ("h1", "2. Who it's for"),
    ("table", ["Journey", "Who", "What goes wrong today"], [
        ["Ride to a village the map doesn't fully know, and come home the same way", "Two-wheeler riders visiting family, customers or sites", "They ask for directions again on the way back, often after dark"],
        ["Drive to a fort, waterfall or trailhead with weak signal, and get back to the highway", "Weekend drivers and trekkers", "No signal to plan a route, and the map's road may not exist"],
        ["Go back to a site visited once before, next week", "Field staff in sales, surveys, agriculture and delivery", "No way to save a road that worked"],
        ["Walk back through unfamiliar lanes to a hotel or a parked car", "Tourists", "The fastest route isn't the one they walked and felt safe on"],
    ], [2.5, 2.0, 2.1]),
    ("p", [I("These groups are hypotheses. The field test in Section 13 checks them.")]),

    ("h1", "3. Goals"),
    ("twocol", ("What it must do", [
        "Bring someone back to where they started, along the road they came, in one tap",
        "Work on roads the map doesn't have",
        "Work with no mobile data",
        "Keep recordings on the phone unless the user chooses to share",
    ]), ("What it won't do (for now)", [
        "Be a fitness or hiking tracker with stats and a feed",
        "Replace normal navigation on mapped roads",
        "Change the base map from one person's trip",
        "Plan multi-stop trips or share roads with others",
    ])),

    # ------------------------------------------------------------------
    ("h1", "4. The solution"),
    ("p", ["Two buttons do the work. ", B("Track me"), " starts recording the road you take; no destination needed. ", B("Take me back"), " guides you along that same road in reverse."]),
    ("numbered", [
        "Tap Track me before you leave the main road, or any time during a trip.",
        "Ride the way you know, or ask locals. Tap Landmark to note \"left at the Hanuman temple\".",
        "When you get there, tap Arrived to see the road you took, how long it is and how long the way back will take.",
        "Tap Start. Maps guides you back on the same road and reads out your landmarks, reminding you that left and right are swapped now.",
        "If you take a wrong turn, the banner turns red, tells you how far off you are and points back to your road.",
    ]),
    ("p", ["The design uses the Google Maps Android app as it looks today. Colours, fonts, icons and layout were matched to screenshots of the live app. Take Me Back adds one chip next to Ask Maps and reuses everything else people already know: the navigation banner, the \"Then\" strip, the ETA sheet and the Directions layout."]),
    ("figure", "0b-compare.jpg", "Today's Google Maps (left, a screenshot from my phone) and the same screen with Take Me Back (right).", 5.0),
    ("pair", ("1-explore.jpg", "Start: one chip, introduced once by a tooltip"), ("2-recording.jpg", "Recording the road, with landmarks in your own words")),
    ("pair", ("3-arrived.jpg", "Arrived: your road, its time and its landmarks"), ("4-nav.jpg", "Take me back: the same road in reverse")),
    ("figure", "5-offroad.jpg", "Wrong turn: a red banner and a dotted line back to your road.", 3.2),
    ("p", ["Try every step in the ", L("prototype", PROTO), ". On a laptop, tap the map to ride; on a phone it can record with real GPS."]),

    # ------------------------------------------------------------------
    ("h1", "5. Requirements"),
    ("p", ["P0 is needed for launch, P1 soon after, P2 later. Each line has the test that says it's done."]),
    ("table", ["#", "Requirement", "Priority", "Done when", "In prototype"], [
        ["R1", "Start recording in one tap, from Explore or during navigation", "P0", "Recording starts within 2 s, a banner stays on screen, and a notification shows while Maps is in the background. No destination is asked for.", "Yes"],
        ["R2", "Record the real road, mapped or not", "P0", "Readings worse than 35 m are dropped and points under 4 m apart are merged. The line stays within 15 m of a reference GPS logger on 95% of its length.", "Yes"],
        ["R3", "Keep recording if Maps is closed or the phone restarts", "P0", "99% of test trips survive a forced close and a reboot.", "No"],
        ["R4", "Review the road on arrival", "P0", "Arrived shows the road, its length, time by bike, car and on foot, and the number of landmarks. Under 50 m recorded, it says there's nothing to retrace yet.", "Yes"],
        ["R5", "Guide back along the same road", "P0", "Guidance starts within 2 s. The arrow, distance left and ETA update with every reading. The trip ends within 30 m of the start.", "Yes"],
        ["R6", "Warn after a wrong turn", "P0", "More than 40 m off for 3 readings in a row turns the banner red, with the distance and a line to the nearest point of the road. Under 25 m it clears and guidance carries on from there.", "Yes"],
        ["R7", "Private by default", "P0", "Nothing leaves the phone without an opt-in. One road or all roads can be deleted at once.", "Yes"],
        ["R8", "Landmarks", "P1", "A note is pinned in under 1 s by typing, a suggestion or voice. On the way back it's read out 150 m ahead, with a reminder that left and right are swapped.", "Yes"],
        ["R9", "Save a road and use it again", "P1", "Saved roads show date, length and landmarks, and start from the home screen.", "Yes"],
        ["R10", "Work offline", "P1", "With data off, guidance, the road line, landmarks and warnings all work from GPS alone.", "No"],
        ["R11", "Voice in Indian languages", "P1", "Prompts and landmarks read in Hindi, Marathi, Kannada, Tamil, Telugu and Bengali.", "No"],
        ["R12", "Turns from the road's shape", "P1", "Bends over 35° are announced as left or right turns 100 m ahead.", "No"],
        ["R13", "Suggest Track me when leaving mapped roads", "P2", "A single prompt when the user leaves the road network, so nobody has to remember to start it. Apple's Backtrack has to be started by hand.", "No"],
        ["R14", "Share a missing road", "P2", "Opt-in, one road at a time, sent to map editing for review.", "No"],
        ["R15", "Wear OS and Android Auto", "P2", "The same guidance on the watch and the car screen.", "No"],
    ], [0.4, 1.7, 0.6, 3.0, 0.9]),

    ("h2", "5.1 Quality bar"),
    ("table", ["Area", "Target", "How we check"], [
        ["Battery", "Recording adds no more than 6% per hour on a mid-range Android phone with the screen off", "Drain test on 3 reference phones"],
        ["Accuracy", "90% of return trips end within 30 m of the start", "Field test with a reference GPS logger"],
        ["Speed", "Start and Arrived respond in under 2 s; position updates at least once a second while moving", "Automated UI tests"],
        ["Storage", "Under 1 MB per hour of recording; unsaved roads deleted after the retention period", "Tests on the on-device store"],
        ["Low-end phones", "Works on Android Go phones with 2 GB of RAM", "Device lab"],
        ["Accessibility", "TalkBack labels on every control, 48 dp touch targets, and colour is never the only signal", "Accessibility review"],
    ], [1.3, 3.4, 1.9]),

    ("h2", "5.2 Edge cases"),
    ("table", ["Situation", "What the user sees", "What happens"], [
        ["GPS drops in a tunnel, forest or narrow lane", "\"Weak GPS, still recording\"", "The gap is bridged with a dashed line and flagged on the way back"],
        ["Maps is closed or the phone restarts mid-trip", "\"Still recording your road\" notification", "Recording runs as a foreground service and saves every 10 s"],
        ["Battery below 15%", "\"Battery low. Save your road now?\"", "Offers to stop and save; samples less often"],
        ["User forgets to tap Arrived and goes home another way", "\"You seem to be back. End this road?\"", "Suggested after 15 minutes still, or near the start"],
        ["Part of the road is one-way in reverse", "\"This part may be one-way\" with a short detour", "Uses the map's one-way data where it has it, then rejoins the road"],
        ["The road is now blocked (flood, gate, closed bridge)", "Report, and \"Find another way\"", "Never forces the user down the recorded road"],
        ["User starts far from where the road ends", "\"You're 2 km from your road. Go to where it ends?\"", "Normal navigation to the road, then hands over"],
        ["Went on foot, coming back by bike", "Mode tabs on the Arrived screen", "Same road, different ETA"],
    ], [2.1, 2.2, 2.3]),

    # ------------------------------------------------------------------
    ("h1", "6. How we'd build it"),
    ("p", ["This is written from outside Google, so it names public Android and iOS building blocks and describes the internal pieces by what they need to do. The prototype already does the recording, the reversal, the guidance and the warning in the browser; what's left is making it robust on a real phone."]),
    ("table", ["Part", "Its job", "Approach"], [
        ["Recorder", "Collect location readings and save them", "Android FusedLocationProviderClient in a foreground service of type location; iOS Core Location with background updates"],
        ["Road store", "Keep roads and landmarks on the phone, encrypted", "The on-device store Timeline already uses"],
        ["Clean-up", "Remove jumps, simplify the line, snap to known roads", "Accuracy filters, Ramer–Douglas–Peucker simplification, and map matching (as in Newson and Krumm, 2009) only where a mapped road is within 15 m"],
        ["Reverser", "Turn the recording into a way back", "Reverse the points, find turns from changes in heading over 35°, and swap left and right in landmark hints"],
        ["Guidance", "Know where the user is on the road and what's next", "Match each reading to the nearest stretch of road ahead; 40 m to warn, 25 m to clear, 3 readings in a row so it doesn't flicker"],
        ["Screens and voice", "Show and speak the guidance", "Existing Maps navigation banner, ETA sheet and voice guidance"],
        ["Offline map", "Keep the map visible with no data", "While recording on data, cache map tiles in a 500 m band around the road"],
    ], [1.2, 2.2, 3.2]),
    ("h2", "6.1 Plan and team"),
    ("table", ["Stage", "Scope", "Rough time"], [
        ["Design review", "This PRD, UX flows, privacy and engineering design docs", "3 weeks"],
        ["Recorder and store", "Background recording, filters, encrypted store, delete", "6 weeks"],
        ["Guidance", "Reverser, guidance, wrong-turn warning, ETA", "6 weeks, overlapping from week 3"],
        ["Dogfood", "Internal build in Bengaluru and Pune; battery and accuracy tuning", "4 weeks"],
        ["Field-ready", "Landmarks, voice in 3 languages, offline map, accessibility", "6 weeks"],
        ["Testers to beta", "See Section 10", "8 to 12 weeks"],
    ], [1.6, 3.5, 1.5]),
    ("p", ["A rough sizing: 1 PM, 1 designer, a part-time researcher, 3 Android engineers, 1 iOS engineer from the field-ready stage, 1 navigation engineer and a part-time data scientist. The engineering lead would set the real numbers after the design review."]),

    # ------------------------------------------------------------------
    ("h1", "7. How we'll measure it"),
    ("p", ["Metrics follow Google's ", L("HEART framework", "https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/"), ". The targets are starting points to test, not findings."]),
    ("table", ["", "Goal", "Metric", "Target"], [
        ["Happiness", "People trust it to get them home", "Rating after a return trip", "4.3 out of 5 or better"],
        ["Engagement", "Used when it's needed", "Completed return trips per week", "North-star metric"],
        ["Adoption", "Found by the right people", "Share of off-map trips with Track me on", "Grows month on month"],
        ["Retention", "Used again next time", "Users who use it again within 60 days", "Set after the beta"],
        ["Task success", "Actually gets them back", "Returns ending within 30 m of the start", "90% or more"],
    ], [1.1, 1.9, 2.2, 1.4]),
    ("p", ["The north-star metric is completed return trips per week. It only grows when people both record a road and make it home on it."]),
    ("p", ["Things that must not get worse: battery use, Maps crash rate, navigation ratings, support contacts about wrong guidance, and uninstalls."]),
    ("p", ["Logging counts events like recording started, wrong-turn warning shown and return completed. It never logs the road itself, coordinates or landmark text."]),
    ("h2", "7.1 Experiment"),
    ("p", ["In the India beta, users are split at random. One group sees the Track me chip and its tooltip; the other sees today's Maps. The main measure is the share of users with at least one off-map trip who complete a return within 28 days. The test runs to the sample size the data scientist sets, with an automatic stop if crashes or battery complaints rise."]),

    # ------------------------------------------------------------------
    ("h1", "8. Impact"),
    ("table", ["For", "What changes", "How we'd see it"], [
        ["Riders and drivers off the map", "They get home on a road they know works, without asking around, with or without data", "Return trips, task success, ratings"],
        ["Field staff", "They reuse roads to sites and lose less time finding the way", "Saved roads used again"],
        ["Google Maps", "A reason to open Maps where it is weakest today, which builds trust in the markets Maps is growing in", "Retention of two-wheeler mode users in the test group"],
        ["The map (P2, opt-in)", "Shared roads show where the map is missing roads", "Roads shared and accepted by map editing"],
        ["Safety", "Fewer people sent down unknown roads on the way home", "Reports of wrong guidance on return trips"],
    ], [1.6, 3.0, 2.0]),
    ("p", ["Sizing needs Maps data, so here is the formula rather than a guess: weekly return trips = Maps users in India × the share who leave mapped roads in a week × the share who come back the same way × adoption. The field test measures the last two for one city."]),
    ("p", ["What could get worse: battery life, one more chip in a busy row, and trust in Maps as a whole if guidance fails once on a dark village road. That is why the accuracy bar comes before any launch."]),

    # ------------------------------------------------------------------
    ("h1", "9. Privacy, safety and legal"),
    ("table", ["Area", "Approach"], [
        ["Privacy", "Roads stay on the phone, like Timeline. A clear indicator while recording. Delete one road or all of them. Unsaved roads are deleted after a set period. Sharing is opt-in, one road at a time."],
        ["India's data law", ["Built around the consent and purpose limits of the ", L("Digital Personal Data Protection Act, 2023", "https://en.wikipedia.org/wiki/Digital_Personal_Data_Protection_Act,_2023"), ": the data is used only to guide the user back. Legal to confirm."]],
        ["Liability", "Guidance only follows a road the user just travelled. The wording is \"the road you came on\", never \"recommended route\". It never suggests new unmapped roads."],
        ["Safety", "Wrong-turn warning at 40 m, works without data, and handles one-way streets and closures. No typing while moving: voice or suggestions only."],
        ["Shared phones", "Saved roads can sit behind the phone's lock. Incognito mode turns recording off."],
    ], [1.4, 5.2]),

    # ------------------------------------------------------------------
    ("h1", "10. Rollout"),
    ("p", ["The feature ships behind a server flag, so it can be widened, narrowed or switched off without an app update."]),
    ("table", ["Stage", "Who", "Move on when"], [
        ["Field test", "10 riders around Pune, using the prototype", "6 of 10 would use it monthly, and 8 of 10 returns end within 30 m"],
        ["Dogfood", "Googlers in Bengaluru and Pune", "No launch-blocking bugs, 90% of returns within 30 m, battery on target"],
        ["Trusted testers", "About 500 two-wheeler riders in Maharashtra and Karnataka", "Rating of 4.0 or more, no safety incidents, privacy review passed"],
        ["India beta", "Android two-wheeler mode users at 1%, then 5%, then 20%", "Main metric up, guardrails flat"],
        ["India launch", "All Android users in India, then iPhone", "Launch reviews signed off, support ready in Indian languages"],
        ["Next markets", "Countries with many two-wheelers and thinly mapped rural roads", "Local voice prompts and a legal review in each country"],
    ], [1.3, 2.6, 2.7]),
    ("p", ["Each step waits 7 days to watch crashes and battery. The flag can switch the feature off for everyone within minutes, and recorded roads stay on the phone so people can still delete them. Any confirmed safety incident pauses the rollout until it's reviewed."]),
    ("p", ["Before launch: privacy, security, legal, accessibility, localisation, performance and reliability reviews, plus a Help Center article and a short video in Hindi and English. At launch, a one-time tooltip for people who leave mapped roads, with no push notifications."]),

    # ------------------------------------------------------------------
    ("h1", "11. Risks and limits"),
    ("table", ["Risk", "Likelihood", "What we do about it"], [
        ["People forget it exists, because it's needed only now and then", "High", "It lives inside Maps, not in a separate app, and P2 suggests it when someone leaves mapped roads"],
        ["Battery drain makes people turn it off", "Medium", "Adaptive sampling, a battery guardrail and a save prompt at 15%"],
        ["GPS drift triggers false warnings in dense lanes", "Medium", "3 readings in a row before warning; thresholds tuned on real trips"],
        ["People worry about being tracked", "Medium", "On the phone only, a clear indicator, and delete any time"],
        ["A retraced road has become unsafe", "Low", "Report and \"Find another way\" are always on screen"],
    ], [2.4, 1.0, 3.2]),
    ("p", ["Some things this document can't prove yet. It is written from outside Google, without Maps usage data, so the targets and estimates are proposals. The forum threads show that the need is real, not how many people have it. The prototype simulates the ride on a laptop and uses OpenStreetMap recoloured to look like Google Maps, so battery, background recording and GPS in dense lanes still need real-world testing. And retracing isn't always best: if the road in was a mistake, Maps should offer a better mapped road when it knows one."]),

    ("h1", "12. Open questions"),
    ("numbered", [
        "Should Track me start on its own when someone leaves mapped roads, or only suggest it?",
        "If Maps knows a faster road back, should it offer it, or always prefer the recorded road?",
        "How long should unsaved roads be kept: a day, a week or a month?",
        "Should landmarks be voice-first for riders, who can't type while riding?",
        "Where does the entry point work best: a chip on Explore, in the Directions sheet, or both?",
    ]),

    ("h1", "13. Next step: a field test"),
    ("numbered", [
        "Record a real trip to a village outside Pune and back, and film a 60-second demo.",
        "Give the prototype to 10 two-wheeler riders who often visit villages, for one week, with a short survey before and after.",
        "Include at least 2 hill or ghat roads and 2 returns after dark.",
        "Pass if 6 of 10 riders would use it monthly or more, and 8 of 10 returns end within 30 m of the start.",
    ]),

    ("h1", "Sources"),
    ("bullets", [
        [L("Google Maps Help: How can I reverse my route? (2019)", "https://support.google.com/maps/thread/14807989/how-can-i-reverse-my-route?hl=en")],
        [L("Google Maps Help: How do I replicate a driving route from my Timeline? (2021)", "https://support.google.com/maps/thread/130191830/how-do-i-replicate-a-driving-route-from-my-timeline?hl=en")],
        [L("Google support: Timeline on your device", "https://support.google.com/maps/answer/14169818")],
        [L("ThePrint: digitally coding every road in India's villages", "https://theprint.in/india/govts-ambitious-country-roads-project-name-digitally-code-every-road-in-indias-6-lakh-villages/2963810/")],
        [L("Apple: Backtrack on Apple Watch", "https://support.apple.com/en-gw/guide/watch/apd25bfcec3f/watchos")],
        [L("MacRumors: Series 6 Compass backtracking issues", "https://forums.macrumors.com/threads/series-6-compass-backtracking-issues.2359022"), " · ", L("Backtrack discussion", "https://forums.macrumors.com/threads/lost-how-to-use-backtrack-on-apple-watch-to-retrace-your-steps.2364129/page-4")],
        [L("OsmAnd #18792", "https://github.com/osmandapp/OsmAnd/discussions/18792"), " · ", L("OsmAnd #20015", "https://github.com/osmandapp/OsmAnd/discussions/20015"), " · ", L("OsmAnd group: Reverse a GPX track", "https://groups.google.com/g/osmand/c/MZpQPGwupEw")],
        [L("Google India blog: India-first Maps features", "https://blog.google/intl/en-in/products/explore-communicate/google-maps-in-india-supercharged-with-gemini-and-new-india-first-features/")],
        [L("Rodden, Hutchinson and Fu: the HEART framework (Google Research)", "https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/")],
        [L("Working prototype", PROTO), " · ", L("Code and screens on GitHub", REPO)],
    ]),
]

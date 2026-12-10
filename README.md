# Take Me Back

**Retrace the exact road you came on, in Google Maps.** A product concept with a working prototype and a full PRD.

- **Try it:** https://ashu0852.github.io/take-me-back/app/
- **Read the PRD:** [Take-Me-Back-PRD.pdf](Take-Me-Back-PRD.pdf)
- **Evidence sheet:** [evidence.xlsx](evidence.xlsx)

![The flow in five screens](shots/annotated/0-storyboard.png)

## The problem
On village roads, new layouts and trek routes, Google Maps often doesn't know the road, so people reach a place by asking locals. Getting back is the same problem in reverse, and "directions home" plans a fresh route, not the road you just took.

## The idea
- **Track me**: one tap records the road you actually take, mapped or not.
- **Take me back**: guides you along that same road in reverse, reads back your own landmarks, and warns you if you stray more than 40 m.

## Try the prototype
Open the link above on a laptop or phone.
1. Tap **Track me**, then **Simulate** (or **Watch a 30-second demo**).
2. Tap anywhere on the map to ride there on real roads. Tap **Landmark** to note a turn.
3. Tap **Arrived**, then **Start**.
4. On the way back, tap the map away from the purple line to take a wrong turn.

You can also search a place or tap the map to drop a pin, then tap **Track me there**. On a phone, **Start recording with GPS** records your real road; nothing leaves the device.

## What's here
| Path | What |
|---|---|
| `app/` | The prototype: one HTML file (MapLibre GL) |
| `Take-Me-Back-PRD.pdf` / `.docx` | The PRD |
| `shots/` | Screenshots and annotated screens |
| `build_prd.py`, `build_all.sh` | Rebuild the PRD (python-docx, mammoth, headless Chrome) |
| `annotate.py`, `build_evidence.py` | Annotated screens and the evidence sheet |

## Credits
A concept, not affiliated with or endorsed by Google. Map data © OpenStreetMap contributors, tiles by OpenFreeMap, routing by OSRM, search by Nominatim and Photon.

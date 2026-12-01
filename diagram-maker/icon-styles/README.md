# Icon styles

Four icon sets, each in its own look. `default` is the skill's own set; the other three have the same 92 icons with the same names, so a diagram can switch between them by changing only the set's name.

| Set | Looks like |
|---|---|
| `default` | Hand-drawn ink line with an orange accent: people, AI agents, things and places, notification icons |
| `lilac-ink` | Black ink line with soft lilac fills |
| `red-blue` | Bold outline with flat red and blue |
| `textured-print` | Warm printed look with grain, teal and terracotta |

Use `default` unless the person asks for another set or picks one in the panel. The robot (`agents/agent`) and the notification icons come from `default` whatever the set.

## How the sets are stored

Each set is one sheet image, `<set>.webp`, with an index, `<set>.json`. Claude only accepts skills of up to 200 files, so the icons can't be separate files here. In the sheet every icon sits in a 256 × 256 cell; the index gives each icon's column and row by its name, for example `"technology/server": [6, 7]`.

Cut out the icons a diagram needs into the board's folder, then use them like any picture:

```python
import json
from PIL import Image
s = "red-blue"
ix = json.load(open(f"icon-styles/{s}.json")); sheet = Image.open(f"icon-styles/{s}.webp"); c = ix["cell"]
for name in ["technology/server", "people/barista"]:
    col, row = ix["icons"][name]
    sheet.crop((col * c, row * c, (col + 1) * c, (row + 1) * c)).save(name.replace("/", "-") + ".png")
```

**Size:** show them up to 128 px on the board, so the export at double size stays sharp. The originals are in `icon-library/` at the top of the repository: SVGs for `default`, full-size PNGs for the others.

## Icons in the default set

**people** (30): assistant, client, courier, everyone else, guest booking, guest browsing, linda approving, linda reviewing, manager approving, maya editing, maya emailing, maya happy, meeting room, peter asking, peter client file, peter crash, peter fixed, peter hotel, peter locked out, peter meeting room, peter rating, peter reading, peter unboxing, peter workaround, peter working, peter worried, reviewer, security analyst, team lead, technician

**agents** (8): agent collector, agent critic, agent designer, agent integrator, agent orchestrator, agent researcher, agent writer, agent

**things** (26): budget, calendar mail, chat channel, code, delivery truck, hotel wifi, house, install, intake form, knowledge base, laptop error, laptop new, listings, locked file, lost laptop, map pins, monitor, phone, record, scam email, stars, ticket, town, update, warehouse, website

**notifications** (9): alert, error, heads up, information, manual action, notification bell, question, success checkbox, success

## Icons in the other three sets

**commerce** (12): card terminal, coffee cup, contract, credit card, megaphone, parcel, pickup shelf, price tag, receipt, shopping bag, shopping cart, tablet pos

**health-transport** (6): airplane, ambulance, bicycle, car, helicopter, organ cooler

**people** (33): barista, cook, developer, doctor, driver car, family, farmer, film crew, friends table, handover, marketer, nurse, older adult, patient bed, person bike, person fingerprint, person frustrated, person neutral, person pleased, person scanning, person waiting, person walking in, pilot, police officer, seller packing, shop owner, shopper cart, store associate, student, surgeon, teacher, traveller suitcase, viewer couch

**places** (10): airport, bank, cafe, data center, factory, hospital, office building, port, restaurant kitchen, storefront

**research** (6): clapperboard, light bulb, speech quote, sticky notes, stopwatch, target

**smart-lock** (7): lock assembled, lock battery, lock deadbolt, lock keypad, lock motor, lock thumbturn, lock wifi

**storyboard** (6): story at counter, story cant find, story enjoying, story phone at home, story staff helps, story walking

**technology** (12): api, bar chart, cache box, camera phone, cloud, database, gear flow, key, magnifier, router, server, smart tv

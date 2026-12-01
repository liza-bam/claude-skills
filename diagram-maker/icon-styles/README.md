# Icon styles

Four icon sets, each in its own look. Each look in the panel comes with one; the person can change it under Adjust.

| Set | Looks like | Comes with |
|---|---|---|
| `default` | Hand-drawn ink line with an orange accent: people, AI agents, things and places, notification icons | Default |
| `simple` | Plain outline icons, one colour: Material Symbols, 3,945 icons | Blueprint |
| `red-blue` | Bold outline with flat red and blue | Neo-brutalism |
| `textured-print` | Warm printed look with grain, teal and terracotta | Print |

The robot (`agents/agent`) and the notification icons come from `default` whatever the set.

## Getting icons

Run `icons.py` in the board's folder; it writes each icon there, then use it like any picture:

```
python3 icons.py default people/guest-booking things/website     # PNG
python3 icons.py red-blue people/barista technology/server       # PNG
python3 icons.py simple person storefront mobile_3               # SVG in the ink colour; --color "#hex" for another
python3 icons.py simple --find phone                             # names that contain a word
```

`default`, `red-blue` and `textured-print` are each one sheet image (`<set>.webp`, 256 px cells) with an index (`<set>.json`): Claude accepts skills of up to 200 files, so the icons can't be separate files. `red-blue` and `textured-print` have the same 92 icons under the same names. `simple` is `simple.json`: the SVG outline of every Material Symbols icon (outlined, weight 400) by its Material name. Material Symbols are by Google, under the Apache License 2.0 (`LICENSE-material-symbols.txt`).

**Size:** show the sheet icons up to 128 px on the board, so the export at double size stays sharp; `simple` icons are vectors and stay sharp at any size. The originals of the sheet sets are in `icon-library/` at the top of the repository.

## Icons in the default set

**people** (30): assistant, client, courier, everyone else, guest booking, guest browsing, linda approving, linda reviewing, manager approving, maya editing, maya emailing, maya happy, meeting room, peter asking, peter client file, peter crash, peter fixed, peter hotel, peter locked out, peter meeting room, peter rating, peter reading, peter unboxing, peter workaround, peter working, peter worried, reviewer, security analyst, team lead, technician

**agents** (8): agent collector, agent critic, agent designer, agent integrator, agent orchestrator, agent researcher, agent writer, agent

**things** (26): budget, calendar mail, chat channel, code, delivery truck, hotel wifi, house, install, intake form, knowledge base, laptop error, laptop new, listings, locked file, lost laptop, map pins, monitor, phone, record, scam email, stars, ticket, town, update, warehouse, website

**notifications** (9): alert, error, heads up, information, manual action, notification bell, question, success checkbox, success

## Icons in red-blue and textured-print

**commerce** (12): card terminal, coffee cup, contract, credit card, megaphone, parcel, pickup shelf, price tag, receipt, shopping bag, shopping cart, tablet pos

**health-transport** (6): airplane, ambulance, bicycle, car, helicopter, organ cooler

**people** (33): barista, cook, developer, doctor, driver car, family, farmer, film crew, friends table, handover, marketer, nurse, older adult, patient bed, person bike, person fingerprint, person frustrated, person neutral, person pleased, person scanning, person waiting, person walking in, pilot, police officer, seller packing, shop owner, shopper cart, store associate, student, surgeon, teacher, traveller suitcase, viewer couch

**places** (10): airport, bank, cafe, data center, factory, hospital, office building, port, restaurant kitchen, storefront

**research** (6): clapperboard, light bulb, speech quote, sticky notes, stopwatch, target

**smart-lock** (7): lock assembled, lock battery, lock deadbolt, lock keypad, lock motor, lock thumbturn, lock wifi

**storyboard** (6): story at counter, story cant find, story enjoying, story phone at home, story staff helps, story walking

**technology** (12): api, bar chart, cache box, camera phone, cloud, database, gear flow, key, magnifier, router, server, smart tv

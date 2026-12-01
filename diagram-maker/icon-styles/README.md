# Icon styles

Three extra icon sets, each in its own look. Every set has the same 92 icons with the same names, so a diagram can switch sets by changing only the set's name.

| Set | Looks like |
|---|---|
| `lilac-ink` | Black ink line with soft lilac fills |
| `red-blue` | Bold outline with flat red and blue |
| `textured-print` | Warm printed look with grain, teal and terracotta |

The default pictures, in `pictures/`, stay the main set. Use an icon set when the person asks for it or picks it in the panel.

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

**Size:** show them up to 128 px on the board, so the export at double size stays sharp. The full-size PNG originals are in `icon-library/` at the top of the repository.

## Icons in every set

**commerce** (12): card terminal, coffee cup, contract, credit card, megaphone, parcel, pickup shelf, price tag, receipt, shopping bag, shopping cart, tablet pos

**health-transport** (6): airplane, ambulance, bicycle, car, helicopter, organ cooler

**people** (33): barista, cook, developer, doctor, driver car, family, farmer, film crew, friends table, handover, marketer, nurse, older adult, patient bed, person bike, person fingerprint, person frustrated, person neutral, person pleased, person scanning, person waiting, person walking in, pilot, police officer, seller packing, shop owner, shopper cart, store associate, student, surgeon, teacher, traveller suitcase, viewer couch

**places** (10): airport, bank, cafe, data center, factory, hospital, office building, port, restaurant kitchen, storefront

**research** (6): clapperboard, light bulb, speech quote, sticky notes, stopwatch, target

**smart-lock** (7): lock assembled, lock battery, lock deadbolt, lock keypad, lock motor, lock thumbturn, lock wifi

**storyboard** (6): story at counter, story cant find, story enjoying, story phone at home, story staff helps, story walking

**technology** (12): api, bar chart, cache box, camera phone, cloud, database, gear flow, key, magnifier, router, server, smart tv

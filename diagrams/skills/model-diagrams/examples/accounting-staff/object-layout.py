"""Hand layout of the accounting staff object model (reference example). Run in the work folder: PYTHONPATH=<skill>/scripts python3 object-layout.py object-model.json"""

from layout_kit import *

POS = dict(
    company=(1220, 130), dimension=(2800, 130), contact=(3800, 130), person=(5940, 130),
    account=(1220, 930), rule=(60, 1700), recon=(1220, 1700), line=(1220, 2840), receipt=(1220, 3900),
    mapping=(2560, 930), entry=(2560, 1600),
    invoice=(3800, 1900), payment=(3800, 3000),
    bill=(5040, 930), billpay=(5040, 3200),
    action=(6280, 930), bookmark=(7440, 930), ping=(7440, 1500), message=(7440, 2100), report=(7440, 2800), feed=(7440, 3500),
)
use(POS)
PAD = dict(base=(60, 130, 60, 60), bank=(100, 130, 60, 60), ic=(220, 130, 60, 60), invoices=(60, 130, 60, 150),
           bills=(60, 130, 60, 60), work=(60, 130, 240, 60))

ROUTES = {
    ("company", "account", "has"): path(bot("company", 1650), top("account", 1650)),
    ("account", "line", "has"): path(west("account", 330), ("h", 1100), ("v", Y("line") + 500), west("line", 500)),
    ("account", "recon", "is reconciled in"): path(bot("account", 1400), top("recon", 1400)),
    ("recon", "line", "clears"): path(bot("recon", 1400), top("line", 1400)),
    ("rule", "line", "posts"): path(bot("rule", 400), ("v", Y("line") + 700), west("line", 700)),
    ("dimension", "line", "tags"): path(bot("dimension", 3560), ("v", 2700), ("h", 2240), ("v", Y("line") + 200), east("line", 200)),
    ("contact", "line", "appears on"): path(bot("contact", 3860), ("v", 760), ("h", 3630), ("v", 2770), ("h", 2300), ("v", Y("line") + 360), east("line", 360)),
    ("line", "receipt", "has"): path(bot("line", 1500), top("receipt", 1500)),
    ("contact", "bill", "sends"): path(bot("contact", 4500), ("v", Y("bill") + 300), west("bill", 300)),
    ("contact", "invoice", "gets"): path(bot("contact", 4100), top("invoice", 4100)),
    ("person", "bill", "approves"): path(bot("person", 6000), ("v", Y("bill") + 400), east("bill", 400)),
    ("bill", "billpay", "is paid by"): path(bot("bill", 5600), top("billpay", 5600)),
    ("account", "billpay", "pays"): path(west("account", 200), ("h", 20), ("v", 4500), ("h", 4950), ("v", Y("billpay") + 500), west("billpay", 500)),
    ("line", "billpay", "shows"): path(east("line", 660), west("billpay", 300)),
    ("invoice", "payment", "is paid by"): path(bot("invoice", 4100), top("payment", 4100)),
    ("line", "payment", "shows"): path(east("line", 460), west("payment", 300)),
    ("bill", "invoice", "is linked to"): path(bot("bill", 5160), ("v", Y("invoice") + 600), east("invoice", 600)),
    ("account", "entry", "is posted in"): path(east("account", 420), ("h", 2400), ("v", Y("entry") + 300), west("entry", 300)),
    ("dimension", "entry", "tags"): path(bot("dimension", 3560), ("v", 2700), ("h", 2440), ("v", Y("entry") + 850), west("entry", 850)),
    ("account", "mapping", "is mapped in"): path(east("account", 300), west("mapping", 300)),
    ("person", "action", "is assigned"): path(bot("person", 6400), top("action", 6400)),
    ("person", "bookmark", "keeps"): path(bot("person", 6650), ("v", 720), ("h", 7800), top("bookmark", 7800)),
    ("person", "ping", "gets"): path(bot("person", 6720), ("v", 680), ("h", 8380), ("v", Y("ping") + 200), east("ping", 200)),
    ("person", "message", "writes"): path(bot("person", 6780), ("v", 650), ("h", 8420), ("v", Y("message") + 200), east("message", 200)),
    ("company", "report", "is covered by"): path(top("company", 1400), ("v", -60), ("h", 8460), ("v", Y("report") + 200), east("report", 200)),
    ("company", "feed", "has"): path(top("company", 1300), ("v", -120), ("h", 8500), ("v", Y("feed") + 200), east("feed", 200)),
}
save(POS, PAD, ROUTES)

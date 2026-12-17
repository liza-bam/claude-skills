"""Hand layout of the accounting staff data model (reference example). Run in the work folder: PYTHONPATH=<skill>/scripts python3 data-layout.py data-model.json"""

from layout_kit import *

POS = dict(
    company=(1120, 130), dimension=(3660, 130), contact=(4620, 130), person=(6380, 130),
    account=(1120, 930), rule=(60, 1700), recon=(1120, 1700), line=(1120, 2560), receipt=(1120, 3640),
    mapping=(2450, 930), entry=(3450, 930), jline=(2450, 1830), alloc=(3450, 1830),
    invoice=(4560, 1830), payment=(4560, 3100),
    bill=(5680, 930), billpay=(5680, 3700),
    action=(6800, 930), bookmark=(7760, 930), feed=(6800, 1630), ping=(7760, 1630), message=(6800, 2330), report=(7760, 2330),
)
use(POS)
PAD = dict(base=(60, 130, 60, 60), bank=(100, 130, 60, 60), ic=(210, 130, 60, 60), invoices=(60, 130, 60, 160),
           bills=(60, 130, 60, 60), work=(60, 130, 60, 60))

ROUTES = {  # (child, fk) -> route from parent to child
    ("company", "account", "company"): path(bot("company", 1500), top("account", 1500)),
    ("account", "recon", "account"): path(bot("account", 1300), top("recon", 1300)),
    ("recon", "line", "cleared in"): path(bot("recon", 1300), top("line", 1300)),
    ("account", "line", "account"): path(west("account", 400), ("h", 990), ("v", west_row("line", "account")[1]), west_row("line", "account")),
    ("rule", "line", "bank rule"): path(bot("rule", 440), ("v", west_row("line", "bank rule")[1]), west_row("line", "bank rule")),
    ("line", "receipt", "bank line it matches"): path(bot("line", 1500), top("receipt", 1500)),
    ("account", "mapping", "due to account"): path(east("account", 330), west_row("mapping", "due to account")),
    ("account", "jline", "account"): path(east("account", 440), ("h", 2300), ("v", west_row("jline", "account")[1]), west_row("jline", "account")),
    ("dimension", "jline", "dimension"): path(bot("dimension", 4360), ("v", 2450), ("h", 2380), ("v", west_row("jline", "dimension")[1]), west_row("jline", "dimension")),
    ("dimension", "line", "dimension"): path(bot("dimension", 4360), ("v", 2450), ("h", 2090), ("v", east_row("line", "dimension")[1]), east_row("line", "dimension")),
    ("contact", "line", "customer or vendor"): path(bot("contact", 4680), ("v", 600), ("h", 4430), ("v", 2520), ("h", 2160),
                                         ("v", east_row("line", "customer or vendor")[1]), east_row("line", "customer or vendor")),
    ("contact", "invoice", "customer"): path(bot("contact", 4900), top("invoice", 4900)),
    ("contact", "bill", "vendor"): path(bot("contact", 5250), ("v", west_row("bill", "vendor")[1]), west_row("bill", "vendor")),
    ("person", "bill", "waiting on"): path(bot("person", 6560), ("v", east_row("bill", "waiting on")[1]), east_row("bill", "waiting on")),
    ("person", "action", "assigned to"): path(bot("person", 6900), top("action", 6900)),
    ("person", "bookmark", "user"): path(bot("person", 7080), ("v", 760), ("h", 8000), top("bookmark", 8000)),
    ("bill", "invoice", "linked bill, between companies"): path(bot("bill", 5800), ("v", east_row("invoice", "linked bill, between companies")[1]),
                                                       east_row("invoice", "linked bill, between companies")),
    ("bill", "billpay", "bill"): path(bot("bill", 6100), top("billpay", 6100)),
    ("invoice", "payment", "invoice"): path(bot("invoice", 4900), top("payment", 4900)),
    ("line", "payment", "bank line"): path(east("line", 740), ("h", 4450), ("v", west_row("payment", "bank line")[1]), west_row("payment", "bank line")),
    ("line", "billpay", "bank line"): path(east("line", 800), ("h", 4380), ("v", 4330), ("h", 5560), ("v", west_row("billpay", "bank line")[1]),
                                   west_row("billpay", "bank line")),
    ("account", "billpay", "paid from"): path(west("account", 300), ("h", 20), ("v", 4420), ("h", 6560), ("v", east_row("billpay", "paid from")[1]),
                                   east_row("billpay", "paid from")),
    ("entry", "alloc", "entry"): path(bot("entry", 3830), top("alloc", 3830)),
    ("entry", "jline", "entry"): path(bot("entry", 3500), ("v", 1700), ("h", 2900), top("jline", 2900)),
}
save(POS, PAD, ROUTES)

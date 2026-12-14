"""Northwind Manufacturing. Integer minor units; every amount is in document currency."""
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP

ORIGIN = date(2026, 7, 1)
AS_OF = date(2026, 11, 30)
PLANTS = ("East Foundry", "River Assembly", "North Depot", "Mill Service")
FAMILIES = (
    ("Motion", "bearing cage", "thrust washer", "EA"),
    ("Castings", "brake housing", "alignment dowel", "EA"),
    ("Fluid", "valve bonnet", "PTFE seat", "EA"),
    ("Controls", "relay board", "terminal strip", "EA"),
    ("Fastener", "stud kit", "lock ring", "KIT"),
    ("Packing", "returnable tote", "liner sleeve", "EA"),
    ("Drive", "coupling hub", "shim pack", "EA"),
    ("Filtration", "filter bowl", "seal cartridge", "EA"),
)
PREFIX = ("Alder", "Cobalt", "Elm", "Fir", "Garnet", "Harbor", "Juniper", "Linden",
          "Mica", "Ochre", "Pine", "Quartz", "Reed", "Slate", "Tern", "Umber")
MONEY = ("USD", "EUR", "GBP", "CAD")
RATES = dict(USD="1.00", EUR="1.08", GBP="1.29", CAD="0.74")
SIZES = ("pilot", "service", "production", "rebuild")
HOLD_CAUSES = {
    "price": ("unit price exceeds the PO", "buyer", "signed price amendment"),
    "short": ("short delivery at the dock", "receiving", "signed count sheet"),
    "quality": ("received against blocked stock", "quality", "inspection release"),
}


def rounded(value):
    return int(Decimal(value).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def vendors():
    return [dict(vendor_id=f"V-{n+1:04}", legal_name=f"{p} {f[0]} Works", currency=MONEY[(a+b) % 4],
                 payment_terms_days=(15, 30, 45, 60)[(a+2*b) % 4], commodity=f[0])
            for n, (a, p, b, f) in enumerate((a,p,b,f) for a,p in enumerate(PREFIX)
                                              for b,f in enumerate(FAMILIES))]


def transaction(i):
    """Public deterministic fixture keys also used by printed invoices and goldens."""
    a = (i - 1) % 128
    fam = FAMILIES[a % 8]
    cur = MONEY[(a // 8 + a % 8) % 4]
    term = (15, 30, 45, 60)[(a // 8 + 2*(a % 8)) % 4]
    purchase_day = ORIGIN + timedelta(days=(i * 13 + i // 128) % 142)
    issued = purchase_day + timedelta(days=4)
    cause = ("price", "short", "quality")[i % 3] if (i + (i-1)//128) % 4 == 1 else ""
    items = []
    for j in (1, 2):
        qty = (1 + (7*i+j*11) % 108) * (4 if i % 7 == 0 else 1)
        price = 100 + (617*i+j*83) % 24599
        billed = rounded(Decimal(price)*Decimal("1.045")) if cause == "price" and j == 1 else price
        items.append(dict(line_no=j, sku=f"{fam[0][:3].upper()}-{100+j}", description=fam[j],
                          quantity=qty, unit_minor=billed, po_unit_minor=price, uom=fam[3], line_minor=qty*billed))
    net = sum(l["line_minor"] for l in items)
    base = sum(l["quantity"]*l["po_unit_minor"] for l in items)
    tax_bp = (0, 750, 2000, 500)[MONEY.index(cur)]
    tax = rounded(Decimal(net*tax_bp)/10000)
    due = issued + timedelta(days=term)
    status = "hold" if cause else ("paid" if due <= AS_OF else "scheduled")
    return dict(invoice_id=f"NW-IV-{i:05}", vendor_id=f"V-{a+1:04}", po_id=f"NW-PO-{i:05}",
                center_id=f"CC-{1+(i-1)%24:02}", vendor=f"{PREFIX[a//8]} {fam[0]} Works",
                ordered_on=str(purchase_day), issued_on=str(issued), due_on=str(due), currency=cur, items=items,
                tax_bp=tax_bp, net_minor=net, tax_minor=tax, gross_minor=net+tax, po_minor=base,
                usd_minor=rounded(Decimal(base)*Decimal(RATES[cur])), status=status, cause=cause,
                reason="MATCH-FAIL" if cause else "")


def chain(t):
    return (["buyer's manager"] + (["plant controller"] if t["usd_minor"] > 1000000 else []) +
            (["CFO"] if t["usd_minor"] > 10000000 else []))


def tables(rng, ctx):
    out = {k: [] for k in ("purchase_orders","po_lines","goods_receipts","invoices","payments","gl_entries","approvals")}
    limit = 8 if ctx.get("small") else 1200
    out["vendors"] = vendors()[:limit]
    out["cost_centers"] = [dict(center_id=f"CC-{i+1:02}", plant=PLANTS[i%4],
                                description=("fabrication","maintenance","assembly","dispatch","toolroom","inspection")[i//4])
                           for i in range(min(limit,24))]
    for i in range(1, limit+1):
        t = transaction(i)
        def part(*keys):
            return {k:t[k] for k in keys}
        out["purchase_orders"].append(dict(**part("po_id","vendor_id","center_id","ordered_on","currency","usd_minor"),
                                           net_minor=t["po_minor"]))
        for l in t["items"]:
            j = l["line_no"]
            out["po_lines"].append(dict(**part("po_id"), line_no=j, sku=l["sku"], description=l["description"],
                                        ordered_qty=l["quantity"], unit_minor=l["po_unit_minor"], uom=l["uom"]))
            out["goods_receipts"].append(dict(**part("po_id"), line_no=j, receipt_id=f"GR-{i:05}-{j}",
                received_on=t["issued_on"], received_qty=l["quantity"]-int(t["cause"]=="short" and j==1),
                location="QA-HOLD" if t["cause"]=="quality" and j==1 else f"BIN-{1+i%19:02}",
                delivery_note=f"DN-{i:05}"))
        out["invoices"].append(part("invoice_id","vendor_id","po_id","issued_on","due_on","currency","net_minor",
                                    "tax_minor","gross_minor","status","reason"))
        for j,role in enumerate(chain(t),1):
            out["approvals"].append(dict(**part("po_id"),sequence_no=j,approver_role=role,decision="approved",
                                         decided_on=t["ordered_on"]))
        if t["status"]=="hold":
            continue
        entries = [("stock-clearing", t["net_minor"]), ("trade-payables", -t["gross_minor"])]
        if t["tax_minor"]:
            entries.append(("input-tax", t["tax_minor"]))
        if t["status"]=="paid":
            out["payments"].append(dict(**part("invoice_id","currency"),payment_id=f"PAY-{i:05}",
                                        settled_on=t["due_on"],amount_minor=t["gross_minor"],run_ref=f"RUN-{t['due_on']}"))
            entries.extend([("trade-payables", t["gross_minor"]),("cash-clearing",-t["gross_minor"])])
        for j,(account,value) in enumerate(entries):
            settle = account=="cash-clearing" or (account=="trade-payables" and value>0)
            out["gl_entries"].append(dict(**part("invoice_id","center_id","currency"),entry_id=f"GL-{i:05}-{j}",
                journal_id=f"{'PAY' if settle else 'INV'}-J-{i:05}",account=account,
                posted_on=t["due_on" if settle else "issued_on"],signed_minor=value))
    # Insertion order also works for loaders with immediate foreign-key checks.
    return {k:out[k] for k in ("vendors","cost_centers","purchase_orders","po_lines","goods_receipts","invoices",
                                "payments","gl_entries","approvals")}


def messages(i, rng):
    t = transaction(i)
    item = t["items"][0]
    plant = PLANTS[(i-1)%4]
    ref = t["invoice_id"]
    if t["cause"]:
        cause,owner,evidence = HOLD_CAUSES[t["cause"]]
        question = f"{plant} intake has {ref} on hold: {cause}. Can {owner} attach the {evidence} to {t['po_id']}?"
        reply = f"I found line 1 ({item['sku']}) under delivery DN-{i:05}. No release yet. Sending the original to {owner}."
    else:
        question,reply = rng.choice([
            (f"Checking our statement from {t['vendor']}: is {ref} in this week's run?",
             f"The due date is {t['due_on']}. Use the ledger status '{t['status']}', not the remittance email date."),
            (f"Does the {item['description']} charge belong to {t['center_id']}? Our statement shows only {ref}.",
             f"Yes. {t['po_id']} carries {t['center_id']}; keep the charge in {t['currency']} until consolidation."),
            (f"Our copy for {plant} cuts off the quantity column. What did {t['vendor']} bill on {ref}?",
             f"Line 1 says {item['quantity']} {item['uom']} of {item['sku']}. The receipt key is GR-{i:05}-1."),
            (f"Is the second line on {ref} another invoice? Dispatch sent the same packing slip twice.",
             f"No, both lines belong on {t['po_id']}. Use vendor plus invoice number for the duplicate check."),
        ])
    return question, reply


def threads(rng, ctx):
    result = []
    for i in range(1, 4 if ctx.get("small") else 193):
        t=transaction(i)
        q,a=messages(i,rng)
        if t["cause"]:
            why,owner,evidence=HOLD_CAUSES[t["cause"]]
            chat=(f"Intake flagged {t['invoice_id']} for {t['vendor']}: {why}. Is this on the exception queue?",
                  f"Yes, APX-{i:05}-1. {owner.capitalize()} owns the {evidence}; nothing in chat releases the hold.")
            channel="ap-match-desk"
        elif t["status"]=="paid":
            chat=rng.choice([
                (f"Close workpaper has {t['invoice_id']} under {t['center_id']}. Can I tie it to a settlement?",
                 f"Use PAY-{i:05}, value date {t['due_on']}. Keep the {t['currency']} ledger and the advice together."),
                (f"Did {t['vendor']} clear on the original invoice or a second remittance?",
                 f"One payment, PAY-{i:05}, against {t['invoice_id']}. No second liability on {t['po_id']}.")])
            channel="finance-close"
        else:
            chat=(f"Proposal review: can I tell {t['vendor']} that {t['invoice_id']} settled?",
                  f"Not from a schedule. Terms put it due {t['due_on']}. Wait for the accepted payment return.")
            channel="treasury-proposals"
        for kind,names,room in [("email",(f"statements@{t['vendor'].split()[0].lower()}.example","ap@northwind.example"),"AP correspondence"),
                               ("chat",("Raj Menon","Olga Brandt"),channel)]:
            bodies=(q,a) if kind=="email" else chat
            day=t["due_on" if t["status"]=="paid" else "issued_on"]
            result.append(dict(id=f"{kind}-handoff-{i:04}",kind=kind,subject=f"{t['invoice_id']} / {t['vendor']}",
                channel=room,acl=["finance"],defects=[],messages=[
                    {"from":names[j],"to":[names[1-j]],"cc":[],"at":f"{day}T{9+j:02}:{i%60:02}:00Z",
                     "body":body,"attachments":[]} for j,body in enumerate(bodies)]))
    return result


def records(rng,ctx):
    result=[]
    for i in range(1,9 if ctx.get("small") else 1201):
        t=transaction(i)
        if not t["cause"]:
            continue
        cause,owner,evidence=HOLD_CAUSES[t["cause"]]
        item=t["items"][0]
        details={
            "quality": [f"First receipt went to QA-HOLD. {item['quantity']} {item['uom']} are billed at the line price.",
                        f"Inspect the blocked portion on GR-{i:05}-1 before treating all {item['quantity']} units as available.",
                        f"Driver note DN-{i:05} supports arrival only. A disposition is missing."],
            "short": [f"Invoice says {item['quantity']}; receipt shows {item['quantity']-1}. Confirm whether the loose piece came later.",
                      f"Dock sheet GR-{i:05}-1 is one {item['uom']} below the billed quantity.",
                      f"Count at the gate was {item['quantity']-1}; buyer is chasing the remaining piece on DN-{i:05}."],
            "price": [f"PO unit price is {item['po_unit_minor']} minor units; capture read {item['unit_minor']}.",
                      f"Supplier billed {item['unit_minor']} minor units per {item['uom']}; check amendment history, not the statement total.",
                      f"No signed amendment for the additional {item['unit_minor']-item['po_unit_minor']} minor units per unit."],
        }[t["cause"]]
        for stage in range(4):
            shift=rng.choice(("day shift","swing shift","receiving desk","plant office"))
            note=(f"{shift.capitalize()} flagged {cause} on {t['items'][0]['description']}. AP parked the liability.",
                  f"The supplier sent a statement for {t['vendor_id']}. It is not a {evidence}. Waiting on {owner}.",
                  f"Buyer review requested for {t['po_id']}, line 1. Do not offset against a different delivery.",
                  f"Close desk needs gross exposure in {t['currency']}. No clearance from {owner} as of this snapshot.")[stage]
            opened=date.fromisoformat(t["issued_on"])+timedelta(days=stage)
            ref=f"APX-{i:05}"
            result.append(dict(id=f"{ref}-{stage+1}",case_group=ref,invoice_id=t["invoice_id"],po_id=t["po_id"],
                title=("Intake discrepancy","Evidence chase","Procurement review","Period-end exposure")[stage],
                owner=("accounts payable",owner,"procurement","financial controlling")[stage],
                description=f"{note} {rng.choice(details)} Case group {ref}; {t['vendor']} / {t['center_id']}.",
                evidence_ref=(f"GR-{i:05}-1",f"DN-{i:05}",t["po_id"],t["invoice_id"])[stage],
                opened_on=str(opened),status="open",acl=["finance"]))
    return {"ap_exceptions":result}


def logs(rng,ctx):
    result=[]
    for i in range(1,9 if ctx.get("small") else 1201):
        t=transaction(i)
        events=[("PO-CREATE","buyer",t["ordered_on"])]+[
            ("PO-APPROVE",r,t["ordered_on"]) for r in chain(t)]+[
            ("GR-POST","receiving",t["issued_on"]),("GR-COUNT","receiving",t["issued_on"]),
            ("AP-INDEX","capture",t["issued_on"]),("AP-MATCH","match service",t["issued_on"]),
            ("AP-HOLD" if t["cause"] else "AP-POST","accounts payable",t["issued_on"]),
            ("AP-ROUTE","work queue",t["issued_on"]),("AUDIT-SEAL","audit service",t["issued_on"])]
        if t["status"]=="paid":
            events.append(("PAY-SETTLE","treasury",t["due_on"]))
        for j,(action,actor,day) in enumerate(events):
            result.append(dict(event_id=f"AUD-{i:05}-{j:02}",at=f"{day}T08:{j:02}:{i%60:02}Z",
                action=action,actor_role=actor,po_id=t["po_id"],invoice_id=t["invoice_id"] if action.startswith(("AP-","PAY-")) else None,
                correlation_id=f"flow-{i:05}",source="northwind-erp",acl=["finance"]))
    return result

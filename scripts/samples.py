"""Τα δείγματα ιστοσελίδων (φανταστικές επιχειρήσεις) και η σελίδα «Δείγματα».
Πηγές: scripts/samples/*.html (ελληνικά) και scripts/samples/en.txt (αγγλικά).
Τα χτίζει το build.py στο demo/ και στο el/demo/. Φωτογραφίες: node scripts/samples/shots.cjs"""
import html, json, os, re

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples")
GREEK = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff]")

# id, γραμματοσειρές: (όνομα στο css, βάρος, αρχείο)
SAMPLES = [
 ("taverna", [("Alegreya","800","alegreya-{s}-800"),("Alegreya Sans","400","alegreya-sans-{s}-400"),("Alegreya Sans","700","alegreya-sans-{s}-700")]),
 ("barber",  [("Sofia Sans Extra Condensed","900","sofia-sans-extra-condensed-{s}-900"),("Sofia Sans","400","sofia-sans-{s}-400"),("Sofia Sans","600","sofia-sans-{s}-600"),("Sofia Sans","800","sofia-sans-{s}-800")]),
 ("rooms",   [("Noto Serif Display","400","noto-serif-display-{s}-400"),("Commissioner","100 900","commissioner-{s}-var")]),
 ("plumber", [("Fira Sans Extra Condensed","900","fira-sans-extra-condensed-{s}-900"),("Fira Sans","400","fira-sans-{s}-400"),("Fira Sans","700","fira-sans-{s}-700")]),
 ("physio",  [("Commissioner","100 900","commissioner-{s}-var")]),
 ("oil",     [("Vollkorn","900","vollkorn-{s}-900"),("Commissioner","100 900","commissioner-{s}-var")]),
]
IDS = [i for i,_ in SAMPLES]
RANGES = dict(greek="U+0370-0377,U+037A-037F,U+0384-038A,U+038C,U+038E-03A1,U+03A3-03FF",
              latin="U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD")

T = {
 "el": dict(
  bar=("Δείγμα. Η επιχείρηση είναι φανταστική.","Όλα τα δείγματα","Θέλω κάτι παρόμοιο"), tag="δείγμα",
  intro=("Βρείτε κάτι κοντά <em>στη δουλειά σας</em>",'Έξι ιστοσελίδες που ανοίγουν και δουλεύουν. Οι επιχειρήσεις είναι φανταστικές. Όσα έχουμε φτιάξει στ’ αλήθεια είναι στα <a href="work.html">Έργα</a>.'),
  open="Ανοίξτε το", like="Θέλω κάτι παρόμοιο", msg="Μου άρεσε το δείγμα «{n}» και θέλω κάτι παρόμοιο. Η επιχείρησή μου είναι ", alt="Δείγμα ιστοσελίδας: {n}",
  names=dict(taverna=("Ταβέρνα","Τι έχει σήμερα, ο κατάλογος και το τηλέφωνο για τραπέζι."),
             barber=("Κουρείο","Οι τιμές και οι ελεύθερες ώρες της ημέρας."),
             rooms=("Δωμάτια","Ημερολόγιο με τις ελεύθερες νύχτες."),
             plumber=("Υδραυλικός","Το τηλέφωνο με μεγάλα ψηφία, και τι κάνει ο πελάτης μέχρι να έρθετε."),
             physio=("Φυσικοθεραπεία","Ο πελάτης πατάει πού πονάει και διαβάζει τι θα εξετάσετε."),
             oil=("E-shop με ελαιόλαδο","Μέγεθος, τιμή ανά λίτρο και καλάθι.")),
  home=("Δείτε δείγματα για έξι δουλειές","Οι επιχειρήσεις είναι φανταστικές. Οι σελίδες δουλεύουν.","Όλα τα δείγματα"),
  ba=dict(h="Ο ίδιος υδραυλικός, πριν και μετά",p="Σύρετε τη γραμμή. Η επιχείρηση είναι φανταστική και την παλιά σελίδα τη φτιάξαμε εμείς, για να φαίνεται η διαφορά.",
          pts=["Το τηλέφωνο φαίνεται αμέσως","Τα γράμματα διαβάζονται στο κινητό","Λέει τι να κάνει ο πελάτης τώρα που τρέχει το νερό"],
          before="Πριν",after="Μετά",aria="Πόσο φαίνεται από την παλιά σελίδα",old="Παλιά ιστοσελίδα υδραυλικού με μικρά γράμματα και το τηλέφωνο κρυμμένο",new="Καινούρια ιστοσελίδα υδραυλικού με μεγάλο τηλέφωνο"),
  demos_h="Δοκιμάστε το σαν πελάτης", demos_p="Τα παρακάτω δουλεύουν μέσα στη σελίδα. Δεν στέλνεται τίποτα.",
  rows=[("Κρατήσεις","Ο πελάτης βλέπει μόνο τις ώρες που χωράνε, ανάλογα με το πόσο κρατάει η υπηρεσία. Εσείς το βλέπετε στο ημερολόγιό σας."),
        ("Καλάθι","Ο πελάτης βλέπει το τελικό ποσό με τα μεταφορικά πριν δώσει στοιχεία. Ό,τι τελειώνει δεν πουλιέται."),
        ("Μενού με QR","Αλλάζετε μια τιμή ή βγάζετε ένα πιάτο που τελείωσε. Ο πελάτης σκανάρει και διαβάζει το σωστό μενού.")],
  book=dict(service="Υπηρεσία",services=[["Κούρεμα",1],["Χτένισμα",2],["Βαφή",4]],min="λεπτά",day="Ημέρα",days=["Τρίτη","Τετάρτη","Πέμπτη"],time="Ελεύθερες ώρες",none="Δεν χωράει αυτή την ημέρα. Δοκιμάστε άλλη.",go="Κλείστε την ώρα",
            yours="Τι βλέπετε εσείς",mine="Νέος πελάτης",pick="Διαλέξτε ώρα.",ready="{s}, {d} στις {t}.",done="Κλείστηκε: {d} στις {t}. Ο επόμενος πελάτης δεν βλέπει πια αυτή την ώρα.",again="Από την αρχή",
            taken=[[[0,2,"Ελένη, χτένισμα"],[4,4,"Νίκη, βαφή"],[12,1,"Σοφία, κούρεμα"]],[[2,1,"Άννα, κούρεμα"],[5,2,"Μαρία, χτένισμα"],[9,4,"Ειρήνη, βαφή"]],[[0,4,"Κατερίνα, βαφή"],[6,1,"Λένα, κούρεμα"],[11,2,"Ρένα, χτένισμα"]]]),
  cart=dict(items=[["Ελληνικός καφές, 250 γρ.",450,12],["Εσπρέσο σε κόκκους, 1 κιλό",1900,3],["Καφές φίλτρου, 500 γρ.",820,8]],start=[2,0,1],each="το τεμάχιο",less="Ένα λιγότερο",more="Ένα ακόμα",left="Έχουν μείνει {n}",all="Αυτά είναι όλα",
            how="Παραλαβή",ways=["Από το κατάστημα","Με courier"],fee=350,free=4000,goods="Προϊόντα",ship="Μεταφορικά",zero="Δωρεάν",total="Σύνολο με ΦΠΑ",hint="Με {n} ακόμα, τα μεταφορικά είναι δωρεάν.",ok="Τα μεταφορικά είναι δωρεάν.",empty="Το καλάθι είναι άδειο."),
  menu=dict(items=[["Φάβα",600],["Κεφτεδάκια",850],["Σαρδέλα στη σχάρα",950],["Πορτοκαλόπιτα",450]],yours="Αλλάζετε εσείς",sees="Βλέπει ο πελάτης",less="Πιο φθηνά",more="Πιο ακριβά",out="Τελείωσε",title="Σήμερα στην κουζίνα",scan="Σκανάρετε με το κινητό σας",open="Ανοίξτε το μενού",qr="Κωδικός QR που ανοίγει το μενού",
            note="Στη δοκιμή, ο κωδικός κρατάει μέσα του τις τιμές που βάλατε. Στο κανονικό μενού μένει ίδιος, και τον τυπώνετε μία φορά.",page="Μενού",none="Τελείωσαν όλα για σήμερα."),
 ),
 "en": dict(
  bar=("A sample. The business is made up.","All samples","I want something like this"), tag="sample",
  intro=("Find something close <em>to your work</em>",'Six websites that open and work. The businesses are made up. What we have built for real is under <a href="work.html">Work</a>.'),
  open="Open it", like="I want something like this", msg="I liked the sample “{n}” and want something like it. My business is ", alt="Sample website: {n}",
  names=dict(taverna=("Taverna","What is fresh today, the menu and the number to book a table."),
             barber=("Barber shop","The prices and the free times of the day."),
             rooms=("Rooms by the sea","A calendar with the free nights."),
             plumber=("Plumber","A large phone number, and what the customer does until you arrive."),
             physio=("Physiotherapist","The customer taps where it hurts and reads what you will examine."),
             oil=("Olive oil shop","Size, price per litre and a cart.")),
  home=("See samples for six kinds of work","The businesses are made up. The pages work.","All samples"),
  ba=dict(h="The same plumber, before and after",p="Drag the line. The business is made up, and we made the old page too, so you can see the difference.",
          pts=["The phone number shows at once","You can read the text on a phone","It says what to do now, while the water runs"],
          before="Before",after="After",aria="How much of the old page shows",old="Old plumber website with small text and a hidden phone number",new="New plumber website with a large phone number"),
  demos_h="Try it as a customer", demos_p="These run inside the page. Nothing is sent.",
  rows=[("Bookings","Customers see only the times that fit, depending on how long the service takes. You see it in your calendar."),
        ("Cart","Customers see the final amount with delivery before they enter any details. What runs out can't be sold."),
        ("Menu with a QR code","You change a price or take off a dish that ran out. The customer scans and reads the right menu.")],
  book=dict(service="Service",services=[["Haircut",1],["Styling",2],["Colour",4]],min="minutes",day="Day",days=["Tuesday","Wednesday","Thursday"],time="Free times",none="It does not fit on this day. Try another.",go="Book this time",
            yours="What you see",mine="New customer",pick="Choose a time.",ready="{s}, {d} at {t}.",done="Booked: {d} at {t}. The next customer no longer sees this time.",again="Start over",
            taken=[[[0,2,"Eleni, styling"],[4,4,"Niki, colour"],[12,1,"Sofia, haircut"]],[[2,1,"Anna, haircut"],[5,2,"Maria, styling"],[9,4,"Irini, colour"]],[[0,4,"Katerina, colour"],[6,1,"Lena, haircut"],[11,2,"Rena, styling"]]]),
  cart=dict(items=[["Greek coffee, 250 g",450,12],["Espresso beans, 1 kg",1900,3],["Filter coffee, 500 g",820,8]],start=[2,0,1],each="each",less="One less",more="One more",left="{n} left",all="That is all of them",
            how="Delivery",ways=["Pick up at the shop","By courier"],fee=350,free=4000,goods="Products",ship="Delivery",zero="Free",total="Total with VAT",hint="Add {n} more and delivery is free.",ok="Delivery is free.",empty="The cart is empty."),
  menu=dict(items=[["Fava",600],["Meatballs",850],["Grilled sardines",950],["Orange pie",450]],yours="What you change",sees="What the customer sees",less="Lower price",more="Higher price",out="Sold out",title="In the kitchen today",scan="Scan it with your phone",open="Open the menu",qr="QR code that opens the menu",
            note="In this test the code carries the prices you set. On a real menu the code stays the same, and you print it once.",page="Menu",none="Everything has sold out today."),
 ),
}

def _english():
    """en.txt → {ενότητα: [(ελληνικά, αγγλικά)]}, με τις πιο μεγάλες φράσεις πρώτα."""
    out, cur = {}, None
    for line in open(os.path.join(HERE, "en.txt"), encoding="utf-8"):
        line = line.rstrip("\n")
        if not line or line.startswith("#"): continue
        if line.startswith("== "): cur = out.setdefault(line[3:], []); continue
        el, en = line.split(" => ", 1)
        cur.append((el, re.sub(r"(?<=[A-Za-z])'(?=[a-z])", "’", en)))  # σκέτη απόστροφος θα έκλεινε τα κείμενα μέσα στο script
    return {k: sorted(v, key=lambda x: -len(x[0])) for k, v in out.items()}

BASE_CSS = '*,::before,::after{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}body{margin:0;line-height:1.5;overflow-x:clip}h1,h2,h3{margin:0;text-wrap:balance}a{color:inherit}button{font:inherit;cursor:pointer;min-height:44px;color:inherit}svg{display:block;max-width:100%}.in{max-width:1240px;margin-inline:auto;padding-inline:max(18px,4vw)}:focus-visible{outline:3px solid currentColor;outline-offset:3px}@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}'
BAR_CSS = '.pgbar{position:relative;z-index:9;display:flex;flex-wrap:wrap;align-items:center;gap:2px 24px;padding:4px max(18px,4vw);background:#06080f;color:#eef1f7;font:500 16px/1.35 Manrope,system-ui,sans-serif;letter-spacing:0}.pgbar span{margin-right:auto;color:#a3acbf;padding-block:6px}.pgbar a{display:inline-flex;align-items:center;min-height:44px;text-underline-offset:5px;text-decoration-thickness:1px}.pgbar a:last-child{font-weight:700}'

def _faces(fonts, pre):
    rows = fonts + [("Manrope","400 800",None)]
    out = []
    for fam, w, f in rows:
        for s in ("greek","latin"):
            src = f"{pre}assets/fonts/manrope-{s}-var.woff2" if f is None else f"{pre}assets/demo/fonts/{f.format(s=s)}.woff2"
            out.append(f"@font-face{{font-family:'{fam}';font-weight:{w};font-display:swap;src:url({src}) format('woff2');unicode-range:{RANGES[s]}}}")
    return "".join(out)

def _bar(L, sid=None):
    a, b, c = T[L]["bar"]
    like = f'<a href="../samples.html?like={sid}#contact">{c}</a>' if sid else f'<a href="../samples.html#menu">{c}</a>'
    return f'<div class="pgbar"><span>{a}</span><a href="../samples.html">{b}</a>{like}</div>'

def _page(L, title, color, css, body, pre):
    return f'''<!DOCTYPE html>
<html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} ({T[L]["tag"]}) | PG AI Solutions</title><meta name="robots" content="noindex"><meta name="theme-color" content="{color}">
<link rel="icon" type="image/svg+xml" href="{pre}logo/pg-icon.svg">
<style>:root{{color-scheme:light}}{css}</style></head><body>
{body}
</body></html>
'''

def write_samples(root):
    en = _english()
    for L in ("en", "el"):
        pre = "../../" if L == "el" else "../"
        out = os.path.join(root, "el" if L == "el" else "", "demo"); os.makedirs(out, exist_ok=True)
        for sid, fonts in SAMPLES:
            src = open(os.path.join(HERE, sid + ".html"), encoding="utf-8").read()
            if L == "en":
                for a, b in en[sid]:
                    if a not in src: raise SystemExit(f"samples/en.txt: δεν βρέθηκε στο {sid}: {a}")
                    src = src.replace(a, b)
                src = re.sub(r"'(\d+),(\d\d)'", r"'\1.\2'", src).replace("'el-GR'", "'en-GB'")
                left = GREEK.search(src)
                if left: raise SystemExit(f"samples: έμεινε ελληνικό στο αγγλικό {sid}: {src[max(0,left.start()-40):left.start()+40]!r}")
            first, rest = src.split("\n", 1); title, color = first.split("|")
            css = re.search(r"<style>(.*?)</style>", rest, re.S); body = rest.replace(css[0], "").strip()
            open(os.path.join(out, sid + ".html"), "w", encoding="utf-8").write(_page(L, title, color, _faces(fonts, pre) + BASE_CSS + BAR_CSS + css[1], _bar(L, sid) + body, pre))
        m = T[L]["menu"]
        css = _faces([], pre) + BASE_CSS + BAR_CSS + 'body{font-family:Manrope,system-ui,sans-serif;font-size:19px;color:#0b1a26;background:#fff}main{max-width:560px;margin:auto;padding:36px 20px 60px}h1{font-size:38px;line-height:1.1;font-weight:800;letter-spacing:-.035em;margin-bottom:20px}li{display:flex;justify-content:space-between;gap:20px;padding:16px 0;border-top:1px solid #dce5ed;font-weight:600}ul{list-style:none;margin:0;padding:0;border-bottom:1px solid #dce5ed}b{white-space:nowrap}'
        data = html.escape(json.dumps(dict(items=m["items"], none=m["none"], lang=L), ensure_ascii=False), quote=True)
        body = _bar(L).replace(T[L]["bar"][2], T[L]["rows"][2][0]) + f'<main data-m="{data}"><h1>{m["title"]}</h1><ul></ul></main>\n<script src="{pre}assets/menu.js"></script>'
        open(os.path.join(out, "menu.html"), "w", encoding="utf-8").write(_page(L, m["page"], "#ffffff", css, body, pre))
    print("wrote demo/ and el/demo/:", len(SAMPLES) + 1, "pages each")

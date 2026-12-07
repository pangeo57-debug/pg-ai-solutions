#!/usr/bin/env python3
"""Χτίζει τις σελίδες του site (EN στη ρίζα, EL στο /el/) από ένα κοινό template.
Χρήση: python3 scripts/build.py   — αλλάζεις κείμενα εδώ, όχι στα .html."""
import json, os, html, re, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://pangeo57-debug.github.io/pg-ai-solutions"
V = "21"
GA4_ID = os.environ.get("PG_GA4_ID") or os.environ.get("GA4_MEASUREMENT_ID") or ""
TURNSTILE_SITE_KEY = os.environ.get("PG_TURNSTILE_SITE_KEY") or ""
TODAY = datetime.date.today().isoformat()
LOGO = open(os.path.join(ROOT, "logo/pg-mark.svg"), encoding="utf-8").read().replace(' role="img" aria-label="PG"', ' aria-hidden="true"').replace('id="pgr"', 'id="pgr-h"').replace("url(#pgr)", "url(#pgr-h)")
PAGES = ["index", "services", "work", "studio"]

PROJECTS = [
 dict(id="routepal", img="routepal", live="https://pangeo57-debug.github.io/routiq/routiq.html",
  en=dict(kind="Route optimization", name="Routepal", status="Live",
   desc="A complete weekly planning app for appointments and visits, with the schedule arranged around people, locations and availability.",
   stats=[],
   pts=["A clear daily and weekly plan","Maps and navigation for each stop","Appointments organised by group or paired visit","Easy PDF handover and phone use"],
   tags=["Planning","Appointments","Mobile"]),
  el=dict(kind="Βελτιστοποίηση διαδρομών", name="Routepal", status="Live",
   desc="Μία πλήρης εφαρμογή εβδομαδιαίου προγραμματισμού για ραντεβού και επισκέψεις, με πρόγραμμα οργανωμένο γύρω από ανθρώπους, τοποθεσίες και διαθεσιμότητα.",
   stats=[],
   pts=["Καθαρό ημερήσιο και εβδομαδιαίο πρόγραμμα","Χάρτης και πλοήγηση για κάθε στάση","Ομαδοποίηση και συνδυασμός ραντεβού","Εύκολη εξαγωγή PDF και χρήση στο κινητό"],
   tags=["Προγραμματισμός","Ραντεβού","Κινητό"])),
 dict(id="cashflow", img="cashflow", live=None,
  en=dict(kind="Finance app", name="Cash Flow", status="Private app · demo on request",
   desc="A personal finance app: income and expenses in two taps, clear statistics, and data that stays on the phone, even offline.",
   stats=[], pts=["Income and expenses in a few taps","Recurring payments and monthly budgets","Clear personal statistics","Works on the phone, even offline","Private data with an easy backup"],
   tags=["Personal finance","Mobile","Privacy"]),
  el=dict(kind="Εφαρμογή οικονομικών", name="Cash Flow", status="Ιδιωτική εφαρμογή · demo κατόπιν αιτήματος",
   desc="Εφαρμογή προσωπικών οικονομικών: έσοδα και έξοδα με δύο πατήματα, καθαρά στατιστικά και δεδομένα που μένουν στο κινητό, ακόμα και offline.",
   stats=[], pts=["Έσοδα και έξοδα σε λίγα πατήματα","Επαναλαμβανόμενες πληρωμές και μηνιαίοι στόχοι","Καθαρά προσωπικά στατιστικά","Λειτουργεί στο κινητό, ακόμα και χωρίς internet","Ιδιωτικά δεδομένα με εύκολο αντίγραφο"],
   tags=["Προσωπικά οικονομικά","Κινητό","Ιδιωτικότητα"])),
 dict(id="cooking", img="cooking", live="https://cookingmadewithlove.netlify.app/",
  en=dict(kind="Website", name="Cooking Made with Love", status="Live",
   desc="A website for a home bakery that sells handmade bread and pastries at a farmers' market in Michigan.",
   stats=[], pts=["Product catalogue: breads, sweets and pastries","Market location with a Google Maps link","Share image for social media","Deploys automatically on every change (Netlify)"],
   tags=["HTML · CSS · JS","SEO","Netlify"]),
  el=dict(kind="Ιστοσελίδα", name="Cooking Made with Love", status="Live",
   desc="Ιστοσελίδα για οικιακό φούρνο που πουλάει χειροποίητο ψωμί και γλυκά σε λαϊκή αγορά στο Michigan.",
   stats=[], pts=["Κατάλογος προϊόντων: ψωμιά, γλυκά και αρτοσκευάσματα","Τοποθεσία της αγοράς με σύνδεσμο στο Google Maps","Εικόνα προεπισκόπησης για κοινοποίηση στα social","Ανεβαίνει αυτόματα σε κάθε αλλαγή (Netlify)"],
   tags=["HTML · CSS · JS","SEO","Netlify"])),
 dict(id="mathdecoded", img="mathdecoded", live="https://pangeo57-debug.github.io/mathdecoded/",
  en=dict(kind="Website + app", name="MathDecoded", status="Live",
   desc="A site for private maths tutoring (SAT and Greek national exams) with exercises, puzzles and quizzes, installable on the phone.",
   stats=[], pts=["Exercises, puzzles and quizzes that keep progress","Installs on the phone like an app (PWA)","Identity built on the existing Instagram","Privacy policy and terms of use pages"],
   tags=["PWA","HTML · CSS · JS","GitHub Pages"]),
  el=dict(kind="Ιστοσελίδα + εφαρμογή", name="MathDecoded", status="Live",
   desc="Σελίδα για ιδιαίτερα μαθήματα μαθηματικών (SAT και Πανελλήνιες) με ασκήσεις, γρίφους και quiz, που εγκαθίσταται στο κινητό.",
   stats=[], pts=["Ασκήσεις, γρίφοι και quiz που κρατούν την πρόοδο","Εγκαθίσταται στο κινητό σαν εφαρμογή (PWA)","Ταυτότητα βασισμένη στο υπάρχον Instagram","Σελίδες πολιτικής απορρήτου και όρων χρήσης"],
   tags=["PWA","HTML · CSS · JS","GitHub Pages"])),
 dict(id="surplo", img="surplo", live=None,
  en=dict(kind="B2B marketplace", name="Surplo", status="In development · demo on request",
   desc="A marketplace where small businesses sell surplus and unsold stock to other businesses, with payment held in escrow until the goods arrive.",
   stats=[], pts=["Standing buy requests: the buyer says what they need, a seller fills it in one click","Offers and counter-offers, then escrow payment (card, Apple/Google Pay, PayPal, SEPA)","The seller is paid only when the buyer confirms delivery; disputes go to an admin","Business verification, reviews and an order flow with full history","Web app plus a native iOS app (Capacitor)"],
   tags=["Next.js","Stripe Connect","Postgres","iOS"]),
  el=dict(kind="Αγορά B2B", name="Surplo", status="Σε ανάπτυξη · demo κατόπιν αιτήματος",
   desc="Αγορά όπου μικρές επιχειρήσεις πουλάνε πλεονάζον και αδιάθετο απόθεμα σε άλλες επιχειρήσεις, με την πληρωμή σε escrow μέχρι να φτάσει το εμπόρευμα.",
   stats=[], pts=["Μόνιμα αιτήματα αγοράς: ο αγοραστής δηλώνει τι θέλει, ο πωλητής το καλύπτει με ένα κλικ","Προσφορές και αντιπροσφορές, μετά πληρωμή σε escrow (κάρτα, Apple/Google Pay, PayPal, SEPA)","Ο πωλητής πληρώνεται μόνο όταν ο αγοραστής επιβεβαιώσει την παραλαβή· οι διαφορές πάνε σε διαχειριστή","Επαλήθευση επιχειρήσεων, αξιολογήσεις και ροή παραγγελιών με πλήρες ιστορικό","Web εφαρμογή και native εφαρμογή iOS (Capacitor)"],
   tags=["Next.js","Stripe Connect","Postgres","iOS"])),
]

T = {
 "en": dict(
  lang="en", locale="en_GB", theme="Switch light / dark theme", other="el", other_label="ΕΛ",
  nav=dict(index="Home", services="Services", work="Work", studio="Studio", contact="Contact"),
  titles=dict(index="Websites, AI Agents & SEO in Patras | PG AI Solutions", services="Web Design, AI Agents, SEO & Apps | PG AI Solutions", work="Our Work: Websites & Apps | PG AI Solutions", studio="Web Studio in Patras, Greece | PG AI Solutions", privacy="Privacy Policy | PG AI Solutions", terms="Terms of Use | PG AI Solutions"),
  descs=dict(index="Websites, AI agents, SEO and custom apps for small businesses in Patras and across Greece. Clear scope, fast sites, real results.", services="Four services from one studio in Patras: websites and e-shops, AI agents for messages and bookings, SEO, and custom web apps.", work="Apps and websites built by PG AI Solutions: Routepal, Cash Flow, MathDecoded, Surplo and Cooking Made with Love.", studio="PG AI Solutions is a small software studio in Patras, Greece. We build websites and custom business tools.", privacy="How the PG AI Solutions website handles personal data: what we collect, why, who receives it, how long we keep it and your rights.", terms="Terms of use for the PG AI Solutions website: content, accuracy of information, links to other sites and governing law."),
  crumb="Home", og_alt="PG AI Solutions: websites, AI agents, SEO and apps from Patras, Greece",
  faq_head=("Questions", "Common <em>questions.</em>", "Short answers to what businesses ask us first."),
  faq=[("How much does a website or an app cost?","It depends on the scope. After a first call you get a written proposal with scope, timeline and cost."),
       ("How quickly do you reply?","Within one working day."),
       ("Do you work outside Patras?","Yes. We work locally and remotely, in Greek and English."),
       ("Who owns the site, domain and data?","You do. Domain, accounts and data are yours."),
       ("How long until SEO shows results?","Technical fixes help within weeks. Steady rankings usually take three to six months."),
       ("Can an AI agent make mistakes?","Yes. So it works within limits you set, hands unclear cases to you and we test it on your own messages first."),
       ("Where does my customers' data go?","Messages go to an AI provider to write the reply. We explain in writing what is sent and agree the terms with you first.")],
  skip="Skip to content",
  hero=dict(tag="Web studio · Patras", h1=[("Websites, AI agents and SEO",0),("that bring you customers.",1)], sub="Fast websites, AI that answers your customers, and SEO that gets you found. Plus the apps we build ourselves.", cta="Discuss a project", link="See selected work", aria="Animation: a real route optimizer arranges scattered stops into the PG monogram, then into the shortest route of a working day", proof=[("1","clear scope"),("1","working day to reply"),("Custom","built for your workflow"),("EN / EL","bilingual delivery")]),
  ask=dict(eyebrow="Tell us what you need", h="One sentence. <em>A clear plan.</em>", lead="Write it as you would say it. You get a plan within one working day.", note="Example plan", q="I need a booking app that also builds the week's schedule by itself", chips=["Booking app","Bilingual website","Local SEO","AI agent for messages","Delivery routes"], plan=[("Week 1","we learn how you work today"),("Weeks 2–4","we build the app and the automatic schedule"),("Week 5","testing with your own data, then handover")], cta="Describe your project"),
  svc_head=("What we do", "Four <em>services.</em>", "Pick the result you need. We handle the rest."),
  svcs=[("Websites & e-shops","Fast, bilingual sites that turn visitors into enquiries."),("AI agents","Agents that answer messages and book appointments for you."),("SEO","Get found on Google in Patras and beyond."),("Custom apps","Tools for routes, bookings and daily operations.")],
  work_head=("Our apps", "Built and <em>in use.</em>", "Apps and sites we designed, built and run."),
  all_work="View more work",
  proc_head=("How we work", "Four steps, <em>each one checked.</em>", "Each step is checked before the next."),
  steps=[("Understand","Who uses it and what the real goal is."),("Design","Data, logic and screens, planned together."),("Build","Small pieces, tested with real cases."),("Launch & improve","Live, measured and improved after handover.")],
  services_intro=("Services","Websites, AI agents, <em>SEO and apps.</em>","Four services, one small team, a few projects at a time."),
  svc_detail=[
   ("Websites & e-shops","Fast websites and online stores that turn visitors into customers.",["Website or e-shop built for your offer","Mobile-first, bilingual if needed","Fast loading and clean code","Launch and maintenance"]),
   ("AI agents","AI agents that answer customers and book appointments for you.",["Replies on the channels you already use","Books, moves and cancels appointments","Hands unclear cases to you","You read every conversation"]),
   ("SEO","Technical and local SEO so customers find you on Google.",["Technical audit and fixes","Titles, descriptions and structured data","Google Business Profile and local search","Monthly report in plain words"]),
   ("Custom apps","Web apps for routes, bookings and daily operations.",["Route and schedule optimization","Customer and booking management","Dashboards for daily work","Works on phone and desktop"])],
  work_intro=("Work","Our apps <em>and sites.</em>","Each one started from a real problem."),
  live="Visit live site",
  studio_intro=("Studio","First we understand, <em>then we build.</em>","A small studio in Patras, Greece. Websites, AI agents, SEO and apps."),
  spec=[("Based in","Patras, Greece"),("What we do","Websites, AI agents, SEO, apps"),("Languages","Greek & English"),("Clients","Local and remote"),("Approach","Understand first, then build")],
  contact=dict(eyebrow="Contact", h="Tell us about <em>your project.</em>", lead="Tell us what you want to achieve. We reply within one working day.", phone="Phone", email="Email", where="Studio", where_v="Patras, Greece", reply="Reply", reply_v="Within one working day",
    consent='By sending this form you agree to our <a href="privacy.html">privacy policy</a>.', who1="New project", who2="Partnership", subj1="New project inquiry · PG AI Solutions", subj2="Collaboration inquiry · PG AI Solutions",
    name="Name", mail="Email", msg="Message", ph_msg="What do you need, in a few words?", send="Send message",
    t=dict(sending="Sending…", sent="Sent ✓", send="Send message", thanks="Thank you. We will reply to you soon.", fail="The message could not be sent. Please use the form again or call +30 697 191 9078.")),
  band=("A few projects at a time","We work with <em>a few clients</em> at once.","So yours gets our full attention.","Book a meeting"),
  start_head=("How we start", "From first call <em>to proposal.</em>", "The price follows the scope."),
  start=[("Call","What you want and who will use it."),("Proposal","Scope, timeline and cost, in writing."),("Delivery","Built in stages, working early.")],
  packages=dict(head=("Ways to start","Start with the smallest useful <em>scope.</em>","Each one becomes a written proposal."), items=[("1","Website or e-shop","Essential pages, SEO setup and launch.","Request a quote"),("2","AI agent","One agent for messages or bookings.","Discuss your workflow"),("3","SEO audit","Technical check and a clear fix list.","Request an audit"),("4","Custom app","A tool built around your workflow.","Book a free assessment")]),
  budget=dict(label="Budget", opts=["Not sure yet","€2,000 – €5,000","€5,000 – €15,000","€15,000+"]),
  privacy="Privacy policy", privacy_href="privacy.html",
 ),
 "el": dict(
  lang="el", locale="el_GR", theme="Εναλλαγή ανοιχτού / σκούρου θέματος", other="en", other_label="EN",
  nav=dict(index="Αρχική", services="Υπηρεσίες", work="Έργα", studio="Studio", contact="Επικοινωνία"),
  titles=dict(index="Κατασκευή Ιστοσελίδων, SEO & AI Πάτρα | PG AI Solutions", services="Ιστοσελίδες, AI Agents, SEO & Εφαρμογές | PG AI Solutions", work="Έργα: Εφαρμογές & Ιστοσελίδες | PG AI Solutions", studio="Studio Ιστοσελίδων στην Πάτρα | PG AI Solutions", privacy="Πολιτική Απορρήτου | PG AI Solutions", terms="Όροι Χρήσης | PG AI Solutions"),
  descs=dict(index="Κατασκευή ιστοσελίδων, AI agents, SEO και εφαρμογές για μικρές επιχειρήσεις στην Πάτρα και σε όλη την Ελλάδα. Γρήγορα sites, πραγματικά αποτελέσματα.", services="Τέσσερις υπηρεσίες από ένα studio στην Πάτρα: ιστοσελίδες και e-shops, AI agents για μηνύματα και ραντεβού, SEO και custom εφαρμογές.", work="Εφαρμογές και ιστοσελίδες της PG AI Solutions: Routepal, Cash Flow, MathDecoded, Surplo και Cooking Made with Love.", studio="Η PG AI Solutions είναι μικρό studio στην Πάτρα. Φτιάχνουμε ιστοσελίδες, AI agents, SEO και εφαρμογές για επιχειρήσεις.", privacy="Πώς ο ιστότοπος της PG AI Solutions διαχειρίζεται προσωπικά δεδομένα: τι συλλέγουμε, γιατί, ποιος τα λαμβάνει, για πόσο τα κρατάμε και τα δικαιώματά σας.", terms="Όροι χρήσης του ιστότοπου της PG AI Solutions: περιεχόμενο, ακρίβεια πληροφοριών, σύνδεσμοι προς άλλους ιστότοπους και εφαρμοστέο δίκαιο."),
  crumb="Αρχική", og_alt="PG AI Solutions: ιστοσελίδες, AI agents, SEO και εφαρμογές από την Πάτρα",
  faq_head=("Ερωτήσεις", "Συχνές <em>ερωτήσεις.</em>", "Σύντομες απαντήσεις σε όσα μας ρωτούν πρώτα οι επιχειρήσεις."),
  faq=[("Πόσο κοστίζει μια ιστοσελίδα ή εφαρμογή;","Εξαρτάται από το πεδίο. Μετά την πρώτη κουβέντα παίρνετε γραπτή πρόταση με πεδίο, χρόνο και κόστος."),
       ("Σε πόσο χρόνο απαντάτε;","Μέσα σε μία εργάσιμη."),
       ("Δουλεύετε εκτός Πάτρας;","Ναι. Τοπικά και εξ αποστάσεως, στα ελληνικά και στα αγγλικά."),
       ("Σε ποιον ανήκουν το site, το domain και τα δεδομένα;","Σε εσάς. Domain, λογαριασμοί και δεδομένα είναι δικά σας."),
       ("Σε πόσο καιρό φαίνεται το SEO;","Οι τεχνικές διορθώσεις βοηθούν σε εβδομάδες. Σταθερές θέσεις θέλουν συνήθως τρεις έως έξι μήνες."),
       ("Μπορεί ένας AI agent να κάνει λάθη;","Ναι. Γι' αυτό δουλεύει σε όρια που βάζετε εσείς, περνά τα ασαφή σε εσάς και τον δοκιμάζουμε πρώτα στα δικά σας μηνύματα."),
       ("Πού πηγαίνουν τα δεδομένα των πελατών μου;","Τα μηνύματα πάνε σε πάροχο AI για να γραφτεί η απάντηση. Σας εξηγούμε γραπτά τι στέλνεται και συμφωνούμε τους όρους πριν ξεκινήσουμε.")],
  skip="Μετάβαση στο περιεχόμενο",
  hero=dict(tag="Web studio · Πάτρα", h1=[("Ιστοσελίδες, AI agents και SEO",0),("που φέρνουν πελάτες.",1)], sub="Γρήγορα sites, AI που απαντά στους πελάτες σας και SEO για να σας βρίσκουν. Και οι εφαρμογές που φτιάχνουμε εμείς.", cta="Συζητήστε το έργο σας", link="Δείτε επιλεγμένα έργα", aria="Κινούμενη εικόνα: ένας πραγματικός αλγόριθμος βελτιστοποίησης τακτοποιεί σκόρπιες στάσεις στο μονόγραμμα PG και μετά στη συντομότερη διαδρομή μιας εργάσιμης μέρας", proof=[("1","καθαρό πεδίο"),("1","εργάσιμη για απάντηση"),("Custom","για τη δική σας ροή"),("EL / EN","δίγλωσση παράδοση")]),
  ask=dict(eyebrow="Πείτε μας τι χρειάζεστε", h="Μια πρόταση. <em>Ένα καθαρό πλάνο.</em>", lead="Γράψτε το όπως θα το λέγατε. Πλάνο μέσα σε μία εργάσιμη.", note="Ενδεικτικό πλάνο", q="Θέλω εφαρμογή για ραντεβού που βγάζει μόνη της το πρόγραμμα της εβδομάδας", chips=["Εφαρμογή κρατήσεων","Δίγλωσση ιστοσελίδα","Τοπικό SEO","AI agent για μηνύματα","Δρομολόγια"], plan=[("Εβδ. 1","μαθαίνουμε πώς δουλεύετε σήμερα"),("Εβδ. 2–4","φτιάχνουμε την εφαρμογή και το αυτόματο πρόγραμμα"),("Εβδ. 5","δοκιμή με τα δικά σας δεδομένα και παράδοση")], cta="Περιγράψτε το έργο σας"),
  svc_head=("Τι κάνουμε", "Τέσσερις <em>υπηρεσίες.</em>", "Διαλέξτε το αποτέλεσμα. Τα υπόλοιπα τα αναλαμβάνουμε."),
  svcs=[("Ιστοσελίδες & e-shops","Γρήγορα, δίγλωσσα sites που φέρνουν αιτήματα."),("AI agents","Agents που απαντούν σε μηνύματα και κλείνουν ραντεβού."),("SEO","Να σας βρίσκουν στο Google, στην Πάτρα και παντού."),("Custom εφαρμογές","Εργαλεία για δρομολόγια, κρατήσεις και καθημερινή δουλειά.")],
  work_head=("Οι εφαρμογές μας", "Φτιαγμένες και <em>σε χρήση.</em>", "Εφαρμογές και sites που σχεδιάσαμε, φτιάξαμε και τρέχουμε."),
  all_work="Δείτε περισσότερα",
  proc_head=("Πώς δουλεύουμε", "Τέσσερα βήματα, <em>με έλεγχο σε καθένα.</em>", "Κάθε βήμα ελέγχεται πριν το επόμενο."),
  steps=[("Κατανόηση","Ποιοι θα το χρησιμοποιούν και ποιος είναι ο στόχος."),("Σχεδιασμός","Δεδομένα, λογική και οθόνες, μαζί."),("Υλοποίηση","Μικρά κομμάτια, δοκιμή με πραγματικά σενάρια."),("Παράδοση & βελτίωση","Στον αέρα, με μέτρηση και βελτιώσεις μετά.")],
  services_intro=("Υπηρεσίες","Ιστοσελίδες, AI agents, <em>SEO και εφαρμογές.</em>","Τέσσερις υπηρεσίες, μια μικρή ομάδα, λίγα έργα κάθε φορά."),
  svc_detail=[
   ("Ιστοσελίδες & e-shops","Γρήγορες ιστοσελίδες και e-shops που κάνουν τους επισκέπτες πελάτες.",["Site ή e-shop για τη δική σας προσφορά","Mobile-first, και δίγλωσσο αν χρειάζεται","Γρήγορη φόρτωση, καθαρός κώδικας","Δημοσίευση και συντήρηση"]),
   ("AI agents","AI agents που απαντούν στους πελάτες και κλείνουν ραντεβού για εσάς.",["Απαντά στα κανάλια που ήδη έχετε","Κλείνει, μετακινεί και ακυρώνει ραντεβού","Περνά τα ασαφή σε εσάς","Βλέπετε κάθε συνομιλία"]),
   ("SEO","Τεχνικό και τοπικό SEO για να σας βρίσκουν στο Google.",["Τεχνικός έλεγχος και διορθώσεις","Τίτλοι, περιγραφές και structured data","Google Business Profile και τοπική αναζήτηση","Μηνιαία αναφορά σε απλά λόγια"]),
   ("Custom εφαρμογές","Web εφαρμογές για δρομολόγια, κρατήσεις και καθημερινή δουλειά.",["Βελτιστοποίηση διαδρομών και προγράμματος","Διαχείριση πελατών και κρατήσεων","Πίνακες για την καθημερινή δουλειά","Δουλεύει σε κινητό και υπολογιστή"])],
  work_intro=("Έργα","Οι εφαρμογές <em>και τα sites μας.</em>","Το καθένα ξεκίνησε από ένα πραγματικό πρόβλημα."),
  live="Δείτε το live",
  studio_intro=("Studio","Πρώτα καταλαβαίνουμε, <em>μετά υλοποιούμε.</em>","Μικρό studio στην Πάτρα. Ιστοσελίδες, AI agents, SEO και εφαρμογές."),
  spec=[("Έδρα","Πάτρα, Ελλάδα"),("Τι κάνουμε","Ιστοσελίδες, AI agents, SEO, εφαρμογές"),("Γλώσσες","Ελληνικά & αγγλικά"),("Πελάτες","Στην Πάτρα και εξ αποστάσεως"),("Προσέγγιση","Πρώτα κατανόηση, μετά υλοποίηση")],
  contact=dict(eyebrow="Επικοινωνία", h="Πείτε μας για <em>το έργο σας.</em>", lead="Πείτε μας τι θέλετε να πετύχετε. Απαντάμε μέσα σε μία εργάσιμη.", phone="Τηλέφωνο", email="Email", where="Studio", where_v="Πάτρα, Ελλάδα", reply="Απάντηση", reply_v="Μέσα σε μία εργάσιμη",
    consent='Με την αποστολή συμφωνείτε με την <a href="privacy.html">πολιτική απορρήτου</a>.', who1="Νέο έργο", who2="Συνεργασία", subj1="Νέο αίτημα έργου · PG AI Solutions", subj2="Πρόταση συνεργασίας · PG AI Solutions",
    name="Όνομα", mail="Email", msg="Μήνυμα", ph_msg="Τι χρειάζεστε, με λίγα λόγια;", send="Αποστολή μηνύματος",
    t=dict(sending="Αποστολή…", sent="Εστάλη ✓", send="Αποστολή μηνύματος", thanks="Ευχαριστούμε. Θα σας απαντήσουμε σύντομα.", fail="Το μήνυμα δεν στάλθηκε. Δοκιμάστε ξανά τη φόρμα ή καλέστε στο +30 697 191 9078.")),
  band=("Λίγα έργα κάθε φορά","Δουλεύουμε με <em>λίγους πελάτες</em> ταυτόχρονα.","Έτσι το δικό σας έχει όλη μας την προσοχή.","Κλείστε μια συνάντηση"),
  start_head=("Πώς ξεκινάμε", "Από την πρώτη κουβέντα <em>στην πρόταση.</em>", "Η τιμή ακολουθεί το πεδίο."),
  start=[("Γνωριμία","Τι θέλετε και ποιοι θα το χρησιμοποιούν."),("Πρόταση","Πεδίο, χρόνος και κόστος, γραπτά."),("Υλοποίηση","Σε στάδια, με κάτι που δουλεύει από νωρίς.")],
  packages=dict(head=("Τρόποι να ξεκινήσετε","Ξεκινήστε από το μικρότερο χρήσιμο <em>πεδίο.</em>","Το καθένα γίνεται γραπτή πρόταση."), items=[("1","Ιστοσελίδα ή e-shop","Βασικές σελίδες, SEO setup και δημοσίευση.","Ζητήστε προσφορά"),("2","AI agent","Ένας agent για μηνύματα ή ραντεβού.","Συζητήστε τη ροή σας"),("3","Έλεγχος SEO","Τεχνικός έλεγχος και σαφής λίστα διορθώσεων.","Ζητήστε έλεγχο"),("4","Custom εφαρμογή","Εργαλείο γύρω από τη δική σας δουλειά.","Κλείστε δωρεάν αξιολόγηση")]),
  budget=dict(label="Προϋπολογισμός", opts=["Δεν ξέρω ακόμα","2.000 – 5.000 €","5.000 – 15.000 €","15.000 € +"]),
  privacy="Πολιτική απορρήτου", privacy_href="privacy.html",
 ),
}

def fn(p): return "./" if p == "index" else f"{p}.html"
def url(lang, p):
    pre = BASE + ("/el/" if lang == "el" else "/")
    return pre if p == "index" else pre + f"{p}.html"

def plain(x): return html.unescape(re.sub(r"<[^>]+>", "", x))

def schema(L, p):
    """One JSON-LD graph per page: the business, the site, the page, breadcrumbs, and page-specific items."""
    t = T[L]; org = BASE + "/#org"; site = BASE + "/#site"; page = url(L, p)
    g = [{"@type":"ProfessionalService","@id":org,"name":"PG AI Solutions","url":BASE+"/","logo":BASE+"/assets/logo-512.png","image":BASE+"/assets/og-image.png",
          "description":T[L]["descs"]["index"],"telephone":"+306971919078",
          "address":{"@type":"PostalAddress","addressLocality":"Patras" if L=="en" else "Πάτρα","addressRegion":"Achaea" if L=="en" else "Αχαΐα","addressCountry":"GR"},
          "areaServed":[{"@type":"City","name":"Patras" if L=="en" else "Πάτρα"},{"@type":"Country","name":"Greece" if L=="en" else "Ελλάδα"}],
          "knowsLanguage":["el","en"],
          "contactPoint":{"@type":"ContactPoint","contactType":"sales","telephone":"+306971919078","availableLanguage":["Greek","English"]},
          "hasOfferCatalog":{"@type":"OfferCatalog","name":t["nav"]["services"],"itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":a,"description":b,"url":url(L,"services")+f"#s{i+1}"}} for i,(a,b,_) in enumerate(t["svc_detail"])]}},
         {"@type":"WebSite","@id":site,"url":BASE+"/","name":"PG AI Solutions","publisher":{"@id":org},"inLanguage":["en","el"]},
         {"@type":"WebPage","@id":page+"#page","url":page,"name":t["titles"][p],"description":t["descs"][p],"inLanguage":t["lang"],"isPartOf":{"@id":site},"about":{"@id":org}}]
    if p != "index":
        g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":t["crumb"],"item":url(L,"index")},{"@type":"ListItem","position":2,"name":t["titles"][p].split(" | ")[0],"item":page}]})
    if p == "services":
        for i,(a,b,lst) in enumerate(t["svc_detail"]):
            g.append({"@type":"Service","@id":page+f"#s{i+1}","name":a,"description":b,"serviceType":a,"provider":{"@id":org},"areaServed":{"@type":"Country","name":"Greece" if L=="en" else "Ελλάδα"},"url":page+f"#s{i+1}"})
        g.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in t["faq"]]})
    if p == "work":
        items = []
        for i,pj in enumerate(PROJECTS):
            d = pj[L]; it = {"@type":"CreativeWork","name":d["name"],"description":d["desc"],"genre":d["kind"],"image":f'{BASE}/assets/work/{pj["img"]}.webp',"creator":{"@id":org},"keywords":", ".join(d["tags"])}
            if pj["live"]: it["url"] = pj["live"]
            items.append({"@type":"ListItem","position":i+1,"item":it})
        g.append({"@type":"ItemList","name":plain(t["work_intro"][1]),"itemListElement":items})
    return {"@context":"https://schema.org","@graph":g}

def head(L, p, pre):
    t = T[L]; title = t["titles"][p]; desc = t["descs"][p]
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{url(l,p)}">\n' for l in ("en","el")) + f'<link rel="alternate" hreflang="x-default" href="{url("en",p)}">\n'
    ld = '<script type="application/ld+json">' + json.dumps(schema(L, p), ensure_ascii=False) + '</script>\n'
    analytics = f'<script>window.PG_ANALYTICS={{"id":{json.dumps(GA4_ID)}}};</script>\n' if GA4_ID else '<script>window.PG_ANALYTICS={"id":""};</script>\n'
    protection = f'<script>window.PG_TURNSTILE_SITE_KEY={json.dumps(TURNSTILE_SITE_KEY)};</script>\n'
    other = "el" if L == "en" else "en"
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#06080F" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url(L,p)}">
{alts}<meta property="og:type" content="website">
<meta property="og:site_name" content="PG AI Solutions">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url(L,p)}">
<meta property="og:image" content="{BASE}/assets/og-image.png?v={V}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{t["og_alt"]}">
<meta property="og:locale" content="{t["locale"]}">
<meta property="og:locale:alternate" content="{T[other]["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/assets/og-image.png?v={V}">
{ld}{analytics}{protection}<link rel="icon" type="image/svg+xml" href="{pre}logo/pg-icon.svg">
<link rel="apple-touch-icon" href="{pre}assets/apple-touch-icon.png">
<link rel="preload" href="{pre}assets/fonts/manrope-{"greek" if L=="el" else "latin"}-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/site.css?v={V}">
<script>(function(d){{d.classList.add('js');try{{var t=localStorage.getItem('pg-theme');if(t)d.setAttribute('data-theme',t)}}catch(e){{}}}})(document.documentElement)</script>
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
'''

def header(L, p, pre):
    t = T[L]; n = t["nav"]
    other_pre = "../" if L == "el" else "el/"
    other = other_pre + ("" if p == "index" else f"{p}.html")
    links = "".join(f'<a href="{fn(k)}"{" aria-current=\"page\"" if k==p else ""}{" class=\"hide-s\"" if k=="index" else ""}>{n[k]}</a>' for k in PAGES)
    return f'''<header class="hd"><div class="wrap">
<a class="logo" href="./" aria-label="PG AI Solutions">{LOGO}<span><b>PG AI</b> Solutions</span></a>
<nav class="nav" aria-label="Main">{links}<a href="{"./" if p in ("privacy","terms") else ""}#contact" class="hide-s">{n["contact"]}</a><button class="theme" type="button" aria-label="{t["theme"]}" title="{t["theme"]}"><span aria-hidden="true"></span></button><a class="lang" href="{other}" hreflang="{t["other"]}" lang="{t["other"]}">{t["other_label"]}</a></nav>
</div></header>
'''

def sec_head(h, tag="h2"):
    e, title, lead = h
    return f'<div class="sec-head"><span class="eyebrow">{e}</span><{tag} class="h2">{title}</{tag}><p class="lead">{lead}</p></div>'

def intro(h, L=None, p=None):
    e, title, lead = h
    crumb = ""
    if L and p and p != "index":
        parent = plain(T[L]["titles"][p].split(" | ")[0])
        crumb = f'<nav class="breadcrumb" aria-label="{"Breadcrumb" if L == "en" else "Διαδρομή"}"><ol><li><a href="{url(L, "index")}">{T[L]["crumb"]}</a></li><li aria-current="page">{html.escape(parent)}</li></ol></nav>'
    return f'<section class="intro"><div class="wrap">{crumb}<span class="eyebrow">{e}</span><h1 class="h1">{title}</h1><p class="lead">{lead}</p></div></section>'

def strip(L, pre):
    out = []
    for pj in PROJECTS:
        d = pj[L]
        out.append(f'<a class="wcard" href="work.html#{pj["id"]}"><span class="shot"><img src="{pre}assets/work/{pj["img"]}.webp?v={V}" width="480" height="1038" alt="" loading="lazy" decoding="async"></span><small>{d["kind"]}</small><b>{d["name"]}</b></a>')
    return '<div class="strip">' + "".join(out) + "</div>"

def steps(L):
    return '<div class="steps">' + "".join(f'<div class="step"><span class="n">0{i+1}</span><h3 class="h3">{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(T[L]["steps"])) + "</div>"

def page_index(L, pre):
    t = T[L]; h = t["hero"]
    more = "Δείτε" if L=="el" else "More on"
    rows = "".join(f'<a class="scard rv" href="services.html#s{i+1}" aria-label="{more} {a}"><span class="sn">0{i+1}</span><svg class="smark" viewBox="0 0 48 16" aria-hidden="true"><path d="M2 12 L14 4 L26 10 L40 3" fill="none" stroke="url(#sg)" stroke-width="1.5"/><rect x="0" y="10" width="4" height="4" fill="#0593C6"/><rect x="38" y="1" width="4" height="4" fill="#D83995"/></svg><h3 class="h3">{a}</h3><p>{b}</p><span class="smore">{more} <i aria-hidden="true">→</i></span></a>' for i,(a,b) in enumerate(t["svcs"]))
    k = 0; lines = []
    for txt, acc in h["h1"]:
        ws = []
        for w in txt.split():
            ws.append(f'<span class="wd{" g" if acc else ""}" style="--d:{200+70*k}ms">{w}</span>'); k += 1
        lines.append(" ".join(ws))
    h1 = lines[0] + "<br>" + " ".join(lines[1:])
    a = t["ask"]
    hpanel = '<nav class="hpanel fade" style="--d:1300ms" aria-label="' + t["nav"]["services"] + '"><span class="eyebrow">' + t["svc_head"][0] + '</span>' + "".join(f'<a href="services.html#s{i+1}"><span class="n">0{i+1}</span><b>{x}</b><i aria-hidden="true">→</i></a>' for i,(x,_) in enumerate(t["svcs"])) + f'<a class="hp-work" href="work.html"><span class="n">↗</span><b>{t["work_head"][0]}</b><i aria-hidden="true">→</i></a></nav>'
    chips = "".join(f"<span>{c}</span>" for c in a["chips"])
    plan = f'<small>{a["note"]}</small>' + "".join(f"<div><b>{x}</b> · {y}</div>" for x, y in a["plan"])
    return f'''<section class="hero" aria-labelledby="hero-h"><canvas role="img" aria-label="{h["aria"]}"></canvas>
<div class="wrap"><div class="hero-txt"><span class="eyebrow live fade" style="--d:100ms">{h["tag"]}</span><h1 class="h1" id="hero-h">{h1}</h1></div>
<div class="stage"></div>
<div class="hero-txt hero-sub"><p class="lead fade" style="--d:850ms">{h["sub"]}</p>
<div class="hero-act fade" style="--d:1000ms"><a class="btn" href="#contact">{h["cta"]} <i aria-hidden="true">→</i></a><a class="txtlink" href="work.html">{h["link"]}</a></div></div>
{hpanel}</div>
</section>
<section class="sec ask"><div class="wrap"><div class="sec-head"><span class="eyebrow">{a["eyebrow"]}</span><h2 class="h2">{a["h"]}</h2><p class="lead">{a["lead"]}</p></div>
<div class="prompt" data-q="{html.escape(a["q"], quote=True)}"><p class="pin" aria-label="{html.escape(a["q"], quote=True)}"></p><div class="chips">{chips}</div><div class="plan">{plan}</div><a class="btn" href="#contact">{a["cta"]} <i aria-hidden="true">→</i></a></div></div></section>
<section class="sec"><svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="sg" x1="0" x2="1"><stop offset="0" stop-color="#3FB4E0"/><stop offset="1" stop-color="#F06BB4"/></linearGradient></defs></svg><div class="wrap">{sec_head(t["svc_head"])}<div class="sgrid">{rows}</div></div></section>
<section class="sec alt"><div class="wrap">{sec_head(t["work_head"])}{strip(L, pre)}<p style="margin-top:32px"><a class="btn line" href="work.html">{t["all_work"]} <i aria-hidden="true">→</i></a></p></div></section>
<section class="cta-band"><div class="wrap"><div><span class="eyebrow">{t["band"][0]}</span><h2 class="h2">{t["band"][1]}</h2><p class="lead">{t["band"][2]}</p></div><a class="btn" href="#contact">{t["band"][3]} <i aria-hidden="true">→</i></a></div></section>
'''

def start_sec(L, cls="sec"):
    t = T[L]
    st = '<div class="steps steps3">' + "".join(f'<div class="step"><span class="n">0{i+1}</span><h3 class="h3">{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(t["start"])) + "</div>"
    return f'<section class="{cls}"><div class="wrap">{sec_head(t["start_head"])}{st}</div></section>'

def faq_sec(L):
    t = T[L]
    items = "".join(f'<details class="qa"><summary><h3 class="h3">{q}</h3><i aria-hidden="true"></i></summary><p>{a}</p></details>' for q,a in t["faq"])
    return f'<section class="sec alt" id="faq"><div class="wrap">{sec_head(t["faq_head"])}<div class="faq">{items}</div></div></section>'

def packages_sec(L):
    t = T[L]["packages"]
    items = "".join(f'<div class="step"><span class="n">{n}</span><h3 class="h3">{name}</h3><p>{desc}</p><p><a class="txtlink" href="#contact">{cta} <i aria-hidden="true">→</i></a></p></div>' for n,name,desc,cta in t["items"])
    return f'<section class="sec alt"><div class="wrap">{sec_head(t["head"])}<div class="steps">{items}</div></div></section>'

def page_services(L, pre):
    t = T[L]; out = []
    for i,(a,b,lst) in enumerate(t["svc_detail"]):
        li = "".join(f"<li>{x}</li>" for x in lst)
        out.append(f'<div class="svc" id="s{i+1}"><span class="n">0{i+1}</span><div class="body"><h2 class="h2">{a}</h2><p class="lead">{b}</p></div><ul class="plist">{li}</ul></div>')
    return intro(t["services_intro"], L, "services") + f'<section class="sec" style="padding-top:0"><div class="wrap">{"".join(out)}</div></section><section class="sec alt"><div class="wrap">{sec_head(t["proc_head"])}{steps(L)}</div></section>' + packages_sec(L) + start_sec(L) + faq_sec(L)

def page_work(L, pre):
    t = T[L]; out = []
    for pj in PROJECTS:
        d = pj[L]
        live = f'<p><a class="btn line" href="{pj["live"]}" target="_blank" rel="noopener">{t["live"]} <i aria-hidden="true">↗</i></a></p>' if pj["live"] else ""
        st = ('<div class="stats">' + "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in d["stats"]) + '</div>') if d["stats"] else ""
        li = "".join(f"<li>{x}</li>" for x in d["pts"]); tg = "".join(f"<span>{x}</span>" for x in d["tags"])
        cls = "status live" if d["status"] == "Live" else "status"
        out.append(f'''<article class="proj" id="{pj["id"]}"><div class="pshot"><img src="{pre}assets/work/{pj["img"]}.webp?v={V}" width="480" height="1038" alt="{d["name"]}: {d["kind"].lower()}{", screenshot" if L=="en" else ", στιγμιότυπο"}" loading="lazy" decoding="async"></div>
<div class="pbody"><span class="eyebrow">{d["kind"]}</span><h2 class="h2">{d["name"]}</h2><span class="{cls}">{d["status"]}</span><p class="lead">{d["desc"]}</p>{st}<ul class="plist">{li}</ul><div class="tags">{tg}</div>{live}</div></article>''')
    return intro(t["work_intro"], L, "work") + f'<section><div class="wrap">{"".join(out)}</div></section>'

def page_studio(L, pre):
    t = T[L]
    spec = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a,b in t["spec"])
    return intro(t["studio_intro"], L, "studio") + f'<section class="sec"><div class="wrap"><dl class="spec">{spec}</dl></div></section><section class="sec alt"><div class="wrap">{sec_head(t["proc_head"])}{steps(L)}</div></section>'

def contact(L):
    c = T[L]["contact"]
    tj = html.escape(json.dumps(c["t"], ensure_ascii=False), quote=True)
    return f'''<section class="contact" id="contact" aria-labelledby="c-h"><div class="wrap">
<div class="cinfo"><span class="eyebrow">{c["eyebrow"]}</span><h2 class="h2" id="c-h">{c["h"]}</h2><p class="lead">{c["lead"]}</p>
<dl><div><dt>{c["phone"]}</dt><dd><a href="tel:+306971919078">+30 697 191 9078</a></dd></div><div><dt>{c["where"]}</dt><dd>{c["where_v"]}</dd></div><div><dt>{c["reply"]}</dt><dd>{c["reply_v"]}</dd></div></dl></div>
<form class="cf" action="https://formspree.io/f/xyeyvzga" method="POST" data-t="{tj}">
<input type="hidden" name="_subject" value="{c["subj1"]}"><input type="hidden" name="Πηγή" value="PG AI Solutions site">
<input type="hidden" name="_form_started" value="">
<input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
<fieldset class="who"><legend class="hp">{c["who1"]} / {c["who2"]}</legend><label><input type="radio" name="Interest" value="Project" data-subj="{c["subj1"]}" checked><span>{c["who1"]}</span></label><label><input type="radio" name="Interest" value="Collaboration" data-subj="{c["subj2"]}"><span>{c["who2"]}</span></label></fieldset>
<div class="f2"><div class="fld"><label for="f-name">{c["name"]}</label><input id="f-name" name="Name" autocomplete="name" maxlength="80" required></div><div class="fld"><label for="f-mail">{c["mail"]}</label><input id="f-mail" type="email" name="Email" autocomplete="email" maxlength="254" required></div></div>
<div class="fld"><label for="f-budget">{T[L]["budget"]["label"]}</label><select id="f-budget" name="Budget">{"".join(f'<option>{o}</option>' for o in T[L]["budget"]["opts"])}</select></div>
<div class="fld"><label for="f-msg">{c["msg"]}</label><textarea id="f-msg" name="Message" placeholder="{c["ph_msg"]}" minlength="10" maxlength="3000" required></textarea></div>
<p class="fnote">{c["consent"]}</p>
<button class="btn" type="submit"><span>{c["send"]}</span> <i aria-hidden="true">→</i></button><p class="note" role="status" aria-live="polite"></p>
</form></div></section>
'''

def footer(L, pre):
    t = T[L]; n = t["nav"]
    links = "".join(f'<a href="{fn(k)}">{n[k]}</a>' for k in PAGES)
    legal = ("Legal details (business name, VAT, GEMI) to be added · Patras, Greece" if L=="en" else "Νομικά στοιχεία (επωνυμία, ΑΦΜ, ΓΕΜΗ) θα προστεθούν · Πάτρα, Ελλάδα")
    return f'''<footer class="ft"><div class="wrap"><div><span>© 2026 PG AI Solutions · {T[L]["contact"]["where_v"]}</span><small>{legal}</small></div><nav aria-label="Footer">{links}<a href="{t["privacy_href"]}">{t["privacy"]}</a><a href="terms.html">{"Terms of use" if L=="en" else "Όροι χρήσης"}</a></nav></div></footer>
<script src="{pre}assets/site.js?v={V}" defer></script>
</body>
</html>
'''

def page_privacy(L, pre):
    body = open(os.path.join(ROOT, f"scripts/content/privacy.{L}.html"), encoding="utf-8").read()
    h = ("Privacy","Privacy <em>policy.</em>","What this website collects, why, and your rights.") if L=="en" else ("Απόρρητο","Πολιτική <em>απορρήτου.</em>","Τι συλλέγει αυτός ο ιστότοπος, γιατί, και ποια είναι τα δικαιώματά σας.")
    return intro(h, L, "privacy") + f'<section class="sec" style="padding-top:clamp(48px,6vw,80px)"><div class="wrap"><article class="prose">{body}</article></div></section>'

def page_terms(L, pre):
    body = open(os.path.join(ROOT, f"scripts/content/terms.{L}.html"), encoding="utf-8").read()
    h = ("Terms","Terms <em>of use.</em>","The rules for using this website.") if L=="en" else ("Όροι","Όροι <em>χρήσης.</em>","Οι κανόνες χρήσης αυτού του ιστότοπου.")
    return intro(h, L, "terms") + f'<section class="sec" style="padding-top:clamp(48px,6vw,80px)"><div class="wrap"><article class="prose">{body}</article></div></section>'

BUILD = dict(index=page_index, services=page_services, work=page_work, studio=page_studio, privacy=page_privacy, terms=page_terms)
for L in ("en", "el"):
    pre = "../" if L == "el" else ""
    for p in PAGES + ["privacy", "terms"]:
        body = head(L, p, pre) + header(L, p, pre) + '<main id="main">\n' + BUILD[p](L, pre) + '\n</main>\n' + (contact(L) if p not in ("privacy", "terms") else "") + footer(L, pre)
        path = os.path.join(ROOT, "el" if L == "el" else "", "index.html" if p == "index" else f"{p}.html")
        open(path, "w", encoding="utf-8").write(body)
        print("wrote", os.path.relpath(path, ROOT))

# 404 (served from any path, so every link is absolute)
nf = head("en", "index", BASE + "/").replace(T["en"]["titles"]["index"], "Page not found | PG AI Solutions").replace('content="index,follow,max-image-preview:large"', 'content="noindex"')
nf = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\n?', '', nf)
nf += f'''<main id="main"><section class="intro" style="border:0"><div class="wrap"><span class="eyebrow">404</span><h1 class="h1">Page <em>not found.</em></h1><p class="lead">This page does not exist or has moved. Η σελίδα δεν υπάρχει ή έχει μετακινηθεί.</p><div class="hero-act"><a class="btn" href="{BASE}/">Home <i aria-hidden="true">→</i></a><a class="btn line" href="{BASE}/el/" lang="el">Αρχική <i aria-hidden="true">→</i></a></div></div></section></main>
</body>
</html>
'''
open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(nf)
print("wrote 404.html")

# sitemap
urls = []
for p in PAGES + ["privacy", "terms"]:
    for L in ("en","el"):
        loc = url(L,p)
        alt = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{url(l,p)}"/>' for l in ("en","el")) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{url("en",p)}"/>'
        urls.append(f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{TODAY}</lastmod>{alt}\n  </url>")
open(os.path.join(ROOT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
print("wrote sitemap.xml")

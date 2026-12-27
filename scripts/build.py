#!/usr/bin/env python3
"""Χτίζει τις σελίδες του site (EN στη ρίζα, EL στο /el/) από ένα κοινό template.
Χρήση: python3 scripts/build.py   — αλλάζεις κείμενα εδώ, όχι στα .html."""
import json, os, html, re, datetime, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samples, guides
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://pangeo57-debug.github.io/pg-ai-solutions"
V = "31"
GA4_ID = os.environ.get("PG_GA4_ID") or os.environ.get("GA4_MEASUREMENT_ID") or ""
TURNSTILE_SITE_KEY = os.environ.get("PG_TURNSTILE_SITE_KEY") or ""
TODAY = datetime.date.today().isoformat()
LOGO = open(os.path.join(ROOT, "logo/pg-mark.svg"), encoding="utf-8").read().replace(' role="img" aria-label="PG"', ' aria-hidden="true"').replace('id="pgr"', 'id="pgr-h"').replace("url(#pgr)", "url(#pgr-h)")
PAGES = ["index", "services", "samples", "work", "studio"]  # μενού
GUIDES = ["guides"] + guides.ORDER
LEGAL = ["privacy", "terms"]

PROJECTS = [
 dict(id="routepal", img="routepal", size=(640,1081), live="https://pangeo57-debug.github.io/routiq/routiq.html",
  en=dict(kind="Appointment and route planning", name="RoutePal", status="Live",
   desc="For people who visit clients all week. You enter clients and hours, and it builds the week with less driving.",
   pts=["Appointments fit around each client's hours","A map and navigation for every stop","Locks the visits you don't want moved","Sends the new times to clients"]),
  el=dict(kind="Ραντεβού και διαδρομές", name="RoutePal", status="Live",
   desc="Για όσους γυρίζουν σε πελάτες όλη την εβδομάδα. Βάζετε πελάτες και ώρες, και φτιάχνει το πρόγραμμα με λιγότερη οδήγηση.",
   pts=["Τα ραντεβού μπαίνουν στις ώρες που μπορεί ο κάθε πελάτης","Χάρτης και πλοήγηση για κάθε στάση","Κλειδώνετε όσα ραντεβού δεν θέλετε να αλλάξουν","Στέλνει τις νέες ώρες στους πελάτες"])),
 dict(id="cashflow", img="cashflow", size=(640,1255), live="https://pangeo57-debug.github.io/cash-flow/",
  en=dict(kind="Income and expenses", name="Cash Flow", status="Live",
   desc="For freelancers paid by the appointment. It shows what came in today, what is still owed and what the week looks like.",
   pts=["Mark an appointment as paid with one tap","Recurring payments and monthly budgets","Works without internet","Your data stays on your phone"]),
  el=dict(kind="Έσοδα και έξοδα", name="Cash Flow", status="Live",
   desc="Για επαγγελματίες που πληρώνονται με το ραντεβού. Δείχνει τι μπήκε σήμερα, τι σας χρωστάνε και πώς πάει η εβδομάδα.",
   pts=["Σημειώνετε την πληρωμή με ένα πάτημα","Πάγιες πληρωμές και μηνιαία όρια","Δουλεύει χωρίς internet","Τα δεδομένα μένουν στο κινητό σας"])),
 dict(id="mathdecoded", img="mathdecoded", size=(1280,740), live="https://pangeo57-debug.github.io/mathdecoded/",
  en=dict(kind="Website with exercises", name="MathDecoded", status="Live",
   desc="The website of a private maths tutor, for the SAT and the Greek national exams. Students book a first call and practise on the site.",
   pts=["Exercises, puzzles and quizzes that save progress","Installs on the phone like an app","Built on the look the Instagram page already had"]),
  el=dict(kind="Ιστοσελίδα με ασκήσεις", name="MathDecoded", status="Live",
   desc="Ιστοσελίδα για ιδιαίτερα μαθήματα μαθηματικών, για SAT και Πανελλήνιες. Οι μαθητές κλείνουν γνωριμία και εξασκούνται μέσα στο site.",
   pts=["Ασκήσεις, γρίφοι και quiz που κρατούν την πρόοδο","Εγκαθίσταται στο κινητό σαν εφαρμογή","Φτιαγμένη πάνω στο ύφος που είχε ήδη το Instagram"])),
]

T = {
 "en": dict(
  lang="en", locale="en_GB", theme="Switch light / dark theme", other="el", other_label="ΕΛ",
  nav=dict(index="Home", services="Services", samples="Samples", work="Work", studio="Studio", contact="Contact"),
  titles=dict(index="Websites, AI Agents & SEO in Patras | PG AI Solutions", services="Web Design, AI Agents, SEO & Apps | PG AI Solutions", samples="Sample Websites for Small Businesses | PG AI Solutions", work="Our Work: Websites & Apps | PG AI Solutions", studio="Web Studio in Patras, Greece | PG AI Solutions", privacy="Privacy Policy | PG AI Solutions", terms="Terms of Use | PG AI Solutions"),
  descs=dict(index="Websites, AI agents, SEO and apps for small businesses in Patras and across Greece. Tell us what you need and we reply within one working day.", services="Websites and e-shops, AI agents for messages and bookings, SEO and custom apps, from one studio in Patras. You get a written proposal first.", samples="Six sample websites you can open: taverna, barber, rooms, plumber, physiotherapist and online shop. Try the bookings, the cart and the QR menu.", work="What PG AI Solutions has built: RoutePal for appointments and routes, Cash Flow for income and expenses, and the MathDecoded tutoring site.", studio="PG AI Solutions is a small studio in Patras, Greece. See how we work, from the first call to the finished website, AI agent or app.", privacy="How the PG AI Solutions website handles personal data: what we collect, why, who receives it, how long we keep it and your rights.", terms="Terms of use for the PG AI Solutions website in Patras: content, accuracy of information, links to other sites and governing law."),
  crumb="Home", skip="Skip to content",
  og_alt="PG AI Solutions: websites, AI agents, SEO and apps from Patras, Greece",
  hero=dict(h1=[("Websites, AI agents and SEO",0),("for small businesses in Patras.",1)], sub="This map finds the shortest way through every stop. We wrote it, and we can write something for your business too.", cta="Tell us what you need", link="See our work",
   hint="Tap the map to add a stop.", again="New stops", aria="Interactive map with streets and stops. A program finds the shortest route through all the stops."),
  svc_head="What we do",
  svcs=[
   ("Websites & e-shops","Fast sites in Greek and English, that you own.","About websites"),
   ("AI agents","They answer messages, book appointments and pass the hard ones to you.","About AI agents"),
   ("SEO","So people find you when they search for what you sell.","About SEO"),
   ("Apps","For routes, bookings and the work you now do on paper.","About apps")],
  agent=dict(label="Example. Choose a message:", did="What the agent does", you="You", ex=[
   ("Hi, do you have a table for 4 tomorrow at 9?",["Reads it as a booking: 4 people, tomorrow, 21:00","Checks that a table is free","Books it and confirms to the customer"],""),
   ("Can I move Thursday's appointment to Friday?",["Finds the customer's Thursday appointment","Offers the free times on Friday","Moves it once they choose"],""),
   ("The order arrived broken. I want my money back.",["Sees a complaint about money and does not decide alone","Tells the customer that a person will reply","Sends you the message with the order details"],"This one goes to you")]),
  seo=dict(label="Try it with your business:", name="Name", what="What you do", where="Area", v=("Kyma","Seafood restaurant","Patras"), title="{what} in {where} | {name}", desc="{name}, {what} in {where}. See opening hours, photos and phone number, or send us a message.", ok="The title fits in Google's results.", long="Too long: Google will probably cut it.", note="How a result could look on Google"),
  shot=dict(site="MathDecoded, a website we built", app="RoutePal, an app we built", before="A week planned by hand", after="The same week in RoutePal"),
  see="See the project", live="Open it",
  services_intro=("Websites, AI agents, <em>SEO and apps</em>","You can start with one. Every job begins with a written proposal: what is included, when it is ready and what it costs."),
  svc_detail=[
   ("Websites & e-shops","Websites and online shops for small businesses, in Greek and English.",["Designed for your business, with your photos and texts","Made for the phone first","Set up for Google from day one","Hosting, updates and backups if you want them"],"Ask for a website","I need a website for "),
   ("AI agents","Programs that take repeated work off your hands, inside limits you set.",["Answer customers on the channels you already use","Book, move and cancel appointments","Enter orders and requests where you keep them","Pass anything unclear to you","You can read every conversation"],"Ask for an AI agent","I would like an AI agent to "),
   ("SEO","Technical and local SEO, so customers find you on Google.",["A check of your site and the fixes it needs","Titles and descriptions people click","Your Google Business Profile","A monthly report in plain words"],"Ask for an SEO check","I would like an SEO check for the site "),
   ("Apps","Web apps for work that no ready-made program fits.",["Routes and weekly schedules","Bookings and customer lists","Pages that show the day's numbers","Works on phone and computer"],"Ask for an app","I need an app that ")],
  see_samples="See samples",
  plan=dict(h="Put your request together", p="Choose what you want. You end up with a list for us, or for anyone else you ask.",
   kind=["What you want",[["new","A new site",""],["redo","A new version of an old site","The address of the old site, and who has its passwords"],["shop","An online shop","A table with products, prices, photos and stock"]]],
   pages=["How many pages",["1 page","2 to 5 pages","6 to 10 pages","More than 10 pages","Number of pages: not sure"]],
   does=["What it should have",[["book","Bookings or appointments","Your services, how long each takes, and your hours"],["pay","Card payments","An account with a payment provider, in your name"],["menu","A menu or catalogue with a QR code","The menu with its prices"],["lang","A second language","Which language, and whether you have a translation"],["edit","Texts and prices we can change ourselves","Who will make the changes"],["agent","An AI agent that answers messages","Ten customer messages, without names"],["seo","SEO","Access to your Google Business Profile, if you have one"]]],
   have=["What you already have",[["domain","A domain","A name for the domain. It is registered in your name."],["text","Texts","What you do, for whom, your hours and phone number"],["photo","Photos","Ten to fifteen photos"],["logo","A logo",""]]],
   out="Your request", need="What we will ask you for", want="I want", does_l="It should have", have_l="I already have", biz="My business is ", use="Put it in the message", copy="Copy", copied="Copied", nocopy="Could not copy. Select the text and copy it."),
  faq_head="Questions we get",
  faq=[("How much does a website or an app cost?","It depends on what it includes. After a first call you get a written proposal with the price and the time."),
       ("How quickly do you reply?","Within one working day."),
       ("Do you work outside Patras?","Yes, by phone and video call, in Greek and English."),
       ("Who owns the site, the domain and the data?","You do. The accounts are in your name."),
       ("How long until SEO shows results?","Technical fixes can help within weeks. Steady rankings usually take three to six months."),
       ("Can an AI agent make mistakes?","Yes. It works inside limits you set and gives you the unclear cases. We test it on your own messages before customers see it."),
       ("Where does my customers' data go?","The messages go to an AI provider, which writes the reply. Before we start, we tell you in writing what is sent and agree the terms with you.")],
  work_intro=("Three things <em>we built</em>","All three are live. Open them and try them."),
  studio_intro=("First we understand the job. <em>Then we build.</em>","We are a small studio in Patras. We take on a few projects at a time."),
  spec=[("Where","Patras, Greece"),("What","Websites, AI agents, SEO, apps"),("Languages","Greek and English"),("Clients","In Patras and remotely")],
  proc_head="How a project goes",
  steps=[("We talk","By phone or in person. You tell us what you want and who will use it."),("You get a proposal","What is included, how long it takes and what it costs, in writing."),("We build it in parts","You see each part working before we start the next."),("It goes live","We hand over the accounts and stay for changes and problems.")],
  how=("The map on our home page","It starts with the stops in random order. Then it changes the order again and again, and keeps every change that makes the route shorter. RoutePal does the same for real appointments, where people also have hours and the roads have traffic.","Try the map"),
  contact=dict(h="Tell us what you need", lead="Write it the way you would say it. We reply within one working day.", phone="Phone", where="Studio", where_v="Patras, Greece",
    consent='By sending this form you agree to our <a href="privacy.html">privacy policy</a>.', who1="New project", who2="Partnership", subj1="New project inquiry · PG AI Solutions", subj2="Collaboration inquiry · PG AI Solutions",
    name="Name", mail="Email", msg="Message", ph_msg="For example: I run a small hotel and need a new site with bookings.", send="Send message", start="Start with one of these:",
    chips=[("A website","I need a website for "),("An online shop","I need an online shop that sells "),("An AI agent","I would like an AI agent to "),("SEO","I would like an SEO check for the site "),("An app","I need an app that ")],
    t=dict(sending="Sending…", sent="Sent ✓", send="Send message", thanks="Thank you. We will reply to you soon.", fail="The message could not be sent. Please try again or call +30 697 191 9078.")),
  budget=dict(label="Budget", opts=["Not sure yet","€2,000 – €5,000","€5,000 – €15,000","€15,000+"]),
  privacy="Privacy policy", privacy_href="privacy.html", terms="Terms of use",
 ),
 "el": dict(
  lang="el", locale="el_GR", theme="Εναλλαγή ανοιχτού / σκούρου θέματος", other="en", other_label="EN",
  nav=dict(index="Αρχική", services="Υπηρεσίες", samples="Δείγματα", work="Έργα", studio="Studio", contact="Επικοινωνία"),
  titles=dict(index="Κατασκευή Ιστοσελίδων, SEO & AI Πάτρα | PG AI Solutions", services="Ιστοσελίδες, AI Agents, SEO & Εφαρμογές | PG AI Solutions", samples="Δείγματα Ιστοσελίδων ανά Επάγγελμα | PG AI Solutions", work="Έργα: Εφαρμογές & Ιστοσελίδες | PG AI Solutions", studio="Studio Ιστοσελίδων στην Πάτρα | PG AI Solutions", privacy="Πολιτική Απορρήτου | PG AI Solutions", terms="Όροι Χρήσης | PG AI Solutions"),
  descs=dict(index="Κατασκευή ιστοσελίδων, AI agents, SEO και εφαρμογές για μικρές επιχειρήσεις στην Πάτρα και σε όλη την Ελλάδα. Απαντάμε σε μία εργάσιμη.", services="Κατασκευή ιστοσελίδων και e-shop, AI agents για μηνύματα και ραντεβού, SEO και εφαρμογές από ένα studio στην Πάτρα. Πρώτα γραπτή πρόταση.", samples="Έξι δείγματα ιστοσελίδων που ανοίγουν: ταβέρνα, κουρείο, δωμάτια, υδραυλικός, φυσικοθεραπεία και e-shop. Δοκιμάστε κρατήσεις, καλάθι και μενού QR.", work="Τι έχει φτιάξει η PG AI Solutions: το RoutePal για ραντεβού και διαδρομές, το Cash Flow για έσοδα και έξοδα και το site του MathDecoded.", studio="Η PG AI Solutions είναι μικρό studio στην Πάτρα. Δείτε πώς δουλεύουμε, από την πρώτη κουβέντα μέχρι την έτοιμη ιστοσελίδα ή εφαρμογή.", privacy="Πώς ο ιστότοπος της PG AI Solutions διαχειρίζεται προσωπικά δεδομένα: τι συλλέγουμε, γιατί, ποιος τα λαμβάνει, για πόσο και τα δικαιώματά σας.", terms="Όροι χρήσης του ιστότοπου της PG AI Solutions στην Πάτρα: περιεχόμενο, ακρίβεια πληροφοριών, σύνδεσμοι προς άλλα site και εφαρμοστέο δίκαιο."),
  crumb="Αρχική", skip="Μετάβαση στο περιεχόμενο",
  og_alt="PG AI Solutions: ιστοσελίδες, AI agents, SEO και εφαρμογές από την Πάτρα",
  hero=dict(h1=[("Ιστοσελίδες, AI agents και SEO",0),("για μικρές επιχειρήσεις στην Πάτρα.",1)], sub="Ο χάρτης βρίσκει τον πιο σύντομο δρόμο για όλες τις στάσεις. Τον φτιάξαμε εμείς, και μπορούμε να φτιάξουμε κάτι και για τη δική σας δουλειά.", cta="Πείτε μας τι χρειάζεστε", link="Δείτε τα έργα μας",
   hint="Πατήστε στον χάρτη για να βάλετε στάση.", again="Νέες στάσεις", aria="Διαδραστικός χάρτης με δρόμους και στάσεις. Ένα πρόγραμμα βρίσκει τη συντομότερη διαδρομή για όλες τις στάσεις."),
  svc_head="Τι κάνουμε",
  svcs=[
   ("Ιστοσελίδες & e-shop","Γρήγορα site στα ελληνικά και στα αγγλικά, που είναι δικά σας.","Για τις ιστοσελίδες"),
   ("AI agents","Απαντούν σε μηνύματα, κλείνουν ραντεβού και δίνουν τα δύσκολα σε εσάς.","Για τους AI agents"),
   ("SEO","Για να σας βρίσκουν όσοι ψάχνουν αυτό που πουλάτε.","Για το SEO"),
   ("Εφαρμογές","Για δρομολόγια, κρατήσεις και ό,τι κάνετε τώρα στο χαρτί.","Για τις εφαρμογές")],
  agent=dict(label="Παράδειγμα. Διαλέξτε μήνυμα:", did="Τι κάνει ο agent", you="Εσείς", ex=[
   ("Καλησπέρα, έχετε τραπέζι για 4 αύριο στις 9;",["Καταλαβαίνει ότι είναι κράτηση: 4 άτομα, αύριο, 21:00","Ελέγχει αν υπάρχει ελεύθερο τραπέζι","Κλείνει την κράτηση και το επιβεβαιώνει στον πελάτη"],""),
   ("Γίνεται να πάει το ραντεβού της Πέμπτης την Παρασκευή;",["Βρίσκει το ραντεβού της Πέμπτης","Προτείνει τις ελεύθερες ώρες της Παρασκευής","Το αλλάζει μόλις διαλέξει ο πελάτης"],""),
   ("Η παραγγελία ήρθε σπασμένη. Θέλω τα λεφτά μου πίσω.",["Βλέπει παράπονο για χρήματα και δεν αποφασίζει μόνος του","Λέει στον πελάτη ότι θα του απαντήσει άνθρωπος","Σας στέλνει το μήνυμα μαζί με την παραγγελία"],"Αυτό έρχεται σε εσάς")]),
  seo=dict(label="Δοκιμάστε το με τη δική σας επιχείρηση:", name="Όνομα", what="Τι κάνετε", where="Περιοχή", v=("Το Κύμα","Ψαροταβέρνα","Πάτρα"), title="{what} {where} | {name}", desc="{name}: {what}, {where}. Δείτε ωράριο, φωτογραφίες και τηλέφωνο ή στείλτε μας μήνυμα.", ok="Ο τίτλος χωράει στα αποτελέσματα του Google.", long="Μεγάλος τίτλος: το Google μάλλον θα τον κόψει.", note="Πώς μπορεί να φαίνεται ένα αποτέλεσμα στο Google"),
  shot=dict(site="MathDecoded, ιστοσελίδα που φτιάξαμε", app="RoutePal, εφαρμογή που φτιάξαμε", before="Εβδομάδα φτιαγμένη με το χέρι", after="Η ίδια εβδομάδα στο RoutePal"),
  see="Δείτε το έργο", live="Ανοίξτε το",
  services_intro=("Ιστοσελίδες, AI agents, <em>SEO και εφαρμογές</em>","Μπορείτε να ξεκινήσετε με ένα. Κάθε δουλειά αρχίζει με γραπτή πρόταση: τι περιλαμβάνει, πότε θα είναι έτοιμη και πόσο κοστίζει."),
  svc_detail=[
   ("Ιστοσελίδες & e-shop","Κατασκευή ιστοσελίδων και ηλεκτρονικών καταστημάτων για μικρές επιχειρήσεις, στα ελληνικά και στα αγγλικά.",["Σχεδιασμένες για τη δική σας επιχείρηση, με δικές σας φωτογραφίες και κείμενα","Φτιαγμένες πρώτα για το κινητό","Έτοιμες για το Google από την πρώτη μέρα","Φιλοξενία, ενημερώσεις και αντίγραφα, αν τα θέλετε"],"Ζητήστε ιστοσελίδα","Χρειάζομαι ιστοσελίδα για "),
   ("AI agents","Προγράμματα που αναλαμβάνουν τη δουλειά που επαναλαμβάνεται, μέσα στα όρια που βάζετε εσείς.",["Απαντούν στους πελάτες εκεί που σας γράφουν ήδη","Κλείνουν, αλλάζουν και ακυρώνουν ραντεβού","Περνούν παραγγελίες και αιτήματα εκεί που τα κρατάτε","Δίνουν σε εσάς ό,τι δεν είναι ξεκάθαρο","Μπορείτε να διαβάσετε κάθε συνομιλία"],"Ζητήστε AI agent","Θα ήθελα έναν AI agent που να "),
   ("SEO","Τεχνικό και τοπικό SEO, για να σας βρίσκουν οι πελάτες στο Google.",["Έλεγχος του site σας και οι διορθώσεις που χρειάζεται","Τίτλοι και περιγραφές που φέρνουν κλικ","Το προφίλ σας στο Google Business","Μηνιαία αναφορά με απλά λόγια"],"Ζητήστε έλεγχο SEO","Θα ήθελα έλεγχο SEO για το site "),
   ("Εφαρμογές","Web εφαρμογές για δουλειές που δεν τις καλύπτει κανένα έτοιμο πρόγραμμα.",["Δρομολόγια και εβδομαδιαίο πρόγραμμα","Κρατήσεις και πελατολόγιο","Σελίδες που δείχνουν τα νούμερα της ημέρας","Δουλεύουν σε κινητό και υπολογιστή"],"Ζητήστε εφαρμογή","Χρειάζομαι εφαρμογή που να ")],
  see_samples="Δείτε δείγματα",
  plan=dict(h="Φτιάξτε το αίτημά σας", p="Διαλέξτε ό,τι θέλετε. Στο τέλος έχετε μια λίστα για εμάς, ή για όποιον άλλον ρωτήσετε.",
   kind=["Τι θέλετε",[["new","Καινούριο site",""],["redo","Ανανέωση παλιού site","Τη διεύθυνση του παλιού site, και ποιος έχει τους κωδικούς"],["shop","E-shop","Πίνακα με προϊόντα, τιμές, φωτογραφίες και απόθεμα"]]],
   pages=["Πόσες σελίδες",["1 σελίδα","2 με 5 σελίδες","6 με 10 σελίδες","Πάνω από 10 σελίδες","Σελίδες: δεν ξέρω ακόμα"]],
   does=["Τι να κάνει",[["book","Κρατήσεις ή ραντεβού","Υπηρεσίες με τη διάρκειά τους, και το ωράριο"],["pay","Πληρωμές με κάρτα","Λογαριασμό σε πάροχο πληρωμών, στο όνομά σας"],["menu","Μενού ή κατάλογος με QR","Τον κατάλογο με τις τιμές"],["lang","Δεύτερη γλώσσα","Ποια γλώσσα, και αν έχετε μετάφραση"],["edit","Να αλλάζουμε μόνοι μας κείμενα και τιμές","Ποιος θα κάνει τις αλλαγές"],["agent","AI agent που απαντά σε μηνύματα","Δέκα μηνύματα πελατών, χωρίς ονόματα"],["seo","SEO","Πρόσβαση στο Google Business Profile, αν υπάρχει"]]],
   have=["Τι έχετε ήδη",[["domain","Domain","Ένα όνομα για το domain. Κλείνεται στο όνομά σας."],["text","Κείμενα","Τι κάνετε, για ποιον, ωράριο και τηλέφωνο"],["photo","Φωτογραφίες","Δέκα με δεκαπέντε φωτογραφίες"],["logo","Λογότυπο",""]]],
   out="Το αίτημά σας", need="Τι θα σας ζητήσουμε", want="Θέλω", does_l="Να έχει", have_l="Έχω ήδη", biz="Η επιχείρησή μου είναι ", use="Βάλτε το στο μήνυμα", copy="Αντιγραφή", copied="Αντιγράφηκε", nocopy="Δεν αντιγράφηκε. Επιλέξτε το κείμενο και αντιγράψτε το."),
  faq_head="Τι μας ρωτάνε",
  faq=[("Πόσο κοστίζει μια ιστοσελίδα ή εφαρμογή;","Εξαρτάται από το τι περιλαμβάνει. Μετά την πρώτη κουβέντα παίρνετε γραπτή πρόταση με την τιμή και τον χρόνο."),
       ("Σε πόσο χρόνο απαντάτε;","Μέσα σε μία εργάσιμη."),
       ("Δουλεύετε εκτός Πάτρας;","Ναι, με τηλέφωνο και βιντεοκλήση, στα ελληνικά και στα αγγλικά."),
       ("Σε ποιον ανήκουν το site, το domain και τα δεδομένα;","Σε εσάς. Οι λογαριασμοί είναι στο όνομά σας."),
       ("Σε πόσο καιρό φαίνεται το SEO;","Οι τεχνικές διορθώσεις μπορεί να βοηθήσουν σε λίγες εβδομάδες. Για σταθερές θέσεις θέλει συνήθως τρεις με έξι μήνες."),
       ("Μπορεί ένας AI agent να κάνει λάθη;","Ναι. Γι' αυτό δουλεύει μέσα σε όρια που βάζετε εσείς και σας δίνει όσα δεν είναι ξεκάθαρα. Τον δοκιμάζουμε στα δικά σας μηνύματα πριν τον δουν οι πελάτες."),
       ("Πού πηγαίνουν τα δεδομένα των πελατών μου;","Τα μηνύματα πηγαίνουν σε έναν πάροχο AI, που γράφει την απάντηση. Πριν ξεκινήσουμε, σας λέμε γραπτά τι στέλνεται και συμφωνούμε τους όρους.")],
  work_intro=("Τρία πράγματα <em>που φτιάξαμε</em>","Λειτουργούν και τα τρία. Ανοίξτε τα και δοκιμάστε τα."),
  studio_intro=("Πρώτα καταλαβαίνουμε τη δουλειά. <em>Μετά φτιάχνουμε.</em>","Είμαστε ένα μικρό studio στην Πάτρα. Παίρνουμε λίγα έργα κάθε φορά."),
  spec=[("Πού","Πάτρα, Ελλάδα"),("Τι","Ιστοσελίδες, AI agents, SEO, εφαρμογές"),("Γλώσσες","Ελληνικά και αγγλικά"),("Πελάτες","Στην Πάτρα και από απόσταση")],
  proc_head="Πώς πάει ένα έργο",
  steps=[("Μιλάμε","Στο τηλέφωνο ή από κοντά. Μας λέτε τι θέλετε και ποιος θα το χρησιμοποιεί."),("Παίρνετε πρόταση","Τι περιλαμβάνει, πόσο χρόνο θέλει και πόσο κοστίζει, γραπτά."),("Το φτιάχνουμε σε κομμάτια","Βλέπετε κάθε κομμάτι να δουλεύει πριν αρχίσουμε το επόμενο."),("Βγαίνει στον αέρα","Σας δίνουμε τους λογαριασμούς και μένουμε για αλλαγές και προβλήματα.")],
  how=("Ο χάρτης της αρχικής μας","Ξεκινάει με τις στάσεις σε τυχαία σειρά. Μετά αλλάζει τη σειρά ξανά και ξανά και κρατάει κάθε αλλαγή που κάνει τη διαδρομή πιο σύντομη. Το RoutePal κάνει το ίδιο με αληθινά ραντεβού, όπου οι άνθρωποι έχουν και ωράρια και οι δρόμοι έχουν κίνηση.","Δοκιμάστε τον χάρτη"),
  contact=dict(h="Πείτε μας τι χρειάζεστε", lead="Γράψτε το όπως θα το λέγατε. Απαντάμε μέσα σε μία εργάσιμη.", phone="Τηλέφωνο", where="Studio", where_v="Πάτρα, Ελλάδα",
    consent='Με την αποστολή συμφωνείτε με την <a href="privacy.html">πολιτική απορρήτου</a>.', who1="Νέο έργο", who2="Συνεργασία", subj1="Νέο αίτημα έργου · PG AI Solutions", subj2="Πρόταση συνεργασίας · PG AI Solutions",
    name="Όνομα", mail="Email", msg="Μήνυμα", ph_msg="Για παράδειγμα: έχω μικρό ξενοδοχείο και θέλω νέο site με κρατήσεις.", send="Αποστολή μηνύματος", start="Ξεκινήστε με ένα από αυτά:",
    chips=[("Ιστοσελίδα","Χρειάζομαι ιστοσελίδα για "),("E-shop","Χρειάζομαι e-shop που να πουλάει "),("AI agent","Θα ήθελα έναν AI agent που να "),("SEO","Θα ήθελα έλεγχο SEO για το site "),("Εφαρμογή","Χρειάζομαι εφαρμογή που να ")],
    t=dict(sending="Αποστολή…", sent="Εστάλη ✓", send="Αποστολή μηνύματος", thanks="Ευχαριστούμε. Θα σας απαντήσουμε σύντομα.", fail="Το μήνυμα δεν στάλθηκε. Δοκιμάστε ξανά ή καλέστε στο +30 697 191 9078.")),
  budget=dict(label="Προϋπολογισμός", opts=["Δεν ξέρω ακόμα","2.000 – 5.000 €","5.000 – 15.000 €","15.000 € +"]),
  privacy="Πολιτική απορρήτου", privacy_href="privacy.html", terms="Όροι χρήσης",
 ),
}

for _L in ("en", "el"):
    _g = guides.T[_L]; T[_L]["guides"] = _g["nav"]; T[_L]["titles"]["guides"] = _g["title"]; T[_L]["descs"]["guides"] = _g["desc"]
    for _k, _d in _g["g"].items(): T[_L][_k] = _d["name"]; T[_L]["titles"][_k] = _d["title"]; T[_L]["descs"][_k] = _d["desc"]

def crumbs(L, p):
    """(όνομα, σελίδα) από την αρχική ως τη σελίδα."""
    out = [(T[L]["crumb"], "index")]
    if p in guides.ORDER: out.append((T[L]["guides"], "guides"))
    return out + [(T[L]["nav"].get(p) or T[L][p], p)]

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
          "hasOfferCatalog":{"@type":"OfferCatalog","name":t["nav"]["services"],"itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":a,"description":b,"url":url(L,"services")+f"#s{i+1}"}} for i,(a,b,*_) in enumerate(t["svc_detail"])]}},
         {"@type":"WebSite","@id":site,"url":BASE+"/","name":"PG AI Solutions","publisher":{"@id":org},"inLanguage":["en","el"]},
         {"@type":"WebPage","@id":page+"#page","url":page,"name":t["titles"][p],"description":t["descs"][p],"inLanguage":t["lang"],"isPartOf":{"@id":site},"about":{"@id":org}}]
    if p != "index":
        g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":url(L,k)} for i,(n,k) in enumerate(crumbs(L,p))]})
    if p in guides.ORDER:
        d = guides.T[L]["g"][p]
        g.append({"@type":"Article","headline":d["h1"],"description":d["desc"],"inLanguage":t["lang"],"datePublished":guides.DATE,"dateModified":guides.DATE,"author":{"@id":org},"publisher":{"@id":org},"mainEntityOfPage":{"@id":page+"#page"},"image":BASE+"/assets/og-image.png"})
    if p == "services":
        for i,(a,b,*_) in enumerate(t["svc_detail"]):
            g.append({"@type":"Service","@id":page+f"#s{i+1}","name":a,"description":b,"serviceType":a,"provider":{"@id":org},"areaServed":{"@type":"Country","name":"Greece" if L=="en" else "Ελλάδα"},"url":page+f"#s{i+1}"})
        g.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in t["faq"]]})
    if p == "work":
        items = []
        for i,pj in enumerate(PROJECTS):
            d = pj[L]; it = {"@type":"CreativeWork","name":d["name"],"description":d["desc"],"genre":d["kind"],"image":f'{BASE}/assets/work/{pj["img"]}.webp',"creator":{"@id":org}}
            if pj["live"]: it["url"] = pj["live"]
            items.append({"@type":"ListItem","position":i+1,"item":it})
        g.append({"@type":"ItemList","name":plain(t["work_intro"][0]),"itemListElement":items})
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
    links = "".join(f'<a href="{fn(k)}"{" aria-current=\"page\"" if k==p else ""}{" class=\"hide-s\"" if k in ("index","studio") else ""}>{n[k]}</a>' for k in PAGES)
    return f'''<header class="hd"><div class="wrap">
<a class="logo" href="./" aria-label="PG AI Solutions">{LOGO}<span><b>PG AI</b> Solutions</span></a>
<nav class="nav" aria-label="Main">{links}<a href="{"./" if p in LEGAL else ""}#contact" class="hide-s">{n["contact"]}</a><button class="theme" type="button" aria-label="{t["theme"]}" title="{t["theme"]}"><span aria-hidden="true"></span></button><a class="lang" href="{other}" hreflang="{t["other"]}" lang="{t["other"]}">{t["other_label"]}</a></nav>
</div></header>
'''

def intro(h, L, p):
    title, lead = h
    cr = crumbs(L, p)
    crumb = f'<nav class="breadcrumb" aria-label="{"Breadcrumb" if L == "en" else "Διαδρομή"}"><ol>' + "".join(f'<li><a href="{url(L, k)}">{n}</a></li>' for n,k in cr[:-1]) + f'<li aria-current="page">{cr[-1][0]}</li></ol></nav>'
    return f'<section class="intro"><div class="map still" aria-hidden="true"><canvas></canvas></div><div class="wrap">{crumb}<h1 class="h1">{title}</h1><p class="lead">{lead}</p></div></section>'

def shot(pre, img, w, h, alt, eager=False):
    return f'<img src="{pre}assets/work/{img}.webp?v={V}" width="{w}" height="{h}" alt="{alt}"{"" if eager else " loading=\"lazy\""} decoding="async">'

def demo_site(L, pre):
    s = T[L]["shot"]
    return f'<figure class="demo d-site"><a href="work.html#mathdecoded">{shot(pre,"mathdecoded",1280,740,s["site"])}</a><figcaption>{s["site"]}</figcaption></figure>'

def demo_agent(L):
    a = T[L]["agent"]
    btns = "".join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}" aria-controls="agent-out">{m}</button>' for i,(m,_,_) in enumerate(a["ex"]))
    data = html.escape(json.dumps([dict(s=s, n=n) for _,s,n in a["ex"]], ensure_ascii=False), quote=True)
    m, st, n = a["ex"][0]
    return f'<div class="demo d-agent" data-ex="{data}"><p class="dl">{a["label"]}</p><div class="msgs">{btns}</div><div class="out" id="agent-out" aria-live="polite"><b>{a["did"]}</b><ol>{"".join(f"<li>{x}</li>" for x in st)}</ol><p class="flag" hidden></p></div></div>'

def demo_seo(L):
    s = T[L]["seo"]; n, w, c = s["v"]
    f = lambda t: t.replace("{name}", n).replace("{what}", w).replace("{where}", c)
    def fld(i, l, v): return f'<label>{l}<input data-k="{i}" value="{v}" maxlength="40" autocomplete="off"></label>'
    return f'<div class="demo d-seo" data-title="{html.escape(s["title"])}" data-desc="{html.escape(s["desc"])}" data-ok="{s["ok"]}" data-long="{s["long"]}"><p class="dl">{s["label"]}</p><div class="sf">{fld("name",s["name"],n)}{fld("what",s["what"],w)}{fld("where",s["where"],c)}</div><div class="serp" aria-label="{s["note"]}"><span class="su">www.example.gr</span><b class="st">{f(s["title"])}</b><span class="sd">{f(s["desc"])}</span></div><p class="flag" aria-live="polite">{s["ok"]}</p></div>'

def demo_app(L, pre):
    s = T[L]["shot"]
    return f'<div class="demo d-app"><figure>{shot(pre,"routepal-before",640,555,s["before"])}<figcaption>{s["before"]}</figcaption></figure><figure>{shot(pre,"routepal-after",640,555,s["after"])}<figcaption>{s["after"]}</figcaption></figure></div>'

def page_index(L, pre):
    t = T[L]; h = t["hero"]
    k = 0; lines = []
    for txt, acc in h["h1"]:
        ws = []
        for w in txt.split():
            ws.append(f'<span class="wd{" g" if acc else ""}" style="--d:{60*k}ms">{w}</span>'); k += 1
        lines.append(" ".join(ws))
    demos = [demo_site(L, pre), demo_agent(L), demo_seo(L), demo_app(L, pre)]
    rows = "".join(f'<article class="offer"><div class="ot"><h3 class="h2">{a}</h3><p>{b}</p><a class="txtlink" href="services.html#s{i+1}">{c} <i aria-hidden="true">→</i></a></div>{demos[i]}</article>' for i,(a,b,c) in enumerate(t["svcs"]))
    return f'''<section class="hero" aria-labelledby="hero-h"><div class="wrap"><h1 class="h1" id="hero-h">{" ".join(lines)}</h1>
<div class="map live" role="group" aria-label="{h["aria"]}"><canvas></canvas><div class="mapbar"><span>{h["hint"]}</span><button type="button" data-again>{h["again"]}</button></div></div>
<div class="hero-sub"><p class="lead">{h["sub"]}</p><div class="hero-act"><a class="btn" href="#contact">{h["cta"]} <i aria-hidden="true">→</i></a><a class="txtlink" href="work.html">{h["link"]}</a></div></div></div></section>
<section class="offers" aria-labelledby="svc-h"><div class="wrap"><h2 class="vh" id="svc-h">{t["svc_head"]}</h2>{rows}</div></section>
{home_samples(L, pre)}'''

def js(x): return html.escape(json.dumps(x, ensure_ascii=False), quote=True)

def dshot(pre, name, w, h, alt=""):
    return f'<img src="{pre}assets/demo/{name}.webp?v={V}" width="{w}" height="{h}" alt="{html.escape(alt)}" loading="lazy" decoding="async">'

def home_samples(L, pre):
    s = samples.T[L]; h, p, a = s["home"]
    items = "".join(f'<li><a href="{"demo/"}{i}.html">{dshot(pre, f"{i}-{L}", 1280, 800)}<span>{s["names"][i][0]}</span></a></li>' for i in samples.IDS)
    return f'<section class="sec alt" aria-labelledby="smp-h"><div class="wrap"><h2 class="h2" id="smp-h">{h}</h2><p class="lead">{p}</p><ul class="hsmp">{items}</ul><a class="txtlink" href="samples.html">{a} <i aria-hidden="true">→</i></a></div></section>\n'

def demo_book(L):
    b = samples.T[L]["book"]
    return f'<div class="demo d-book" data-b="{js(b)}"><div class="bk"><fieldset><legend>{b["service"]}</legend><div class="opts" data-g="service"></div></fieldset><fieldset><legend>{b["day"]}</legend><div class="opts" data-g="day"></div></fieldset><fieldset><legend>{b["time"]}</legend><div class="opts" data-g="time"></div></fieldset><p class="say" role="status"></p><div class="acts"><button class="btn" type="button" data-go>{b["go"]}</button><button class="txtlink" type="button" data-again hidden>{b["again"]}</button></div></div><div class="cal"><p class="dl">{b["yours"]}<b></b></p><ol></ol></div></div>'

def demo_cart(L):
    c = samples.T[L]["cart"]
    return f'<div class="demo d-cart" data-c="{js(c)}" data-lang="{L}"><ul class="lines"></ul><fieldset><legend>{c["how"]}</legend><div class="opts"></div></fieldset><dl class="sum" aria-live="polite"></dl><p class="hint"></p></div>'

def demo_menu(L):
    m = samples.T[L]["menu"]
    return f'<div class="demo d-menu" data-m="{js(m)}" data-lang="{L}"><div class="own"><p class="dl">{m["yours"]}</p><ul></ul></div><div class="see"><p class="dl">{m["sees"]}</p><div class="paper"><b class="h3">{m["title"]}</b><ul aria-live="polite"></ul></div><div class="qr"><a href="demo/menu.html" aria-label="{m["open"]}"><span role="img" aria-label="{m["qr"]}"></span></a><div><p>{m["scan"]}</p><a class="txtlink" href="demo/menu.html">{m["open"]}</a></div></div></div><p class="fnote">{m["note"]}</p></div>'

def page_samples(L, pre):
    s = samples.T[L]; ba = s["ba"]
    cards = "".join(f'''<li id="{i}"><a class="sm" href="demo/{i}.html" tabindex="-1" aria-hidden="true">{dshot(pre, f"{i}-{L}", 1280, 800)}{dshot(pre, f"{i}-{L}-m", 624, 1248)}</a><h2 class="h3">{n}</h2><p>{d}</p><div class="hero-act"><a class="btn line" href="demo/{i}.html" aria-label="{s["open"]}: {n}">{s["open"]}</a><a class="txtlink" href="#contact" data-like="{i}" data-msg="{html.escape(s["msg"].replace("{n}", n), quote=True)}">{s["like"]}</a></div></li>''' for i,(n,d) in s["names"].items())
    side = lambda n, alt: f'<picture><source media="(max-width:560px)" srcset="{pre}assets/demo/{n}-{L}-m.webp?v={V}" width="624" height="1248">{dshot(pre, f"{n}-{L}", 1280, 800, alt)}</picture>'
    cmp_ = f'<figure class="cmp"><div class="cw">{side("plumber", ba["new"])}<div class="was">{side("old", ba["old"])}</div><i aria-hidden="true"></i><input type="range" min="0" max="100" value="50" aria-label="{ba["aria"]}"></div><figcaption><span>{ba["before"]}</span><span>{ba["after"]}</span></figcaption></figure>'
    demos = [("book", demo_book(L)), ("cart", demo_cart(L)), ("menu", demo_menu(L))]
    rows = "".join(f'<article class="offer" id="{k}"><div class="ot"><h3 class="h3">{a}</h3><p>{b}</p></div>{d}</article>' for (k,d),(a,b) in zip(demos, s["rows"]))
    return intro(s["intro"], L, "samples") + f'''<section class="sec"><div class="wrap"><ul class="smp">{cards}</ul></div></section>
<section class="sec alt" id="before-after"><div class="wrap split"><div class="how"><h2 class="h2">{ba["h"]}</h2><p class="lead">{ba["p"]}</p><ul class="plist">{"".join(f"<li>{x}</li>" for x in ba["pts"])}</ul></div>{cmp_}</div></section>
<section class="sec tries" id="try"><div class="wrap"><h2 class="h2">{s["demos_h"]}</h2><p class="lead">{s["demos_p"]}</p>{rows}</div></section>'''

def guide_list(L, skip=None):
    g = guides.T[L]["g"]
    return '<ul class="glist">' + "".join(f'<li><a href="{k}.html">{g[k]["name"]} <i aria-hidden="true">→</i></a></li>' for k in guides.ORDER if k != skip) + "</ul>"

def page_guides(L, pre):
    g = guides.T[L]
    items = "".join(f'<li><h2 class="h3"><a href="{k}.html">{g["g"][k]["name"]}</a></h2><p>{g["g"][k]["lead"]}</p></li>' for k in guides.ORDER)
    return intro(g["intro"], L, "guides") + f'<section class="sec"><div class="wrap"><ul class="gidx">{items}</ul></div></section>'

def page_guide(k):
    def page(L, pre):
        g = guides.T[L]; d = g["g"][k]
        return intro((d["h1"], d["lead"]), L, k) + f'<section class="sec"><div class="wrap split gd"><article class="prose">{guides.body_html(d["body"])}</article><aside><h2 class="h3">{g["more"]}</h2>{guide_list(L, k)}</aside></div></section>'
    return page

def plan_sec(L):
    p = T[L]["plan"]
    radio = lambda n, opts, on: "".join(f'<label><input type="radio" name="{n}" value="{i}"{" checked" if i == on else ""}><span>{o}</span></label>' for i,o in enumerate(opts))
    check = lambda n, opts: "".join(f'<label><input type="checkbox" name="{n}" value="{i}"><span>{o[1]}</span></label>' for i,o in enumerate(opts))
    return f'''<section class="sec alt" id="plan"><div class="wrap split pl"><div class="how"><h2 class="h2">{p["h"]}</h2><p class="lead">{p["p"]}</p></div>
<form class="plan" data-p="{js(p)}" autocomplete="off"><div class="pick"><fieldset><legend>{p["kind"][0]}</legend><div class="opts">{radio("p-kind", [o[1] for o in p["kind"][1]], 0)}</div></fieldset><fieldset><legend>{p["pages"][0]}</legend><div class="opts">{radio("p-pages", p["pages"][1], 1)}</div></fieldset><fieldset><legend>{p["does"][0]}</legend><div class="opts">{check("p-does", p["does"][1])}</div></fieldset><fieldset><legend>{p["have"][0]}</legend><div class="opts">{check("p-have", p["have"][1])}</div></fieldset></div>
<div class="res" aria-live="polite"><h3 class="h3">{p["out"]}</h3><p class="req"></p><h3 class="h3">{p["need"]}</h3><ul class="plist"></ul><div class="acts"><a class="btn" href="#contact" data-use>{p["use"]} <i aria-hidden="true">→</i></a><button class="txtlink" type="button" data-copy>{p["copy"]}</button></div></div></form></div></section>'''

def steps(L):
    return '<ol class="steps">' + "".join(f'<li><h3 class="h3">{a}</h3><p>{b}</p></li>' for a,b in T[L]["steps"]) + "</ol>"

def faq_sec(L):
    t = T[L]
    items = "".join(f'<details class="qa"><summary><h3 class="h3">{q}</h3><i aria-hidden="true"></i></summary><p>{a}</p></details>' for q,a in t["faq"])
    return f'<section class="sec alt" id="faq"><div class="wrap split"><h2 class="h2">{t["faq_head"]}</h2><div class="faq">{items}</div></div></section>'

def page_services(L, pre):
    t = T[L]; out = []; g = guides.T[L]
    see = f'<a class="txtlink more" href="samples.html">{t["see_samples"]}</a>'
    for i,(a,b,lst,cta,msg) in enumerate(t["svc_detail"]):
        li = "".join(f"<li>{x}</li>" for x in lst)
        out.append(f'<article class="svc" id="s{i+1}"><div><h2 class="h2">{a}</h2><p class="lead">{b}</p><a class="btn line" href="#contact" data-msg="{html.escape(msg, quote=True)}">{cta} <i aria-hidden="true">→</i></a>{see if i == 0 else ""}</div><ul class="plist">{li}</ul></article>')
    return intro(t["services_intro"], L, "services") + f'<section><div class="wrap">{"".join(out)}</div></section>' + plan_sec(L) + f'<section class="sec"><div class="wrap split"><h2 class="h2">{g["head"]}</h2>{guide_list(L)}</div></section>' + faq_sec(L)

def page_work(L, pre):
    t = T[L]; out = []
    for pj in PROJECTS:
        d = pj[L]; w, hh = pj["size"]
        li = "".join(f"<li>{x}</li>" for x in d["pts"])
        out.append(f'''<article class="proj p-{pj["id"]}" id="{pj["id"]}"><div class="pshot">{shot(pre, pj["img"], w, hh, d["name"]+": "+d["kind"].lower())}</div>
<div class="pbody"><span class="kind">{d["kind"]}</span><h2 class="h2">{d["name"]}</h2><p class="lead">{d["desc"]}</p><ul class="plist">{li}</ul><p><a class="btn" href="{pj["live"]}" target="_blank" rel="noopener" aria-label="{t["live"]}: {d["name"]}">{t["live"]} <i aria-hidden="true">↗</i></a></p></div></article>''')
    return intro(t["work_intro"], L, "work") + f'<section><div class="wrap">{"".join(out)}</div></section>'

def page_studio(L, pre):
    t = T[L]; hw = t["how"]
    spec = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a,b in t["spec"])
    return intro(t["studio_intro"], L, "studio") + f'<section class="sec"><div class="wrap"><h2 class="h2">{t["proc_head"]}</h2>{steps(L)}<dl class="spec">{spec}</dl></div></section><section class="sec alt"><div class="wrap split"><h2 class="h2">{hw[0]}</h2><div class="how"><p class="lead">{hw[1]}</p><a class="txtlink" href="./">{hw[2]} <i aria-hidden="true">→</i></a></div></div></section>'

def contact(L):
    c = T[L]["contact"]
    tj = html.escape(json.dumps(c["t"], ensure_ascii=False), quote=True)
    chips = "".join(f'<button type="button" data-msg="{html.escape(m, quote=True)}">{l}</button>' for l,m in c["chips"])
    return f'''<section class="contact" id="contact" aria-labelledby="c-h"><div class="wrap">
<div class="cinfo"><h2 class="h1" id="c-h">{c["h"]}</h2><p class="lead">{c["lead"]}</p>
<dl><div><dt>{c["phone"]}</dt><dd><a href="tel:+306971919078">+30 697 191 9078</a></dd></div><div><dt>{c["where"]}</dt><dd>{c["where_v"]}</dd></div></dl></div>
<form class="cf" action="https://formspree.io/f/xyeyvzga" method="POST" data-t="{tj}">
<input type="hidden" name="_subject" value="{c["subj1"]}"><input type="hidden" name="Πηγή" value="PG AI Solutions site">
<input type="hidden" name="_form_started" value="">
<input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
<fieldset class="who"><legend class="hp">{c["who1"]} / {c["who2"]}</legend><label><input type="radio" name="Interest" value="Project" data-subj="{c["subj1"]}" checked><span>{c["who1"]}</span></label><label><input type="radio" name="Interest" value="Collaboration" data-subj="{c["subj2"]}"><span>{c["who2"]}</span></label></fieldset>
<div class="fld"><label for="f-msg">{c["msg"]}</label><textarea id="f-msg" name="Message" placeholder="{c["ph_msg"]}" minlength="10" maxlength="3000" required></textarea></div>
<div class="starters"><span>{c["start"]}</span>{chips}</div>
<div class="f2"><div class="fld"><label for="f-name">{c["name"]}</label><input id="f-name" name="Name" autocomplete="name" maxlength="80" required></div><div class="fld"><label for="f-mail">{c["mail"]}</label><input id="f-mail" type="email" name="Email" autocomplete="email" maxlength="254" required></div></div>
<div class="fld"><label for="f-budget">{T[L]["budget"]["label"]}</label><select id="f-budget" name="Budget">{"".join(f'<option>{o}</option>' for o in T[L]["budget"]["opts"])}</select></div>
<p class="fnote">{c["consent"]}</p>
<button class="btn" type="submit"><span>{c["send"]}</span> <i aria-hidden="true">→</i></button><p class="note" role="status" aria-live="polite"></p>
</form></div></section>
'''

def footer(L, pre, p):
    t = T[L]; n = t["nav"]
    links = "".join(f'<a href="{fn(k)}">{n[k]}</a>' for k in PAGES) + f'<a href="guides.html">{t["guides"]}</a>'
    return f'''<footer class="ft"><div class="wrap"><span>© {TODAY[:4]} PG AI Solutions · {t["contact"]["where_v"]}</span><nav aria-label="Footer">{links}<a href="{t["privacy_href"]}">{t["privacy"]}</a><a href="terms.html">{t["terms"]}</a></nav></div></footer>
<script src="{pre}assets/map.js?v={V}" defer></script>
{f'<script src="{pre}assets/qr.js?v={V}" defer></script>' if p == "samples" else ""}{f'<script src="{pre}assets/demos.js?v={V}" defer></script>' if p in ("samples", "services") else ""}<script src="{pre}assets/site.js?v={V}" defer></script>
</body>
</html>
'''

def page_privacy(L, pre):
    body = open(os.path.join(ROOT, f"scripts/content/privacy.{L}.html"), encoding="utf-8").read()
    h = ("Privacy policy","What this website collects, why, and your rights.") if L=="en" else ("Πολιτική απορρήτου","Τι συλλέγει αυτός ο ιστότοπος, γιατί, και ποια είναι τα δικαιώματά σας.")
    return intro(h, L, "privacy") + f'<section class="sec"><div class="wrap"><article class="prose">{body}</article></div></section>'

def page_terms(L, pre):
    body = open(os.path.join(ROOT, f"scripts/content/terms.{L}.html"), encoding="utf-8").read()
    h = ("Terms of use","The rules for using this website.") if L=="en" else ("Όροι χρήσης","Οι κανόνες χρήσης αυτού του ιστότοπου.")
    return intro(h, L, "terms") + f'<section class="sec"><div class="wrap"><article class="prose">{body}</article></div></section>'

BUILD = dict(index=page_index, services=page_services, samples=page_samples, guides=page_guides, **{k: page_guide(k) for k in guides.ORDER}, work=page_work, studio=page_studio, privacy=page_privacy, terms=page_terms)
for L in ("en", "el"):
    pre = "../" if L == "el" else ""
    for p in PAGES + GUIDES + LEGAL:
        body = head(L, p, pre) + header(L, p, pre) + '<main id="main">\n' + BUILD[p](L, pre) + '\n</main>\n' + (contact(L) if p not in LEGAL else "") + footer(L, pre, p)
        path = os.path.join(ROOT, "el" if L == "el" else "", "index.html" if p == "index" else f"{p}.html")
        open(path, "w", encoding="utf-8").write(body)
        print("wrote", os.path.relpath(path, ROOT))

samples.write_samples(ROOT)

# 404 (served from any path, so every link is absolute)
nf = head("en", "index", BASE + "/").replace(T["en"]["titles"]["index"], "Page not found | PG AI Solutions").replace('content="index,follow,max-image-preview:large"', 'content="noindex"')
nf = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\n?', '', nf)
nf += f'''<main id="main"><section class="intro" style="border:0"><div class="wrap"><h1 class="h1">Page <em>not found.</em></h1><p class="lead">This page does not exist or has moved. Η σελίδα δεν υπάρχει ή έχει μετακινηθεί.</p><div class="hero-act"><a class="btn" href="{BASE}/">Home <i aria-hidden="true">→</i></a><a class="btn line" href="{BASE}/el/" lang="el">Αρχική <i aria-hidden="true">→</i></a></div></div></section></main>
</body>
</html>
'''
open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(nf)
print("wrote 404.html")

# sitemap
urls = []
for p in PAGES + GUIDES + LEGAL:
    for L in ("en","el"):
        loc = url(L,p)
        alt = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{url(l,p)}"/>' for l in ("en","el")) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{url("en",p)}"/>'
        urls.append(f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{TODAY}</lastmod>{alt}\n  </url>")
open(os.path.join(ROOT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
print("wrote sitemap.xml")

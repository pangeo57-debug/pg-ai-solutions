#!/usr/bin/env python3
"""Χτίζει τις σελίδες του site (EN στη ρίζα, EL στο /el/) από ένα κοινό template.
Χρήση: python3 scripts/build.py   — αλλάζεις κείμενα εδώ, όχι στα .html."""
import json, os, html, re, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://pangeo57-debug.github.io/pg-ai-solutions"
V = "32"
GA4_ID = os.environ.get("PG_GA4_ID") or os.environ.get("GA4_MEASUREMENT_ID") or ""
TURNSTILE_SITE_KEY = os.environ.get("PG_TURNSTILE_SITE_KEY") or ""
TODAY = datetime.date.today().isoformat()
LOGO = open(os.path.join(ROOT, "logo/pg-mark.svg"), encoding="utf-8").read().replace(' role="img" aria-label="PG"', ' aria-hidden="true"').replace('id="pgr"', 'id="pgr-h"').replace("url(#pgr)", "url(#pgr-h)")
# intrinsic sizes of the pictures in assets/work
SIZES = dict(sites=(1600,1120), apps=(1600,1120), cash=(1600,1600), oraroute=(2200,1210), studio=(2400,900))

PAGES = ["index", "services", "work", "studio"]
ORA = "https://routepal-app.gmjvbyb6wp-e72.workers.dev/"

# a heading is always (name, what it does): the name in full ink, the rest quieter
PROJECTS = [
 dict(id="oraroute", img="oraroute-{L}", live=dict(en=ORA, el=ORA + "el/"),
  en=dict(kind="Appointment and route planning", name="Oraroute", line="Your week of visits, with less driving.",
   desc="For people who visit clients all week. You enter clients and hours, and it picks the days, the order and the roads.", open="Open Oraroute", alt="A phone with the Oraroute app stands in a small city at night, with a lit route through its streets"),
  el=dict(kind="Ραντεβού και διαδρομές", name="Oraroute", line="Η εβδομάδα σας, με λιγότερη οδήγηση.",
   desc="Για όσους γυρίζουν σε πελάτες όλη μέρα. Βάζετε πελάτες και ώρες, και βγάζει τις μέρες, τη σειρά και τον δρόμο.", open="Ανοίξτε το Oraroute", alt="Ένα κινητό με την εφαρμογή Oraroute όρθιο σε μια μικρή νυχτερινή πόλη, με μια φωτεινή διαδρομή στους δρόμους της")),
 dict(id="mathdecoded", img="sites", live=dict(en="https://pangeo57-debug.github.io/mathdecoded/", el="https://pangeo57-debug.github.io/mathdecoded/"),
  en=dict(kind="Website with exercises", name="MathDecoded", line="A maths tutor’s site you can practise on.",
   desc="Lessons for the SAT and the Greek national exams. Students book a first call and solve exercises on the site.", open="Open MathDecoded", alt="The MathDecoded website on a laptop and on a phone"),
  el=dict(kind="Ιστοσελίδα με ασκήσεις", name="MathDecoded", line="Site για μαθηματικά, με ασκήσεις μέσα.",
   desc="Ιδιαίτερα για SAT και Πανελλήνιες. Οι μαθητές κλείνουν γνωριμία και λύνουν ασκήσεις στο site.", open="Ανοίξτε το MathDecoded", alt="Η ιστοσελίδα MathDecoded σε υπολογιστή και σε κινητό")),
 dict(id="cashflow", img="cash", live=dict(en="https://pangeo57-debug.github.io/cash-flow/", el="https://pangeo57-debug.github.io/cash-flow/"),
  en=dict(kind="Income and expenses", name="Cash Flow", line="What came in, what is owed.",
   desc="For freelancers paid by the appointment. It works without internet and the data stays on the phone.", open="Open Cash Flow", alt="The Cash Flow app on a phone, with the day’s income and appointments"),
  el=dict(kind="Έσοδα και έξοδα", name="Cash Flow", line="Τι μπήκε, τι σας χρωστάνε.",
   desc="Για όσους πληρώνονται με το ραντεβού. Δουλεύει χωρίς internet και τα δεδομένα μένουν στο κινητό.", open="Ανοίξτε το Cash Flow", alt="Η εφαρμογή Cash Flow σε κινητό, με τα έσοδα και τα ραντεβού της ημέρας")),
]

T = {
 "en": dict(
  lang="en", locale="en_GB", theme="Switch between night and day colours", other="el", other_label="ΕΛ", menu="Menu", close="Close",
  nav=dict(index="Home", services="Services", work="Work", studio="Studio", contact="Contact"),
  titles=dict(index="Websites, AI Agents & SEO in Patras | PG AI Solutions", services="Web Design, AI Agents, SEO & Apps | PG AI Solutions", work="Our Work: Websites & Apps | PG AI Solutions", studio="Web Studio in Patras, Greece | PG AI Solutions", privacy="Privacy Policy | PG AI Solutions", terms="Terms of Use | PG AI Solutions"),
  descs=dict(index="Websites, AI agents, SEO and apps for small businesses in Patras and across Greece. Tell us what you need and we reply within one working day.", services="Websites and e-shops, AI agents for messages and bookings, SEO and custom apps, from one studio in Patras. You get a written proposal first.", work="What PG AI Solutions has built: Oraroute for appointments and routes, Cash Flow for income and expenses, and the MathDecoded tutoring site.", studio="PG AI Solutions is a small studio in Patras, Greece. See how we work, from the first call to the finished website, AI agent or app.", privacy="How the PG AI Solutions website handles personal data: what we collect, why, who receives it, how long we keep it and your rights.", terms="Terms of use for the PG AI Solutions website in Patras: content, accuracy of information, links to other sites and governing law."),
  crumb="Home", skip="Skip to content",
  og_alt="PG AI Solutions: websites, AI agents, SEO and apps from Patras, Greece",
  hero=dict(h1="Websites, AI agents and SEO in Patras", sub="For small businesses that want people to find them on Google and on their phone.", cta="Tell us what you need", link="See our work",
   hint="Tap the city to add a stop.", again="New stops", aria="Interactive map with streets and stops. A program finds the shortest route through all the stops."),
  svc_head="What we do",
  svcs=[
   ("Websites & e-shops","Fast, in Greek and English. And they are yours."),
   ("AI agents","They answer, book appointments and pass the hard ones to you."),
   ("SEO","So people find you when they search for what you sell."),
   ("Apps","For routes, bookings and the work you now do on paper.")],
  more=["What is included","What an agent does","What SEO includes","What an app can do"],
  see=("See MathDecoded","See our work"),
  agent=dict(label="Example. Choose a message:", did="What the agent does", ex=[
   ("A table for 4 tomorrow at 9?",["A booking for 4 people, at 21:00","Checks that a table is free","Books it and replies"],""),
   ("Can I move Thursday to Friday?",["Finds the appointment on Thursday","Offers times on Friday","Moves it once the customer chooses"],""),
   ("It arrived broken. I want a refund.",["A complaint about money: it stops","Says that a person will reply","Sends you the message and the order"],"This one goes to you")]),
  seo=dict(label="Try it with your business:", name="Your name", what="What you do", where="Area", v=("Kyma","Fish taverna","Patras"), title="{what} in {where} | {name}", desc="{name}, {what} in {where}. Opening hours, photos and phone number.", ok="The title fits on Google.", long="Too long: Google will probably cut it.", note="How a result could look on Google"),
  apps_alt="The Oraroute and Cash Flow apps on two phones",
  services_intro=("Websites, AI agents, SEO and apps.","Start with one."),
  services_lead="Every job begins with a written proposal: what is included, when it is ready and what it costs.",
  svc_detail=[
   ("Websites & e-shops","Designed for your business and made for the phone first.",["Set up for Google from day one","Bookings, card payments or a QR menu","New, or a better version of the site you have","Hosting, updates and backups if you want them"],"Ask for a website"),
   ("AI agents","They take repeated work off your hands, inside limits you set.",["Answer customers where they already write to you","Book, move and cancel appointments","Pass anything unclear to you","You can read every conversation"],"Ask for an AI agent"),
   ("SEO","Technical and local, so customers find you on Google.",["A check of your site and the fixes it needs","Titles and descriptions people click","Your Google Business Profile","A monthly report in plain words"],"Ask for an SEO check"),
   ("Apps","For work that no ready-made program fits.",["Routes and weekly schedules","Bookings and customer lists","Pages that show the day’s numbers","Works on phone and computer"],"Ask for an app")],
  faq_head=("Questions we get.",""),
  faq=[("How much does it cost?","It depends on the pages, the languages and what it has to do, such as bookings or payments. After a first call you get a written proposal with the price and the time."),
       ("What do I need to have ready?","Phone, address, opening hours, your services and ten to fifteen photos. Photos from your phone are enough."),
       ("Who owns the site, the domain and the data?","You do. The accounts are in your name."),
       ("How long until SEO shows results?","Technical fixes can help within weeks. Steady rankings usually take three to six months."),
       ("Can an AI agent make mistakes?","Yes. It works inside limits you set and gives you the unclear cases. We test it on your own messages before customers see it."),
       ("Where does my customers’ data go?","The messages go to an AI provider, which writes the reply. Before we start, we tell you in writing what is sent and agree the terms with you.")],
  work_intro=("Three products we built.","Open them and try them."),
  studio_intro=("First we understand the job.","Then we build."),
  studio_lead="We are a small studio in Patras. We take on a few projects at a time, in Greek and English, here or remotely.",
  proc_head="How a project goes",
  steps=[("We talk","You tell us what you want and who will use it."),("You get a proposal","What is included, how long it takes and what it costs, in writing."),("We build it in parts","You see each part working before we start the next."),("It goes live","The accounts are yours. We stay for changes and problems.")],
  contact=dict(h=("Tell us what you need.","We reply within one working day."), phone="or call", where_v="Patras, Greece",
    say=["I want"," for ","My name is "," and my email is ","."], want="What you want", wants=["a website","an online shop","an AI agent","SEO","an app","a partnership"],
    biz="Your business", ph_biz="a small hotel", name="Your name", ph_name="your name", mail="Your email", ph_mail="your email",
    more="Add details", msg="Details", ph_msg="What it should do, which site you have now, when you need it.",
    consent='By sending this you agree to our <a href="privacy.html">privacy policy</a>.', subj1="New project inquiry · PG AI Solutions", subj2="Collaboration inquiry · PG AI Solutions",
    t=dict(sending="Sending…", sent="Sent", send="Send", thanks="Thank you. We will reply to you soon.", fail="The message could not be sent. Please try again or call +30 697 191 9078.")),
  budget=dict(label="Budget", opts=["Not sure yet","€2,000 – €5,000","€5,000 – €15,000","€15,000+"]),
  privacy="Privacy policy", privacy_href="privacy.html", terms="Terms of use",
 ),
 "el": dict(
  lang="el", locale="el_GR", theme="Αλλαγή σε χρώματα νύχτας ή μέρας", other="en", other_label="EN", menu="Μενού", close="Κλείσιμο",
  nav=dict(index="Αρχική", services="Υπηρεσίες", work="Έργα", studio="Studio", contact="Επικοινωνία"),
  titles=dict(index="Κατασκευή Ιστοσελίδων, SEO & AI Πάτρα | PG AI Solutions", services="Ιστοσελίδες, AI Agents, SEO & Εφαρμογές | PG AI Solutions", work="Έργα: Εφαρμογές & Ιστοσελίδες | PG AI Solutions", studio="Studio Ιστοσελίδων στην Πάτρα | PG AI Solutions", privacy="Πολιτική Απορρήτου | PG AI Solutions", terms="Όροι Χρήσης | PG AI Solutions"),
  descs=dict(index="Κατασκευή ιστοσελίδων, AI agents, SEO και εφαρμογές για μικρές επιχειρήσεις στην Πάτρα και σε όλη την Ελλάδα. Απαντάμε σε μία εργάσιμη.", services="Κατασκευή ιστοσελίδων και e-shop, AI agents για μηνύματα και ραντεβού, SEO και εφαρμογές από ένα studio στην Πάτρα. Πρώτα γραπτή πρόταση.", work="Τι έχει φτιάξει η PG AI Solutions: το Oraroute για ραντεβού και διαδρομές, το Cash Flow για έσοδα και έξοδα και το site του MathDecoded.", studio="Η PG AI Solutions είναι μικρό studio στην Πάτρα. Δείτε πώς δουλεύουμε, από την πρώτη κουβέντα μέχρι την έτοιμη ιστοσελίδα ή εφαρμογή.", privacy="Πώς ο ιστότοπος της PG AI Solutions διαχειρίζεται προσωπικά δεδομένα: τι συλλέγουμε, γιατί, ποιος τα λαμβάνει, για πόσο και τα δικαιώματά σας.", terms="Όροι χρήσης του ιστότοπου της PG AI Solutions στην Πάτρα: περιεχόμενο, ακρίβεια πληροφοριών, σύνδεσμοι προς άλλα site και εφαρμοστέο δίκαιο."),
  crumb="Αρχική", skip="Μετάβαση στο περιεχόμενο",
  og_alt="PG AI Solutions: ιστοσελίδες, AI agents, SEO και εφαρμογές από την Πάτρα",
  hero=dict(h1="Ιστοσελίδες, AI agents και SEO στην Πάτρα", sub="Για μικρές επιχειρήσεις που θέλουν να τις βρίσκει ο κόσμος στο Google και στο κινητό.", cta="Πείτε μας τι χρειάζεστε", link="Δείτε τα έργα μας",
   hint="Πατήστε στην πόλη για να βάλετε στάση.", again="Νέες στάσεις", aria="Διαδραστικός χάρτης με δρόμους και στάσεις. Ένα πρόγραμμα βρίσκει τη συντομότερη διαδρομή για όλες τις στάσεις."),
  svc_head="Τι κάνουμε",
  svcs=[
   ("Ιστοσελίδες & e-shop","Γρήγορες, στα ελληνικά και στα αγγλικά. Και είναι δικές σας."),
   ("AI agents","Απαντούν, κλείνουν ραντεβού και δίνουν τα δύσκολα σε εσάς."),
   ("SEO","Για να σας βρίσκουν όσοι ψάχνουν αυτό που πουλάτε."),
   ("Εφαρμογές","Για δρομολόγια, κρατήσεις και ό,τι κάνετε τώρα στο χαρτί.")],
  more=["Τι περιλαμβάνει","Τι κάνει ένας agent","Τι έχει μέσα το SEO","Τι μπορεί να κάνει"],
  see=("Δείτε το MathDecoded","Δείτε τα έργα"),
  agent=dict(label="Παράδειγμα. Διαλέξτε μήνυμα:", did="Τι κάνει ο agent", ex=[
   ("Έχετε τραπέζι για 4 αύριο στις 9;",["Κράτηση για 4 άτομα, στις 21:00","Ελέγχει αν υπάρχει τραπέζι","Το κλείνει και απαντάει"],""),
   ("Γίνεται Παρασκευή αντί Πέμπτη;",["Βρίσκει το ραντεβού της Πέμπτης","Προτείνει ώρες για την Παρασκευή","Το αλλάζει όταν διαλέξει ο πελάτης"],""),
   ("Σπασμένο. Θέλω τα λεφτά μου.",["Παράπονο για χρήματα: σταματάει","Λέει ότι θα απαντήσει άνθρωπος","Σας στέλνει μήνυμα και παραγγελία"],"Αυτό έρχεται σε εσάς")]),
  seo=dict(label="Δοκιμάστε το με τη δική σας επιχείρηση:", name="Το όνομά σας", what="Τι κάνετε", where="Περιοχή", v=("Το Κύμα","Ψαροταβέρνα","Πάτρα"), title="{what} {where} | {name}", desc="{name}: {what}, {where}. Ωράριο, φωτογραφίες και τηλέφωνο.", ok="Ο τίτλος χωράει στο Google.", long="Μεγάλος: το Google μάλλον θα τον κόψει.", note="Πώς μπορεί να φαίνεται ένα αποτέλεσμα στο Google"),
  apps_alt="Οι εφαρμογές Oraroute και Cash Flow σε δύο κινητά",
  services_intro=("Ιστοσελίδες, AI agents, SEO και εφαρμογές.","Ξεκινάτε με ένα."),
  services_lead="Κάθε δουλειά αρχίζει με γραπτή πρόταση: τι περιλαμβάνει, πότε θα είναι έτοιμη και πόσο κοστίζει.",
  svc_detail=[
   ("Ιστοσελίδες & e-shop","Σχεδιασμένες για τη δική σας επιχείρηση και φτιαγμένες πρώτα για το κινητό.",["Έτοιμες για το Google από την πρώτη μέρα","Κρατήσεις, πληρωμές με κάρτα ή μενού με QR","Από την αρχή, ή ανανέωση του site που έχετε","Φιλοξενία, ενημερώσεις και αντίγραφα, αν τα θέλετε"],"Ζητήστε ιστοσελίδα"),
   ("AI agents","Αναλαμβάνουν τη δουλειά που επαναλαμβάνεται, μέσα στα όρια που βάζετε εσείς.",["Απαντούν στους πελάτες εκεί που σας γράφουν ήδη","Κλείνουν, αλλάζουν και ακυρώνουν ραντεβού","Δίνουν σε εσάς ό,τι δεν είναι ξεκάθαρο","Διαβάζετε κάθε συνομιλία όποτε θέλετε"],"Ζητήστε AI agent"),
   ("SEO","Τεχνικό και τοπικό, για να σας βρίσκουν οι πελάτες στο Google.",["Έλεγχος του site σας και οι διορθώσεις που χρειάζεται","Τίτλοι και περιγραφές που φέρνουν κλικ","Το προφίλ σας στο Google Business","Μηνιαία αναφορά με απλά λόγια"],"Ζητήστε έλεγχο SEO"),
   ("Εφαρμογές","Για δουλειές που δεν τις καλύπτει κανένα έτοιμο πρόγραμμα.",["Δρομολόγια και εβδομαδιαίο πρόγραμμα","Κρατήσεις και πελατολόγιο","Σελίδες που δείχνουν τα νούμερα της ημέρας","Δουλεύουν σε κινητό και υπολογιστή"],"Ζητήστε εφαρμογή")],
  faq_head=("Τι μας ρωτάνε.",""),
  faq=[("Πόσο κοστίζει;","Εξαρτάται από τις σελίδες, τις γλώσσες και το τι πρέπει να κάνει, όπως κρατήσεις ή πληρωμές. Μετά την πρώτη κουβέντα παίρνετε γραπτή πρόταση με την τιμή και τον χρόνο."),
       ("Τι πρέπει να έχω έτοιμο;","Τηλέφωνο, διεύθυνση, ωράριο, τις υπηρεσίες σας και δέκα με δεκαπέντε φωτογραφίες. Από το κινητό φτάνουν."),
       ("Σε ποιον ανήκουν το site, το domain και τα δεδομένα;","Σε εσάς. Οι λογαριασμοί είναι στο όνομά σας."),
       ("Σε πόσο καιρό φαίνεται το SEO;","Οι τεχνικές διορθώσεις μπορεί να βοηθήσουν σε λίγες εβδομάδες. Για σταθερές θέσεις θέλει συνήθως τρεις με έξι μήνες."),
       ("Μπορεί ένας AI agent να κάνει λάθη;","Ναι. Γι’ αυτό δουλεύει μέσα σε όρια που βάζετε εσείς και σας δίνει όσα δεν είναι ξεκάθαρα. Τον δοκιμάζουμε στα δικά σας μηνύματα πριν τον δουν οι πελάτες."),
       ("Πού πηγαίνουν τα δεδομένα των πελατών μου;","Τα μηνύματα πηγαίνουν σε έναν πάροχο AI, που γράφει την απάντηση. Πριν ξεκινήσουμε, σας λέμε γραπτά τι στέλνεται και συμφωνούμε τους όρους.")],
  work_intro=("Τρία προϊόντα που φτιάξαμε.","Ανοίξτε τα και δοκιμάστε τα."),
  studio_intro=("Πρώτα καταλαβαίνουμε τη δουλειά.","Μετά φτιάχνουμε."),
  studio_lead="Είμαστε ένα μικρό studio στην Πάτρα. Παίρνουμε λίγα έργα κάθε φορά, στα ελληνικά και στα αγγλικά, εδώ ή από απόσταση.",
  proc_head="Πώς πάει ένα έργο",
  steps=[("Μιλάμε","Μας λέτε τι θέλετε και ποιος θα το χρησιμοποιεί."),("Παίρνετε πρόταση","Τι περιλαμβάνει, πόσο χρόνο θέλει και πόσο κοστίζει, γραπτά."),("Το φτιάχνουμε σε κομμάτια","Βλέπετε κάθε κομμάτι να δουλεύει πριν αρχίσουμε το επόμενο."),("Βγαίνει στον αέρα","Οι λογαριασμοί είναι δικοί σας. Μένουμε για αλλαγές και προβλήματα.")],
  contact=dict(h=("Πείτε μας τι χρειάζεστε.","Απαντάμε μέσα σε μία εργάσιμη."), phone="ή καλέστε", where_v="Πάτρα, Ελλάδα",
    say=["Θέλω"," για ","Με λένε "," και το email μου είναι ","."], want="Τι θέλετε", wants=["ιστοσελίδα","e-shop","AI agent","SEO","εφαρμογή","συνεργασία"],
    biz="Η επιχείρησή σας", ph_biz="ένα μικρό ξενοδοχείο", name="Το όνομά σας", ph_name="το όνομά σας", mail="Το email σας", ph_mail="το email σας",
    more="Προσθέστε λεπτομέρειες", msg="Λεπτομέρειες", ph_msg="Τι πρέπει να κάνει, ποιο site έχετε τώρα, πότε το χρειάζεστε.",
    consent='Με την αποστολή συμφωνείτε με την <a href="privacy.html">πολιτική απορρήτου</a>.', subj1="Νέο αίτημα έργου · PG AI Solutions", subj2="Πρόταση συνεργασίας · PG AI Solutions",
    t=dict(sending="Αποστολή…", sent="Εστάλη", send="Αποστολή", thanks="Ευχαριστούμε. Θα σας απαντήσουμε σύντομα.", fail="Το μήνυμα δεν στάλθηκε. Δοκιμάστε ξανά ή καλέστε στο +30 697 191 9078.")),
  budget=dict(label="Προϋπολογισμός", opts=["Δεν ξέρω ακόμα","2.000 – 5.000 €","5.000 – 15.000 €","15.000 € +"]),
  privacy="Πολιτική απορρήτου", privacy_href="privacy.html", terms="Όροι χρήσης",
 ),
}

def fn(p): return "./" if p == "index" else f"{p}.html"
def url(lang, p):
    pre = BASE + ("/el/" if lang == "el" else "/")
    return pre if p == "index" else pre + f"{p}.html"

def schema(L, p):
    """One JSON-LD graph per page: the business, the site, the page, breadcrumbs, and page-specific items."""
    t = T[L]; org = BASE + "/#org"; site = BASE + "/#site"; page = url(L, p)
    g = [{"@type":"ProfessionalService","@id":org,"name":"PG AI Solutions","url":BASE+"/","logo":BASE+"/assets/logo-512.png","image":BASE+"/assets/og-image.jpg",
          "description":T[L]["descs"]["index"],"telephone":"+306971919078",
          "address":{"@type":"PostalAddress","addressLocality":"Patras" if L=="en" else "Πάτρα","addressRegion":"Achaea" if L=="en" else "Αχαΐα","addressCountry":"GR"},
          "areaServed":[{"@type":"City","name":"Patras" if L=="en" else "Πάτρα"},{"@type":"Country","name":"Greece" if L=="en" else "Ελλάδα"}],
          "knowsLanguage":["el","en"],
          "contactPoint":{"@type":"ContactPoint","contactType":"sales","telephone":"+306971919078","availableLanguage":["Greek","English"]},
          "hasOfferCatalog":{"@type":"OfferCatalog","name":t["nav"]["services"],"itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":a,"description":b,"url":url(L,"services")+f"#s{i+1}"}} for i,(a,b,*_) in enumerate(t["svc_detail"])]}},
         {"@type":"WebSite","@id":site,"url":BASE+"/","name":"PG AI Solutions","publisher":{"@id":org},"inLanguage":["en","el"]},
         {"@type":"WebPage","@id":page+"#page","url":page,"name":t["titles"][p],"description":t["descs"][p],"inLanguage":t["lang"],"isPartOf":{"@id":site},"about":{"@id":org}}]
    if p != "index":
        g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":t["crumb"],"item":url(L,"index")},{"@type":"ListItem","position":2,"name":t["nav"].get(p) or t[p],"item":page}]})
    if p == "services":
        for i,(a,b,*_) in enumerate(t["svc_detail"]):
            g.append({"@type":"Service","@id":page+f"#s{i+1}","name":a,"description":b,"serviceType":a,"provider":{"@id":org},"areaServed":{"@type":"Country","name":"Greece" if L=="en" else "Ελλάδα"},"url":page+f"#s{i+1}"})
        g.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in t["faq"]]})
    if p == "work":
        items = []
        for i,pj in enumerate(PROJECTS):
            d = pj[L]; it = {"@type":"CreativeWork","name":d["name"],"description":d["desc"],"genre":d["kind"],"image":f'{BASE}/assets/work/{pj["img"]}.webp',"creator":{"@id":org}}
            if pj["live"]: it["url"] = d.get("live", pj["live"])
            items.append({"@type":"ListItem","position":i+1,"item":it})
        g.append({"@type":"ItemList","name":t["work_intro"][0].rstrip("."),"itemListElement":items})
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
<meta name="theme-color" content="#06080F">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url(L,p)}">
{alts}<meta property="og:type" content="website">
<meta property="og:site_name" content="PG AI Solutions">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url(L,p)}">
<meta property="og:image" content="{BASE}/assets/og-image.jpg?v={V}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{t["og_alt"]}">
<meta property="og:locale" content="{t["locale"]}">
<meta property="og:locale:alternate" content="{T[other]["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/assets/og-image.jpg?v={V}">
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
    links = "".join(f'<a href="{fn(k)}"{" aria-current=\"page\"" if k==p else ""}{" class=\"only-s\"" if k=="index" else ""}>{n[k]}</a>' for k in PAGES)
    home = "./" if p in ("privacy", "terms") else ""
    return f'''<header class="hd"><div class="bar">
<a class="logo" href="./" aria-label="PG AI Solutions">{LOGO}<span><b>PG AI</b> Solutions</span></a>
<nav class="nav" id="menu" popover aria-label="Main">{links}<span class="set"><button class="theme" type="button" aria-label="{t["theme"]}" title="{t["theme"]}"><span aria-hidden="true"></span></button><a class="lang" href="{other}" hreflang="{t["other"]}" lang="{t["other"]}">{t["other_label"]}</a></span><button class="shut" type="button" popovertarget="menu" popovertargetaction="hide">{t["close"]}</button></nav>
<a class="btn small" href="{home}#contact">{n["contact"]}</a><button class="mbtn" type="button" popovertarget="menu">{t["menu"]}</button>
</div></header>
'''

def two(tag, h, cls):
    """name in full ink, what it does in a quieter tone"""
    return f'<{tag} class="{cls}">{h[0]}' + (f' <span>{h[1]}</span>' if h[1] else "") + f'</{tag}>'

def intro(h, L, p, lead=""):
    return f'<section class="intro"><div class="wrap">{two("h1", h, "h1")}{f"<p class=\"lead\">{lead}</p>" if lead else ""}</div></section>'

def pic(pre, img, alt, sizes, eager=False):
    """transparent product picture in two widths"""
    w, h = SIZES[img.replace("-en", "").replace("-el", "")]
    load = ' fetchpriority="high"' if eager else ' loading="lazy"'
    return f'<img class="prod" src="{pre}assets/work/{img}-800.webp?v={V}" srcset="{pre}assets/work/{img}-800.webp?v={V} 800w, {pre}assets/work/{img}-1600.webp?v={V} 1600w" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"{load} decoding="async">'

def demo_agent(L):
    a = T[L]["agent"]
    btns = "".join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}" aria-controls="agent-out">{m}</button>' for i,(m,_,_) in enumerate(a["ex"]))
    data = html.escape(json.dumps([dict(s=s, n=n) for _,s,n in a["ex"]], ensure_ascii=False), quote=True)
    st = a["ex"][0][1]
    return f'<div class="demo d-agent" data-ex="{data}"><p class="dl">{a["label"]}</p><div class="msgs">{btns}</div><div class="out" id="agent-out" aria-live="polite"><b class="vh">{a["did"]}</b><ol>{"".join(f"<li>{x}</li>" for x in st)}</ol><p class="flag" hidden></p></div></div>'

def demo_seo(L):
    s = T[L]["seo"]; n, w, c = s["v"]
    f = lambda t: t.replace("{name}", n).replace("{what}", w).replace("{where}", c)
    def fld(k, l, v): return f'<label><span>{l}</span><input data-k="{k}" value="{v}" maxlength="40" autocomplete="off"></label>'
    return f'<div class="demo d-seo" data-title="{html.escape(s["title"])}" data-desc="{html.escape(s["desc"])}" data-ok="{s["ok"]}" data-long="{s["long"]}"><p class="dl">{s["label"]}</p><div class="sf">{fld("what",s["what"],w)}{fld("where",s["where"],c)}{fld("name",s["name"],n)}</div><div class="serp" role="group" aria-label="{s["note"]}"><span class="su">www.example.gr</span><b class="st">{f(s["title"])}</b><span class="sd">{f(s["desc"])}</span></div><p class="flag" aria-live="polite">{s["ok"]}</p></div>'

def panes(L, pre, sizes):
    """what each of the four services looks like, in the order of svcs"""
    return [pic(pre, "sites", PROJECTS[1][L]["alt"], sizes[0]), demo_agent(L), demo_seo(L), pic(pre, f"apps-{L}", T[L]["apps_alt"], sizes[1])]

TONE = ["sky", "night", "night", "pink"]

def page_index(L, pre):
    t = T[L]; h = t["hero"]
    h1 = " ".join(f'<span class="wd" style="--d:{60*k}ms">{w}</span>' for k, w in enumerate(h["h1"].replace("AI agents", "AI\u00a0agents").split(" ")))
    P = panes(L, pre, ("(max-width:900px) 94vw, 56vw", "(max-width:900px) 94vw, 56vw")); rows = []
    for i, s in enumerate(t["svcs"]):
        extra = {0: f'<a class="go" href="work.html#mathdecoded">{t["see"][0]}</a>', 3: f'<a class="go" href="work.html">{t["see"][1]}</a>'}.get(i, "")
        rows.append(f'<article class="tile {TONE[i]} t{i+1}"><div class="th">{two("h3", s, "h2")}<p class="acts"><a class="go" href="services.html#s{i+1}">{t["more"][i]}</a>{extra}</p></div>{P[i]}</article>')
    return f'''<section class="hero" aria-labelledby="hero-h"><div class="map live" role="group" aria-label="{h["aria"]}"><div class="stage"><div class="city"></div><canvas data-film="{pre}assets/city/film-"></canvas><div class="city top"></div><canvas></canvas></div><noscript><style>.city{{opacity:1!important}}</style></noscript><div class="mapbar"><span>{h["hint"]}</span><button type="button" data-again>{h["again"]}</button></div></div>
<div class="wrap"><h1 class="h1" id="hero-h">{h1}</h1><p class="lead">{h["sub"]}</p><div class="acts"><a class="btn" href="#contact">{h["cta"]}</a><a class="btn line" href="work.html">{h["link"]}</a></div></div></section>
<section aria-labelledby="svc-h"><h2 class="vh" id="svc-h">{t["svc_head"]}</h2><div class="tiles">{"".join(rows)}</div></section>
'''

def faq_sec(L):
    t = T[L]
    items = "".join(f'<details class="qa"><summary><h3 class="h3">{q}</h3><i aria-hidden="true"></i></summary><p>{a}</p></details>' for q,a in t["faq"])
    return f'<section class="sec" id="faq"><div class="wrap">{two("h2", t["faq_head"], "h2")}<div class="faq">{items}</div></div></section>'

def page_services(L, pre):
    t = T[L]; out = []; P = panes(L, pre, ("(max-width:900px) 94vw, 50vw",)*2)
    for i,(a,b,lst,cta) in enumerate(t["svc_detail"]):
        li = "".join(f"<li>{x}</li>" for x in lst)
        out.append(f'<details class="svc" name="svc" id="s{i+1}"{" open" if i==0 else ""}><summary><h2 class="h2">{a}</h2></summary><div class="sin"><p class="lead">{b}</p><ul class="plist">{li}</ul><a class="btn" href="#contact" data-want="{[0,2,3,4][i]}">{cta}</a></div><div class="pane {TONE[i]}">{P[i]}</div></details>')
    return intro(t["services_intro"], L, "services", t["services_lead"]) + f'<section class="picker">{"".join(out)}</section>' + faq_sec(L)

def page_work(L, pre):
    t = T[L]; out = []
    for pj, tone in zip(PROJECTS, ("ora", "sky", "pink")):
        d = pj[L]; img = pj["img"].replace("{L}", L)
        if tone == "ora":
            w, hh = SIZES["oraroute"]
            media = f'<picture><source media="(max-width:900px)" srcset="{pre}assets/work/{img}-p.webp?v={V}"><img class="bg" src="{pre}assets/work/{img}-d.webp?v={V}" width="{w}" height="{hh}" alt="{d["alt"]}" fetchpriority="high" decoding="async"></picture>'
        else:
            media = pic(pre, img, d["alt"], "(max-width:900px) 94vw, 56vw")
        out.append(f'''<article class="tile {tone} w-{pj["id"]}" id="{pj["id"]}">{media}<div class="th">{two("h2", (d["name"] + ".", d["line"]), "h2")}<p class="say">{d["desc"]}</p><p class="acts"><a class="btn" href="{pj["live"][L]}" target="_blank" rel="noopener">{d["open"]}</a></p></div></article>''')
    return intro(t["work_intro"], L, "work") + f'<section class="tiles">{"".join(out)}</section>'

def page_studio(L, pre):
    t = T[L]; w, h = SIZES["studio"]
    st = "".join(f'<li><h3 class="h3">{a}</h3><p>{b}</p></li>' for a,b in t["steps"])
    return intro(t["studio_intro"], L, "studio", t["studio_lead"]) + f'<section class="way" aria-labelledby="way-h"><h2 class="vh" id="way-h">{t["proc_head"]}</h2><img src="{pre}assets/work/studio.webp?v={V}" width="{w}" height="{h}" alt="" fetchpriority="high" decoding="async"><ol class="steps">{st}</ol></section>'

def contact(L):
    c = T[L]["contact"]; b = T[L]["budget"]; s = c["say"]
    tj = html.escape(json.dumps(c["t"], ensure_ascii=False), quote=True)
    opts = "".join(f'<option{" data-subj=\"1\"" if i==len(c["wants"])-1 else ""}>{w}</option>' for i, w in enumerate(c["wants"]))
    def gap(name, label, ph, attrs): return f'<input name="{name}" aria-label="{label}" placeholder="{ph}" size="{len(ph)}" {attrs} required>'
    return f'''<section class="contact" id="contact" aria-labelledby="c-h"><div class="wrap">{two("h2", c["h"], "h2").replace("<h2", '<h2 id="c-h"', 1)}
<form class="cf" action="https://formspree.io/f/xyeyvzga" method="POST" data-t="{tj}" data-subj="{c["subj1"]}" data-subj2="{c["subj2"]}">
<input type="hidden" name="_subject" value="{c["subj1"]}"><input type="hidden" name="Πηγή" value="PG AI Solutions site">
<input type="hidden" name="_form_started" value="">
<input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="say-it"><span>{s[0]} <span class="sel"><select name="Interest" aria-label="{c["want"]}">{opts}</select></span>{s[1]}{gap("Business", c["biz"], c["ph_biz"], 'maxlength="120"')}{s[4]}</span> <span>{s[2]}{gap("Name", c["name"], c["ph_name"], 'autocomplete="name" maxlength="80"')}{s[3]}{gap("Email", c["mail"], c["ph_mail"], 'type="email" autocomplete="email" inputmode="email" maxlength="254"')}{s[4]}</span></p>
<details class="extra"><summary>{c["more"]}</summary><div class="ex2"><label class="fld">{c["msg"]}<textarea name="Message" placeholder="{c["ph_msg"]}" maxlength="3000"></textarea></label><label class="fld">{b["label"]}<select name="Budget">{"".join(f'<option>{o}</option>' for o in b["opts"])}</select></label></div></details>
<div class="send"><button class="btn big" type="submit"><span>{c["t"]["send"]}</span></button><p>{c["phone"]} <a href="tel:+306971919078">+30 697 191 9078</a></p></div>
<p class="note" role="status" aria-live="polite"></p><p class="fnote">{c["consent"]}</p>
</form></div></section>
'''

def footer(L, pre, p):
    t = T[L]; n = t["nav"]
    links = "".join(f'<a href="{fn(k)}">{n[k]}</a>' for k in PAGES)
    city = f'<script src="{pre}assets/map.js?v={V}" defer></script>\n' if p == "index" else ""
    return f'''<footer class="ft"><div class="wrap"><span>© {TODAY[:4]} PG AI Solutions, {t["contact"]["where_v"]}</span><nav aria-label="Footer">{links}<a href="{t["privacy_href"]}">{t["privacy"]}</a><a href="terms.html">{t["terms"]}</a></nav></div></footer>
{city}<script src="{pre}assets/site.js?v={V}" defer></script>
</body>
</html>
'''

def page_text(L, p, h):
    body = open(os.path.join(ROOT, f"scripts/content/{p}.{L}.html"), encoding="utf-8").read()
    return intro((h[0], ""), L, p, h[1]) + f'<section class="wrap"><article class="prose">{body}</article></section>'

def page_privacy(L, pre):
    return page_text(L, "privacy", ("Privacy policy","What this website collects, why, and your rights.") if L=="en" else ("Πολιτική απορρήτου","Τι συλλέγει αυτός ο ιστότοπος, γιατί, και ποια είναι τα δικαιώματά σας."))

def page_terms(L, pre):
    return page_text(L, "terms", ("Terms of use","The rules for using this website.") if L=="en" else ("Όροι χρήσης","Οι κανόνες χρήσης αυτού του ιστότοπου."))

BUILD = dict(index=page_index, services=page_services, work=page_work, studio=page_studio, privacy=page_privacy, terms=page_terms)
for L in ("en", "el"):
    pre = "../" if L == "el" else ""
    for p in PAGES + ["privacy", "terms"]:
        body = head(L, p, pre) + header(L, p, pre) + '<main id="main">\n' + BUILD[p](L, pre) + '\n</main>\n' + (contact(L) if p not in ("privacy", "terms") else "") + footer(L, pre, p)
        path = os.path.join(ROOT, "el" if L == "el" else "", "index.html" if p == "index" else f"{p}.html")
        open(path, "w", encoding="utf-8").write(body)
        print("wrote", os.path.relpath(path, ROOT))

# 404 (served from any path, so every link is absolute)
nf = head("en", "index", BASE + "/").replace(T["en"]["titles"]["index"], "Page not found | PG AI Solutions").replace('content="index,follow,max-image-preview:large"', 'content="noindex"')
nf = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\n?', '', nf)
nf += f'''<main id="main"><section class="intro lost"><div class="wrap"><h1 class="h1">Page not found. <span lang="el">Η σελίδα δεν υπάρχει.</span></h1><div class="acts"><a class="btn" href="{BASE}/">Home</a><a class="btn line" href="{BASE}/el/" lang="el">Αρχική</a></div></div></section></main>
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

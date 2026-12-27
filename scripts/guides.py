"""Οι οδηγοί του site: τίτλος, περιγραφή, εισαγωγή και κείμενο, στις δύο γλώσσες.
Μορφή κειμένου: ("h", επικεφαλίδα), ("p", παράγραφος), ("l", [γραμμές])."""
DATE = "2026-12-27"
ORDER = ["guide-compare-quotes", "guide-old-website", "guide-what-to-prepare", "guide-catalogue-or-eshop"]

T = {
"el": dict(
 nav="Οδηγοί", title="Οδηγοί για την Ιστοσελίδα σας | PG AI Solutions", desc="Σύντομοι οδηγοί πριν φτιάξετε ή αλλάξετε ιστοσελίδα: πώς συγκρίνετε προσφορές, τι κρατάτε από το παλιό site, τι ετοιμάζετε, κατάλογος ή e-shop.",
 intro=("Πριν ζητήσετε <em>προσφορά</em>","Τέσσερις σύντομοι οδηγοί. Ισχύουν όποιον κι αν διαλέξετε για το site σας."),
 head="Πριν ζητήσετε προσφορά", more="Οι άλλοι οδηγοί", all="Όλοι οι οδηγοί",
 g={
 "guide-compare-quotes": dict(name="Πώς συγκρίνετε δύο προσφορές", title="Πώς Συγκρίνετε Προσφορές για Ιστοσελίδα | PG AI Solutions",
  desc="Τι να ρωτήσετε πριν διαλέξετε ποιος θα φτιάξει την ιστοσελίδα σας: τι περιλαμβάνει η τιμή, σε ποιον ανήκει το domain, τι πληρώνετε κάθε χρόνο.",
  h1="Πώς συγκρίνετε δύο προσφορές για ιστοσελίδα", lead="Ζητήστε και από τους δύο το ίδιο πράγμα, γραπτά. Μετά κοιτάξτε τι μένει έξω από την τιμή.",
  body=[("h","Στείλτε το ίδιο κείμενο και στους δύο"),("p",'Αν ο ένας κοστολογεί πέντε σελίδες και ο άλλος δέκα, οι τιμές δεν συγκρίνονται. Γράψτε πόσες σελίδες θέλετε, σε ποιες γλώσσες και τι πρέπει να κάνει το site. Η <a href="services.html#plan">λίστα στις Υπηρεσίες</a> το γράφει για εσάς, και μπορείτε να την αντιγράψετε και για άλλους.'),
  ("h","Τι να ρωτήσετε"),("l",["Ποιος γράφει τα κείμενα και ποιος βρίσκει τις φωτογραφίες;","Σε ποιου το όνομα θα είναι το domain και η φιλοξενία;","Τι πληρώνω μία φορά και τι κάθε χρόνο;","Πόσες αλλαγές περιλαμβάνονται πριν βγει το site, και τι γίνεται μετά;","Πότε θα είναι έτοιμο, και τι χρειάζεστε από εμένα;","Η τιμή είναι με ΦΠΑ ή χωρίς;"]),
  ("h","Πότε να το ξανασκεφτείτε"),("p","Αν το domain είναι στο όνομα της εταιρείας, δύσκολα φεύγετε από αυτήν. Ζητήστε να είναι στο δικό σας."),("p","Κανείς δεν μπορεί να εγγυηθεί την πρώτη θέση στο Google. Ούτε εμείς. Αν σας το υποσχεθούν, ρωτήστε για ποια αναζήτηση."),("p","Μια μηνιαία συνδρομή πρέπει να γράφει τι γίνεται κάθε μήνα, και τι θα γίνει με το site αν σταματήσετε."),
  ("h","Δείτε δουλειές τους από το κινητό"),("p","Ανοίξτε δύο site που έχει φτιάξει ο καθένας. Βρείτε το τηλέφωνο και το ωράριο, και δείτε πόσο αργεί να ανοίξει η σελίδα. Αυτό θα κάνουν και οι πελάτες σας.")]),
 "guide-old-website": dict(name="Παλιό site: τι κρατάτε και τι αλλάζετε", title="Ανανέωση Παλιού Site: τι Κρατάτε | PG AI Solutions",
  desc="Πότε χρειάζεται αλλαγή ένα παλιό site, τι κρατάτε από αυτό και πώς βγαίνει το καινούριο χωρίς να χαθούν οι θέσεις σας στο Google.",
  h1="Παλιό site: τι κρατάτε και τι αλλάζετε", lead="Κρατήστε το domain και τις σελίδες που φέρνουν κόσμο. Αλλάξτε ό,τι δεν δουλεύει στο κινητό.",
  body=[("h","Δείτε πρώτα αν χρειάζεται αλλαγή"),("p","Ανοίξτε το από το κινητό σας, με δεδομένα και χωρίς WiFi. Ύστερα ζητήστε από κάποιον που δεν το ξέρει να βρει το τηλέφωνο και το ωράριο."),("l",["Διαβάζονται τα γράμματα χωρίς μεγέθυνση;","Καλεί το τηλέφωνο με ένα πάτημα;","Είναι σωστά το ωράριο και οι τιμές;","Φτάνει σε εσάς το μήνυμα από τη φόρμα;","Γράφει ο browser «μη ασφαλής»;"]),("p","Αν όλα είναι εντάξει, ίσως αρκούν μικρές διορθώσεις."),
  ("h","Τι κρατάτε"),("l",["Το domain. Το ξέρουν οι πελάτες σας και το Google.","Τις διευθύνσεις των σελίδων που έχουν επισκέψεις. Τις δείχνει δωρεάν το Google Search Console.","Κείμενα και φωτογραφίες που λένε κάτι δικό σας."]),
  ("h","Το λάθος που κοστίζει"),("p","Το καινούριο site βγαίνει με άλλες διευθύνσεις και οι παλιές δεν ανοίγουν. Μπορεί τότε να χαθούν οι θέσεις σας στο Google, μαζί και οι σύνδεσμοι που έχουν βάλει άλλοι για εσάς. Κάθε παλιά διεύθυνση πρέπει να στέλνει στη σωστή καινούρια. Λέγεται ανακατεύθυνση 301. Ζητήστε το γραπτά."),
  ("h","Πριν κλείσει το παλιό"),("l",["Πάρτε αντίγραφο από όλες τις σελίδες και τις φωτογραφίες.","Βρείτε ποιος έχει τους κωδικούς του domain.","Δείτε αν τα email της επιχείρησης περνάνε από την παλιά φιλοξενία."])]),
 "guide-what-to-prepare": dict(name="Τι ετοιμάζετε πριν ξεκινήσει το site", title="Τι Χρειάζεται για να Φτιάξετε Site | PG AI Solutions",
  desc="Τι να έχετε έτοιμο πριν ξεκινήσει η ιστοσελίδα σας: στοιχεία, κείμενα, φωτογραφίες από το κινητό, και τι παραπάνω θέλουν οι κρατήσεις και το e-shop.",
  h1="Τι ετοιμάζετε πριν ξεκινήσει το site", lead="Λίγα λόγια για τη δουλειά σας, φωτογραφίες, και τα στοιχεία που ψάχνει ο πελάτης.",
  body=[("h","Για κάθε site"),("l",["Τηλέφωνο, διεύθυνση και ωράριο, όπως ισχύουν σήμερα.","Τι κάνετε και για ποιον, σε δύο ή τρεις προτάσεις.","Οι υπηρεσίες σας, με τιμές αν θέλετε να φαίνονται.","Δέκα με δεκαπέντε φωτογραφίες από τον χώρο και τη δουλειά.","Το λογότυπο, αν υπάρχει, στο αρχείο που σας έδωσε ο γραφίστας."]),
  ("h","Οι φωτογραφίες από το κινητό φτάνουν"),("p","Τραβήξτε τις μέρα, κοντά σε παράθυρο, και χωρίς φίλτρα. Μαζέψτε πρώτα τον πάγκο. Αν φαίνονται πελάτες, ζητήστε την άδειά τους."),
  ("h","Για κρατήσεις"),("p","Τις υπηρεσίες με τη διάρκεια της καθεμιάς, το ωράριο κάθε ημέρας και πόσοι δουλεύουν την ίδια ώρα. Πείτε μας και μέχρι πότε μπορεί κάποιος να ακυρώσει."),
  ("h","Για e-shop"),("p","Έναν πίνακα με όνομα, τιμή, φωτογραφία και απόθεμα για κάθε προϊόν. Για τα μεταφορικά θέλουμε και βάρος ή διαστάσεις. Χρειάζεται ακόμα λογαριασμός σε πάροχο πληρωμών, στο όνομα της επιχείρησης."),
  ("h","Για AI agent"),("p","Δέκα αληθινά μηνύματα πελατών και τις απαντήσεις που δώσατε. Σβήστε ονόματα και τηλέφωνα πριν τα στείλετε. Γράψτε και πότε πρέπει να σταματάει και να ειδοποιεί εσάς.")]),
 "guide-catalogue-or-eshop": dict(name="Κατάλογος ή e-shop;", title="Κατάλογος ή E-shop; Πώς Διαλέγετε | PG AI Solutions",
  desc="Πότε φτάνει ένας κατάλογος με τα προϊόντα σας, πότε αξίζει το e-shop, τι δουλειά φέρνει κάθε μέρα και πώς ξεκινάτε με το ένα και πάτε στο άλλο.",
  h1="Κατάλογος ή e-shop;", lead="Αν κάποιος μπορεί να ετοιμάζει και να στέλνει παραγγελίες κάθε μέρα, πάτε για e-shop. Αλλιώς ξεκινήστε με κατάλογο.",
  body=[("h","Ο κατάλογος φτάνει όταν"),("l",["Η τιμή βγαίνει αφού μιλήσετε, όπως στα έπιπλα με διαστάσεις του πελάτη.","Ο πελάτης θέλει να δει ή να δοκιμάσει πριν αγοράσει.","Έχετε λίγα κομμάτια και τα πουλάτε από το μαγαζί."]),
  ("h","Το e-shop αξίζει όταν"),("l",["Πουλάτε τα ίδια προϊόντα ξανά και ξανά.","Έχετε πελάτες έξω από την πόλη σας.","Ξέρετε πόσα κομμάτια έχετε κάθε στιγμή."]),
  ("h","Τι δουλειά φέρνει το e-shop"),("p","Παραγγελίες που πακετάρονται, επιστροφές, απόθεμα που αλλάζει. Όταν πουλάτε σε καταναλωτή από απόσταση, έχει κατά κανόνα 14 ημέρες να αλλάξει γνώμη. Πρέπει επίσης να βλέπει το τελικό ποσό, με ΦΠΑ και μεταφορικά, πριν παραγγείλει. Για τις αποδείξεις ρωτήστε τον λογιστή σας."),
  ("h","Μπορείτε να αρχίσετε από τον κατάλογο"),("p",'Βάλτε τα προϊόντα με φωτογραφία, τιμή και ένα κουμπί που καλεί ή στέλνει μήνυμα. Αν παίρνετε συχνά παραγγελίες από εκεί, προσθέτετε καλάθι. Τα προϊόντα είναι ήδη μέσα. Στα <a href="samples.html#cart">Δείγματα</a> μπορείτε να δοκιμάσετε ένα.')]),
 }),
"en": dict(
 nav="Guides", title="Website Guides for Small Businesses | PG AI Solutions", desc="Short guides before you build or change a website: how to compare quotes, what to keep from the old site, what to prepare, catalogue or online shop.",
 intro=("Before you ask <em>for a quote</em>","Four short guides. They hold whoever you choose for your site."),
 head="Before you ask for a quote", more="The other guides", all="All guides",
 g={
 "guide-compare-quotes": dict(name="How to compare two quotes", title="How to Compare Website Quotes | PG AI Solutions",
  desc="What to ask before you choose who builds your website: what the price includes, who owns the domain and what you pay every year.",
  h1="How to compare two website quotes", lead="Ask both for the same thing, in writing. Then look at what the price leaves out.",
  body=[("h","Send both the same text"),("p",'If one quotes five pages and the other ten, you can\'t compare the prices. Write how many pages you want, in which languages, and what the site has to do. The <a href="services.html#plan">list under Services</a> writes it for you, and you can copy it for others too.'),
  ("h","What to ask"),("l",["Who writes the texts and who finds the photos?","In whose name will the domain and the hosting be?","What do I pay once and what every year?","How many changes are included before launch, and what happens after?","When will it be ready, and what do you need from me?","Is the price with or without VAT?"]),
  ("h","When to think again"),("p","If the domain is in the company's name, it is hard to leave them. Ask for it to be in yours."),("p","Nobody can guarantee first place on Google. Neither can we. If someone promises it, ask for which search."),("p","A monthly fee should say what happens each month, and what happens to the site if you stop."),
  ("h","Look at their work on your phone"),("p","Open two sites each of them has built. Find the phone number and the opening hours, and see how long the page takes to open. Your customers will do the same.")]),
 "guide-old-website": dict(name="Old site: what to keep and what to change", title="Old Website: What to Keep | PG AI Solutions",
  desc="When an old website needs to change, what to keep from it, and how to launch the new one without losing your place on Google.",
  h1="Old site: what to keep and what to change", lead="Keep the domain and the pages that bring people in. Change whatever doesn't work on a phone.",
  body=[("h","First check if it needs to change"),("p","Open it on your phone, on mobile data and with WiFi off. Then ask someone who doesn't know it to find the phone number and the opening hours."),("l",["Can you read the text without zooming in?","Does the phone number call with one tap?","Are the hours and prices right?","Do messages from the form still reach you?","Does the browser say “not secure”?"]),("p","If all of this is fine, small fixes may be enough."),
  ("h","What to keep"),("l",["The domain. Your customers and Google know it.","The addresses of the pages that get visits. Google Search Console shows them for free.","Texts and photos that say something of your own."]),
  ("h","The mistake that costs"),("p","The new site goes live with new addresses and the old ones stop opening. You can then lose your place on Google, and the links others have made to you. Every old address must send people to the right new one. This is called a 301 redirect. Ask for it in writing."),
  ("h","Before the old one closes"),("l",["Take a copy of every page and photo.","Find out who has the passwords for the domain.","Check whether your business email runs through the old hosting."])]),
 "guide-what-to-prepare": dict(name="What to prepare before we start", title="What You Need to Build a Website | PG AI Solutions",
  desc="What to have ready before work on your website starts: details, texts, photos from your phone, and what bookings and online shops need on top.",
  h1="What to prepare before your site starts", lead="A few words about your work, some photos, and the details customers look for.",
  body=[("h","For every site"),("l",["Phone, address and opening hours, as they are today.","What you do and for whom, in two or three sentences.","Your services, with prices if you want them shown.","Ten to fifteen photos of the place and the work.","The logo, if there is one, in the file your designer gave you."]),
  ("h","Photos from your phone are enough"),("p","Take them in daylight, near a window, without filters. Clear the counter first. If customers are in the photo, ask for their permission."),
  ("h","For bookings"),("p","The services with how long each one takes, the hours of every day and how many people work at the same time. Tell us also how late someone can cancel."),
  ("h","For an online shop"),("p","A table with the name, price, photo and stock of each product. For delivery we also need weight or size. You will need an account with a payment provider, in the name of the business."),
  ("h","For an AI agent"),("p","Ten real messages from customers and the replies you gave. Remove names and phone numbers before you send them. Write also when it should stop and call you.")]),
 "guide-catalogue-or-eshop": dict(name="Catalogue or online shop?", title="Catalogue or Online Shop? | PG AI Solutions",
  desc="When a catalogue of your products is enough, when an online shop is worth it, the daily work it brings, and how to start with one and move to the other.",
  h1="Catalogue or online shop?", lead="If someone can pack and send orders every day, go for the shop. Otherwise start with a catalogue.",
  body=[("h","A catalogue is enough when"),("l",["The price comes after a talk, as with made-to-measure furniture.","The customer wants to see or try it before buying.","You have a few pieces and sell them from the shop."]),
  ("h","An online shop is worth it when"),("l",["You sell the same products again and again.","You have customers outside your town.","You know how many pieces you have at any moment."]),
  ("h","The work a shop brings"),("p","Orders to pack, returns, stock that changes. When you sell to a consumer at a distance in the EU, they usually have 14 days to change their mind. They must also see the final amount, with VAT and delivery, before they order. Ask your accountant about receipts."),
  ("h","You can start with the catalogue"),("p",'Add the products with a photo, a price and a button that calls or sends a message. If orders often come from there, add a cart. The products are already in. You can try one under <a href="samples.html#cart">Samples</a>.')]),
 }),
}

def body_html(blocks):
    out = []
    for kind, x in blocks:
        out.append({"h": lambda: f"<h2>{x}</h2>", "p": lambda: f"<p>{x}</p>", "l": lambda: "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"}[kind]())
    return "\n".join(out)

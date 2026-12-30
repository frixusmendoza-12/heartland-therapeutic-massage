"""Builds the Heartland Therapeutic Massage site. Run: python build.py
When moving to the real domain, set PREVIEW = False and run again."""
import html, json, os, re
PREVIEW = True
DOMAIN = "https://heartlandtherapeuticmassage.com"
BASE = "https://frixusmendoza-12.github.io/heartland-therapeutic-massage" if PREVIEW else DOMAIN
BOOK = "https://pocketsuite.io/book/lindy-herbel/items"
FB = "https://www.facebook.com/profile.php?id=61559729451122"
IG = "https://www.instagram.com/heartland_therapeutic_massage"
# Address of the AI backend (see chatbot/README.md). Empty = built-in answers only.
CHAT_API = ""
MAIL = "hello@heartlandtherapeuticmassage.com"
MAP = "https://www.google.com/maps/search/?api=1&query=538+W+Reed+St+Moberly+MO+65270"
SIZES = {"logo": (480, 242), "lindy": (900, 1069), "lindy-portrait": (800, 1000), "session": (900, 1200), "neck": (720, 480), "cupping": (720, 480), "stones": (1000, 677)}
OUT = os.path.dirname(os.path.abspath(__file__))

def img(n, alt, extra='loading="lazy"'):
    w, h = SIZES[n]
    return f'<img src="@/img/{n}.webp" width="{w}" height="{h}" alt="{html.escape(alt)}" {extra}>'
def book(t="Book your massage", c="btn"):
    return f'<a class="{c}" href="{BOOK}">{t}</a>'

REVIEWS = [
 ("So much relief!", "Lindy's massages have helped my back, neck, and arm that were hurting from my job as a team roper at the rodeo. Her massages have given me so much relief. I recommend her to lots of my friends and family. Glad she is close by and that I found her.", "Danny"),
 ("Able to keep working!", "I have done earth work for Lindy's family, and her mom suggested I get a massage. I was skeptical that she could help my back and neck, but I was surprised at how strong Lindy is and how she was able to find and address all my sore spots. I've been able to keep working thanks to her. I highly recommend her.", "Arthur"),
 ("The best massage!", "The best therapy / massage I've had in a long time. If you are looking for real treatment and a person who genuinely cares for her clients needs, look no further. I've completed two sessions with a 3rd booked and I haven't felt this much relief in years. Each session to date has been catered specific to my needs and I've gone home feeling like a new person each time. Thank you!", "Tammy"),
 ("Highly recommend!", "Lindy is a thoughtful and excellent MT, with very apparent expert knowledge as well as being highly intuitive. (My husband is also a client.) After seeing her for a couple of months, my worsening problems have stopped worsening (yeah!) and I'm starting to regain lost mobility. I haven't had a leg cramp since I started massage therapy with Lindy.", "Tanya"),
 ("Best massage I've ever had!", "Fantastic!!! Best massage I've ever had!! Lindy is very knowledgeable, and effective!!! I'll be booking regularly from now on. I didn't know how much I needed it!!", "Katie"),
 ("Very knowledgeable!", "I get the best massages here from Lindy! She is very knowledgeable and knows the target / sore areas on my body. Everytime I go I feel completely destressed and relaxed for the week. I can't go one week without her now!", "Sarah"),
 ("Great pressure!", "Lindy is amazing. Gives great pressure and you feel so good after receiving a massage from her. I highly recommend seeing Lindy.", "Rebekah"),
 ("Excellent massage!", "Lindy is great and does an excellent massage!", "Jacob"),
]
def review(r): return f'<figure><blockquote><h3>{r[0]}</h3><p>{r[1]}</p></blockquote><figcaption>{r[2]}</figcaption></figure>'

FAQ = [
 ("What is therapeutic massage?", "It is massage focused on pain relief. It can be relaxing and gentle, but sometimes it calls for deeper pressure, stretching, and a little discomfort. Massage should never be very painful."),
 ("Do you only work on the head, neck, and shoulders?", "No, I work on the entire body and have experience with a wide variety of conditions. The head, neck, and shoulders are where I really shine."),
 ("How often should I get a massage?", "Everyone is different, but generally I recommend at least once a month."),
 ("Should I tip?", "Tips are appreciated but never expected. I consider myself a healthcare provider, so my rates cover the cost of doing business with you."),
 ("What if I fall asleep?", "Falling asleep is a compliment. It means I have helped you relax and feel a bit better, so my mission is complete."),
]
faq = '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ) + '</div>'
PRICES = [("30", "$62", "One focused area"), ("60", "$124", "Time for the head, neck, and shoulders"), ("90", "$185", "The longest session, with room for more areas")]
prices = '<ul class="prices">' + ''.join(f'<li><span>{m} minutes</span><strong>{p}</strong><p>{d}</p><a href="{BOOK}" aria-label="Book a {m} minute massage">Book {m} minutes</a></li>' for m, p, d in PRICES) + '</ul>'
HOURS = [("Monday", "10 am to 6 pm"), ("Tuesday", "10 am to 6 pm"), ("Wednesday", "Closed"), ("Thursday", "10 am to 6 pm"), ("Friday", "10 am to 1 pm"), ("Saturday", "Closed"), ("Sunday", "Closed")]
hours = '<table class="hours"><caption>Hours, by appointment only (Central Time)</caption>' + ''.join(f'<tr><th scope="row">{d}</th><td>{h}</td></tr>' for d, h in HOURS) + '</table>'
def cta(t="Ready to feel better?", p="Pick a time online in a few taps, or call and talk to Lindy."):
    return f'<section class="band cta"><div class="in"><div><h2>{t}</h2><p>{p}</p></div><div class="acts">{book()}<a class="btn line" href="tel:+19137033707">Call (913) 703-3707</a></div></div></section>'
def head(t, p): return f'<section class="band top"><div class="in"><h1>{t}</h1><p class="lead">{p}</p></div></section>'
def split(t, body, pic, flip=""): return f'<section class="band"><div class="in split {flip}"><div class="copy"><h2>{t}</h2>{body}</div>{pic}</div></section>'
CARE = '<p class="note">Massage does not replace medical care. See a doctor first for a sudden or severe headache, pain after an injury, fever, or numbness or weakness.</p>'

NEEDS = [("Headaches and migraines", "Work on the muscles of the head, neck, and shoulders.", "headache-migraine-massage"),
 ("Stiff neck and shoulders", "From desk work, driving, physical jobs, or an old injury.", "neck-shoulder-pain-massage"),
 ("Deep muscle tension", "Cupping or hot stones, added free. Just ask.", "cupping-hot-stone-massage"),
 ("Somewhere else", "Back, hips, arms, legs: Lindy works on the entire body.", "rates-and-services")]

P = {}
P[""] = ("Neck & Shoulder Pain Massage in Moberly, MO | Heartland", "Therapeutic massage for head, neck, and shoulder pain in Moberly, MO. Licensed therapist, clear prices, free cupping and hot stones. Book online.",
f"""<section class="hero"><div class="in"><div class="copy"><h1>Head, neck, and shoulder pain relief in Moberly</h1>
<p class="lead">Therapeutic massage with Lindy, a licensed massage therapist certified in medical massage. You deserve to live pain free.</p>
<div class="acts">{book()}<a class="btn line" href="@/rates-and-services/">See rates</a></div></div>
{img("lindy", "Lindy, licensed massage therapist, smiling in black scrubs", 'fetchpriority="high"')}</div></section>
<section class="band"><div class="in"><h2>Where does it hurt?</h2><ul class="needs">{''.join(f'<li><a href="@/{u}/"><strong>{t}</strong><span>{d}</span></a></li>' for t, d, u in NEEDS)}</ul></div></section>
<section class="band deep"><div class="in"><h2>Neighbors who feel better</h2><div class="quotes">{''.join(review(r) for r in (REVIEWS[0], REVIEWS[1], REVIEWS[4]))}</div><p><a class="more" href="@/testimonials/">Read all {len(REVIEWS)} reviews</a></p></div></section>
{split("Care built around your pain", '<dl class="why"><dt>Certified in medical massage</dt><dd>Missouri licensed, with a medical massage certification since 2021.</dd><dt>A true specialty</dt><dd>Head, neck, and shoulder pain is what Lindy treats most, and she has lived with it since a car accident in 2017.</dd><dt>Free add-ons</dt><dd>Cupping and hot stones cost nothing extra.</dd><dt>Tips never expected</dt><dd>The price you see covers your session.</dd></dl>', img("neck", "Lindy's hands massaging a client's neck and shoulder"))}
<section class="band tint"><div class="in"><h2>Simple, clear rates</h2>{prices}<p>Cupping and hot stones are free with any session. Just ask.</p></div></section>
{split("A quiet place to let go", '<p>The office is in the small town of Moberly, and it is calm and peaceful. Soothing music is playing when you arrive, or you can pick your own.</p><p>Before every session you and Lindy talk through what hurts and what you want from the visit.</p><p><a class="more" href="@/about/">Meet Lindy</a></p>', img("session", "Lindy massaging a client's foot in the treatment room"), "flip")}
<section class="band tint"><div class="in split"><div class="copy"><h2>Find the office</h2><p class="lead">538 W Reed St.<br>Moberly, MO 65270</p><p><a class="more" href="{MAP}">Get directions</a></p></div>{hours}</div></section>""" + cta())

P["about"] = ("About Lindy, Massage Therapist in Moberly, MO | Heartland", "Meet Lindy, a licensed massage therapist in Moberly, MO with a medical massage certification. Read her story, credentials, and common questions.",
head("Hi, I'm Lindy", "I specialize in the relief of head, neck, and shoulder pain, because I know what it is like to live with it.") +
split("Why I do this", "<p>I've had neck and shoulder pain since a car accident in 2017. After dealing with that, I felt a strong pull to help other people with the same issues: to help them sleep better, feel better throughout the day, and not be held back by their pain.</p><p>I've been a massage therapist since 2021 and have worked in a variety of settings, but for me nothing beats the beauty of the country. I've helped many people in Moberly and the surrounding areas get back to doing what they love.</p><p>Nothing makes me happier than to see someone come into my practice in pain, and leave standing straighter, moving easier, and ready to take on the world.</p><p>In my spare time I enjoy reading, hanging out with my nephew, and playing with my dog.</p>", img("lindy-portrait", "Portrait of Lindy, owner of Heartland Therapeutic Massage")) +
"""<section class="band tint"><div class="in"><h2>Credentials</h2><ul class="creds"><li><strong>Licensed Massage Therapist</strong>Missouri license #2021015211</li><li><strong>Medical Massage Certification</strong>2021</li><li><strong>Black Hills Health and Education Center</strong>School of Massage, 2019</li><li><strong>Owner</strong>Heartland Therapeutic Massage</li></ul></div></section>""" +
f'<section class="band" id="faqs"><div class="in narrow"><h2>Common questions</h2>{faq}</div></section>' +
"""<section class="band tint"><div class="in"><h2>Local professionals I trust</h2><ul class="creds"><li><strong><a href="https://mindfulmovementwellnesscenter.com/">Mindful Movement</a></strong>Physical therapy and osteopathic manipulation, Columbia, MO</li><li><strong><a href="https://www.midmochiro.com">Mid-Mo Chiropractic</a></strong>Gentle chiropractic care for all clients and budgets, Moberly, MO</li></ul></div></section>""" + cta())

P["rates-and-services"] = ("Massage Rates & Services in Moberly, MO | Heartland", "Therapeutic massage in Moberly, MO: 30 minutes $62, 60 minutes $124, 90 minutes $185. Cupping and hot stones are free with any session.",
head("Rates and services", "One kind of session, shaped around your pain. Choose how long you need.") +
f'<section class="band"><div class="in">{prices}</div></section>' +
split("Therapeutic massage", "<p>Each session focuses on specific areas of pain or tension. Before we start, we discuss which muscle groups need attention. Techniques range from gentle therapies and stretching to deep tissue massage.</p><p>It is best for people who have headaches, migraines, a stiff neck and shoulders, or a hard time moving their upper body.</p>", img("neck", "Hands massaging a client's neck")) +
split("Cupping, free", '<p>Cups placed on the skin create suction to help relieve muscle tension and ease discomfort. Add it to any session at no cost.</p><p><a class="more" href="@/cupping-hot-stone-massage/">What to expect from cupping</a></p>', img("cupping", "Cupping therapy being applied to a client's back"), "flip") +
split("Hot stones, free", '<p>Heated stones combined with massage promote deep relaxation and can ease stiffness and tension. Add them to any session at no cost.</p><p><a class="more" href="@/cupping-hot-stone-massage/">More about hot stones</a></p>', img("stones", "Hot stones being used on a client's shoulders")) + cta())

P["testimonials"] = ("Client Reviews | Heartland Massage, Moberly MO", "Read what clients in the Moberly, MO area say about massage with Lindy at Heartland Therapeutic Massage.",
head("What clients say", "Rodeo roping, earth work, long weeks: here is how people feel after seeing Lindy.") + f'<section class="band"><div class="in wall">{"".join(map(review, REVIEWS))}</div></section>' + cta())

P["policies"] = ("Appointment & Cancellation Policy | Heartland Massage", "Cancellation fees, late arrivals, and what to do before your massage at Heartland Therapeutic Massage in Moberly, MO.",
head("Policies", "Life happens. Here is exactly how changes, cancellations, and late arrivals work.") +
"""<section class="band"><div class="in narrow prose"><h2>Before your visit</h2><p>Please fill out the New Client Intake Form in your appointment confirmation email or text at least 2 hours before your session. Plan to arrive 10 to 15 minutes early.</p>
<h2>If you need to cancel or reschedule</h2><div class="scroll"><table class="fees"><thead><tr><th>Notice you give</th><th>30 min</th><th>60 min</th><th>90 min</th></tr></thead><tbody><tr><th>24 hours or more</th><td>Free</td><td>Free</td><td>Free</td></tr><tr><th>Less than 24 hours</th><td>$35</td><td>$62</td><td>$92.50</td></tr><tr><th>Less than 2 hours, or no-show</th><td>$62</td><td>$124</td><td>$185</td></tr></tbody></table></div><p>The fee for less than 24 hours' notice is $35 or 50% of the session rate, whichever is greater.</p>
<h2>Illness and emergencies</h2><p>If you develop a contagious illness or have a sudden health emergency within 24 hours of your appointment, tell us right away so we can try to fill your spot. If we cannot fill it, the fee applies unless Heartland Therapeutic Massage grants an exception.</p>
<h2>Arriving late</h2><p>If you arrive late, you receive the time that remains in your appointment, and the full session rate applies.</p>
<h2>Card on file</h2><p>Your time is reserved just for you, so we require a credit card to hold it. It will not be charged unless the cancellation or no-show policy applies.</p></div></section>""" + cta("Questions about a policy?", "Call, or send a message. Your comfort is the top priority."))

P["contact"] = ("Contact & Hours | Heartland Massage, Moberly MO", "Call (913) 703-3707 or visit Heartland Therapeutic Massage at 538 W Reed St, Moberly, MO 65270. Open Monday, Tuesday, Thursday, and Friday.",
head("Get in touch", "The fastest way to get a spot is to book online. For anything else, call or write.") +
f"""<section class="band"><div class="in split"><div class="copy"><ul class="reach"><li><span>Phone</span><a href="tel:+19137033707">(913) 703-3707</a></li><li><span>Email</span><a href="mailto:{MAIL}">hello@<wbr>heartlandtherapeuticmassage<wbr>.com</a></li><li><span>Office</span><a href="{MAP}">538 W Reed St., Moberly, MO 65270</a></li></ul></div>{hours}</div></section>
<section class="band tint"><div class="in narrow"><h2>Send a message</h2><form id="msg"><label for="name">Full name</label><input id="name" autocomplete="name" required><label for="subject">Subject</label><input id="subject"><label for="message">Message</label><textarea id="message" rows="5" required></textarea><button class="btn">Write email</button><p class="note">This opens your email app with the message filled in, ready for you to send. Please leave out private health details.</p></form></div></section>
<script>document.getElementById('msg').addEventListener('submit',function(e){{e.preventDefault();var v=function(i){{return document.getElementById(i).value.trim()}};location.href='mailto:{MAIL}?subject='+encodeURIComponent(v('subject')||'Question from '+v('name'))+'&body='+encodeURIComponent(v('message')+'\\n\\n'+v('name'))}})</script>""")

P["headache-migraine-massage"] = ("Headache & Migraine Massage in Moberly, MO | Heartland", "Massage for people with headaches and migraines in Moberly, MO. Focused head, neck, and shoulder work with a licensed therapist.",
head("Massage for headaches and migraines", "Tight muscles in the neck, shoulders, and scalp often go hand in hand with tension headaches. That is where we focus.") +
split("What a session looks like", "<p>First we talk about where your pain starts, how often it comes, and what sets it off. Then I work through the head, neck, and shoulders at a pressure that suits you, from gentle therapies and stretching to deeper work.</p><p>Tell me at any time if you want more or less pressure. If you have a migraine that day and touch feels like too much, call me and we can talk about whether to come in.</p>" + CARE, img("neck", "Focused massage at the base of a client's neck")) +
f'<section class="band tint"><div class="in"><h2>Choose your time</h2>{prices}</div></section>' + cta())
P["neck-shoulder-pain-massage"] = ("Neck & Shoulder Massage in Moberly, MO | Heartland", "Therapeutic massage for a stiff neck and tight shoulders in Moberly, MO, from a therapist who specializes in upper body pain.",
head("Massage for neck and shoulder pain", "If turning your head, reaching up, or getting through a workday hurts, start here.") +
split("Made for people who use their bodies", "<p>Long drives, desk work, livestock, equipment: they all load the same muscles. We find the sore spots, then work on them with a mix of stretching and deep tissue massage.</p><p>I have had neck and shoulder pain myself since a car accident in 2017, so I understand how much it can take out of a day.</p>" + CARE, img("stones", "Massage with hot stones across a client's shoulders")) +
f'<section class="band deep"><div class="in"><h2>From clients with the same problem</h2><div class="quotes two">{review(REVIEWS[0])}{review(REVIEWS[1])}</div></div></section><section class="band"><div class="in"><h2>Choose your time</h2>{prices}</div></section>' + cta())
P["cupping-hot-stone-massage"] = ("Cupping & Hot Stone Massage in Moberly, MO | Heartland", "Free cupping or hot stones with any therapeutic massage in Moberly, MO. See what to expect and how to add them.",
head("Cupping and hot stones, free with any massage", "There is no extra charge and nothing to book. Just ask when you arrive.") +
split("Cupping", "<p>Cups are placed on the skin to create suction, which helps relieve muscle tension. You will feel a firm pull rather than a push.</p><p>Round marks are common afterward and usually fade within days to a couple of weeks.</p>", img("cupping", "Cup being placed on a client's back")) +
split("Hot stones", "<p>Heated stones are placed on specific points of the body and combined with massage. The warmth promotes deep relaxation and can ease muscle stiffness and tension.</p>", img("stones", "Heated stones used during a shoulder massage"), "flip") +
'<section class="band tint"><div class="in narrow prose"><h2>Tell Lindy first</h2><p>Cupping and heat are not right for everyone. Please mention it if you are pregnant, take blood thinners, have a skin condition or broken skin, have reduced feeling in any area, or have diabetes or a heart condition.</p></div></section>' + cta())

P["privacy-policy"] = ("Privacy Policy | Heartland Therapeutic Massage", "How Heartland Therapeutic Massage handles information from this website.",
head("Privacy policy", "Last updated December 30, 2026") + f"""<section class="band"><div class="in narrow prose">
<p>This policy covers the website of Heartland Therapeutic Massage LLC, 538 W Reed St., Moberly, MO 65270.</p>
<h2>What this website collects</h2><p>This website does not set cookies, show ads, or use tracking pixels. It has no accounts and stores nothing you type. The contact form only opens a draft in your own email app.</p>
<h2>Chat assistant</h2><p>%%CHAT%%</p>
<h2>When you contact us</h2><p>If you call, text, or email, we receive the details you choose to share and use them to answer you and provide our services. Please do not send private health details by email.</p>
<h2>Booking</h2><p>Online booking, intake forms, and card details are handled through PocketSuite, a separate service with its own privacy policy. We use what you enter there to manage your appointments and provide safe care.</p>
<h2>Other services</h2><p>The company that hosts this website, and Google, which supplies its fonts, receive technical details such as your IP address when a page loads. Links to Google Maps, Facebook, Instagram, and other websites follow those companies' own policies.</p>
<h2>Sharing</h2><p>We do not sell your personal information. We share it only with services that help us run the business, or when the law requires it.</p>
<h2>Your choices</h2><p>To ask what information we hold about you, or to have it corrected or deleted, email <a href="mailto:{MAIL}">{MAIL}</a> or call <a href="tel:+19137033707">(913) 703-3707</a>. We may need to keep some records by law.</p></div></section>""")

# The chat window and the AI backend both use these answers (written to chat-data.json).
# First entry is checked first, so urgent symptoms always win.
TOPICS = [
 {"id": "urgent", "words": ["chest pain", "emergency", "911", "numb", "numbness", "sudden", "worst headache", "fever", "can't breathe", "faint", "stroke"], "a": "That could need medical care before a massage. Please contact a doctor. If it is severe or came on suddenly, call 911."},
 {"id": "caution", "words": ["pregnant", "pregnancy", "blood thinner", "blood clot", "diabetes", "diabetic", "heart condition", "cancer", "surgery", "skin condition"], "a": "Please talk to your doctor first, and call Lindy before booking so she knows about it. Cupping and heat are not right for everyone.", "link": ["Call (913) 703-3707", "tel:+19137033707"]},
 {"id": "cancel", "words": ["cancel", "cancellation", "reschedule", "no show", "no-show", "miss", "refund"], "a": "Canceling is free with 24 hours' notice. With less than 24 hours, the fee is $35 or 50% of the session rate, whichever is greater. With less than 2 hours, or a no-show, it is the full session rate.", "link": ["Read the policies", "policies/"]},
 {"id": "rates", "chip": "What does it cost?", "words": ["cost", "price", "prices", "pricing", "rate", "rates", "how much", "charge", "fee", "$"], "a": "Sessions are " + ", ".join(f"{p} for {m} minutes" for m, p, _ in PRICES) + ". Cupping and hot stones are free with any session.", "link": ["See rates", "rates-and-services/"]},
 {"id": "book", "chip": "How do I book?", "words": ["book", "booking", "schedule", "appointment", "available", "availability", "opening", "reserve", "walk in"], "a": "You can pick a time online, or call Lindy. All visits are by appointment. A credit card holds your spot, and it is not charged unless the cancellation policy applies.", "link": ["Book online", BOOK]},
 {"id": "hours", "chip": "When are you open?", "words": ["hours", "open", "close", "closed", "time", "today", "tomorrow", "weekend", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"], "a": "Hours are Monday, Tuesday, and Thursday 10 am to 6 pm, and Friday 10 am to 1 pm, by appointment only. Closed Wednesday, Saturday, and Sunday. Times are Central.", "link": ["Book online", BOOK]},
 {"id": "place", "chip": "Where are you?", "words": ["where", "address", "location", "located", "directions", "map", "moberly", "huntsville", "parking"], "a": "The office is at 538 W Reed St., Moberly, MO 65270.", "link": ["Get directions", MAP]},
 {"id": "late", "words": ["late", "running behind", "early"], "a": "Please plan to arrive 10 to 15 minutes early. If you arrive late, you receive the time that remains and the full rate applies. If you are running behind now, call Lindy.", "link": ["Call (913) 703-3707", "tel:+19137033707"]},
 {"id": "first", "words": ["first time", "first visit", "expect", "intake", "form", "prepare", "bring", "new client"], "a": "Fill out the intake form in your confirmation email or text at least 2 hours ahead, and arrive 10 to 15 minutes early. You and Lindy talk through what hurts before the session starts."},
 {"id": "cupping", "words": ["cupping", "cups", "hot stone", "hot stones", "stones", "add on", "add-on"], "a": "Cupping and hot stones are free with any session. Just ask when you arrive. Cupping often leaves round marks that fade within days to a couple of weeks.", "link": ["What to expect", "cupping-hot-stone-massage/"]},
 {"id": "head", "words": ["headache", "headaches", "migraine", "migraines"], "a": "Many clients come in with headaches or migraines. Lindy focuses on the muscles of the head, neck, and shoulders at a pressure that suits you.", "link": ["Headache massage", "headache-migraine-massage/"]},
 {"id": "neck", "words": ["neck", "shoulder", "shoulders", "stiff"], "a": "Head, neck, and shoulder pain is Lindy's specialty. Sessions mix gentle work, stretching, and deep tissue massage.", "link": ["Neck and shoulder massage", "neck-shoulder-pain-massage/"]},
 {"id": "body", "words": ["back", "hip", "hips", "leg", "legs", "arm", "foot", "feet", "whole body", "full body", "entire body"], "a": FAQ[1][1].replace("I work", "Lindy works").replace("No, ", "").replace("I really shine", "she really shines").replace("and have experience", "and has experience")},
 {"id": "pressure", "words": ["pressure", "deep tissue", "does it hurt", "painful", "relaxing", "gentle"], "a": "Pressure is up to you, from gentle to deep tissue. Therapeutic massage can involve a little discomfort, but it should never be very painful. Tell Lindy any time you want more or less."},
 {"id": "often", "words": ["how often", "how many sessions", "monthly"], "a": "Everyone is different, but generally Lindy recommends at least once a month."},
 {"id": "tip", "words": ["tip", "tips", "tipping", "gratuity"], "a": "Tips are appreciated but never expected. The rate covers your session."},
 {"id": "lindy", "words": ["lindy", "licensed", "license", "certified", "experience", "therapist", "who"], "a": "Lindy is a Missouri licensed massage therapist (license #2021015211) with a medical massage certification from 2021.", "link": ["Meet Lindy", "about/"]},
 {"id": "contact", "words": ["phone", "call", "email", "contact", "talk", "person", "human", "number", "message"], "a": "You can call Lindy at (913) 703-3707 or email " + MAIL + ".", "link": ["Contact page", "contact/"]},
]
CHAT_PRIVACY = ("Messages you type in the chat are sent to our chat service, which runs on Cloudflare, and to Anthropic, whose Claude AI writes the replies. We do not save the chats, but those companies may keep them for a limited time under their own policies. Please do not share private health details in the chat." if CHAT_API else
 "The chat assistant answers from a list built into this website. What you type there stays in your browser and is gone when you leave the page.")

NAV = [("about", "About"), ("rates-and-services", "Rates"), ("testimonials", "Reviews"), ("policies", "Policies"), ("contact", "Contact")]
BUSINESS = {"@context": "https://schema.org", "@type": "HealthAndBeautyBusiness", "@id": DOMAIN + "/#business", "name": "Heartland Therapeutic Massage", "url": DOMAIN + "/", "telephone": "+1-913-703-3707", "email": MAIL, "image": BASE + "/img/share.jpg", "priceRange": "$62-$185",
 "address": {"@type": "PostalAddress", "streetAddress": "538 W Reed St", "addressLocality": "Moberly", "addressRegion": "MO", "postalCode": "65270", "addressCountry": "US"}, "areaServed": "Moberly, MO", "sameAs": [FB, IG],
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Thursday"], "opens": "10:00", "closes": "18:00"}, {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "10:00", "closes": "13:00"}],
 "makesOffer": [{"@type": "Offer", "price": p[1:], "priceCurrency": "USD", "itemOffered": {"@type": "Service", "name": f"{m} minute therapeutic massage"}} for m, p, _ in PRICES]}
FAQLD = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

def page(slug, title, desc, body):
    url = f"{BASE}/{slug + '/' if slug else ''}"
    nav = ''.join(f'<a href="@/{s}/"{" aria-current=page" if s == slug else ""}>{t}</a>' for s, t in NAV)
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ([BUSINESS] + ([FAQLD] if slug == "about" else [])))
    robots = '<meta name="robots" content="noindex">' if PREVIEW or slug == "404" else f'<link rel="canonical" href="{url}">'
    t, d = html.escape(title), html.escape(desc)
    out = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{t}</title><meta name="description" content="{d}">{robots}
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/img/share.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#063943">
<link rel="icon" href="@/img/icon.svg" type="image/svg+xml"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700&display=swap"><link rel="stylesheet" href="@/style.css">{ld}</head>
<body><a class="skip" href="#main">Skip to content</a>
<header><div class="in"><a class="logo" href="@/">{img("logo", "Heartland Therapeutic Massage, home", "")}</a><nav class="wide" aria-label="Main">{nav}</nav>{book("Book now", "btn small")}<details class="menu"><summary>Menu</summary><nav aria-label="Mobile">{nav}</nav></details></div></header>
<main id="main">{body}</main>
<footer><div class="in"><div><strong>Heartland Therapeutic Massage</strong><p>Head, neck, and shoulder pain relief in Moberly, Missouri.</p><p><a href="{FB}">Facebook</a><a href="{IG}">Instagram</a></p></div>
<div><a href="@/headache-migraine-massage/">Headaches and migraines</a><a href="@/neck-shoulder-pain-massage/">Neck and shoulder pain</a><a href="@/cupping-hot-stone-massage/">Cupping and hot stones</a><a href="{BOOK}">Book a massage</a></div>
<div><a href="{MAP}">538 W Reed St., Moberly, MO 65270</a><a href="tel:+19137033707">(913) 703-3707</a><a href="mailto:{MAIL}">Email Lindy</a></div>
<p class="legal">© 2026 Heartland Therapeutic Massage LLC <a href="@/privacy-policy/">Privacy policy</a><a href="{DOMAIN}/terms-conditions">Terms</a></p></div></footer>
<div class="bar"><a href="tel:+19137033707">Call</a><a href="{BOOK}">Book now</a></div><script src="@/chat.js" data-root="@/" data-api="{CHAT_API}" defer></script></body></html>""".replace("%%CHAT%%", CHAT_PRIVACY)
    # the 404 page can be served from any depth, so it needs full links
    root = BASE if slug == "404" else (".." if slug else ".")
    f = os.path.join(OUT, "404.html" if slug == "404" else os.path.join(slug, "index.html"))
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf-8").write(out.replace("@/", root + "/").replace('hello' + root + '/', 'hello@/'))

for slug, (t, d, b) in P.items(): page(slug, t, d, b)
page("404", "Page Not Found | Heartland Therapeutic Massage", "This page could not be found.", head("That page isn't here", "It may have moved. Try the menu above, or book a massage below.") + cta())
json.dump(TOPICS, open(os.path.join(OUT, "chat-data.json"), "w", encoding="utf-8"), indent=1)
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f"<url><loc>{BASE}/{s + '/' if s else ''}</loc></url>" for s in P) + '</urlset>\n')
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")

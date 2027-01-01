"""
Jan 11 follow-up -- all brand contacts from Dec 31 initial outreach + additional Dec 31 sends
Run: python3.13 -I /home/user/danielle-npsbleads/resend_jan11_brands.py
"""
import os, time, random, requests

with open('/home/user/danielle-npsbleads/.env') as f:
    for line in f:
        line = line.strip()
        if line and not line.startswith('#') and '=' in line:
            k, v = line.split('=', 1)
            os.environ[k.strip()] = v.strip()

API_KEY = os.environ.get('BREVO_SMTP_KEY', '')
DRIVE = 'https://drive.google.com/file/d/1DyilsDpLQyjxY37XyDbhoyOkRe2X15hF/view?usp=share_link'
IG = 'https://www.instagram.com/amapoundcake'

def p(t): return f'<p style="margin:0 0 14px 0;line-height:1.6">{t}</p>'

def sig():
    return p(
        'Best,<br><br>'
        'Danni Adams<br>'
        'Entertainer | Actress | Media Host | Commercial Talent<br>'
        f'<a href="{IG}">@AmaPoundCake</a><br>'
        'partnerships@danniadams.me'
    )

def build_body(greeting, brand):
    return (
        '<html><body style="font-family:Arial,sans-serif;font-size:14px;color:#1a1a1a;max-width:600px;padding:20px">'
        + p(greeting)
        + p(f"I wanted to follow up on my note from last month about a potential creator partnership with {brand}.")
        + p("If your team is exploring creator collaborations for early 2027, I'd love to connect. I'm Danni Adams, an entertainer, actress, media host and commercial content creator behind @AmaPoundCake -- 75,000 followers, 4% engagement rate, 74% women ages 25-54.")
        + p("I focus on paid partnerships that include creative development, on-camera production and social distribution. Happy to share more about what a collaboration could look like.")
        + p(f'<a href="{DRIVE}">Media kit here.</a>')
        + sig()
        + '</body></html>'
    )

SENDS = [
    # --- INDIE BRANDS (Dec 31 batch) ---
    {"to": "influencers@cocokind.com",          "name": "Cocokind Team",           "greeting": "Hi Cocokind Team,",           "brand": "Cocokind"},
    {"to": "partnerships@experimentbeauty.com", "name": "Experiment Beauty Team",  "greeting": "Hi Experiment Beauty Team,",  "brand": "Experiment Beauty"},
    {"to": "pr@herbivorebotanicals.com",        "name": "Herbivore Botanicals Team","greeting": "Hi Herbivore Botanicals Team,","brand": "Herbivore Botanicals"},
    {"to": "influencers@summerfridays.com",     "name": "Summer Fridays Team",     "greeting": "Hi Summer Fridays Team,",     "brand": "Summer Fridays"},
    {"to": "pr@thrivecausemetics.com",          "name": "Thrive Causemetics Team", "greeting": "Hi Thrive Causemetics Team,", "brand": "Thrive Causemetics"},
    {"to": "brandpartnerships@meritbeauty.com", "name": "Merit Beauty Team",       "greeting": "Hi Merit Beauty Team,",       "brand": "Merit Beauty"},
    {"to": "pr@dermae.com",                     "name": "Derma-E Team",            "greeting": "Hi Derma-E Team,",            "brand": "Derma-E"},
    {"to": "partnerships@gisou.com",            "name": "Gisou Team",              "greeting": "Hi Gisou Team,",              "brand": "Gisou"},
    {"to": "pr@patternbeauty.com",              "name": "Pattern Beauty Team",     "greeting": "Hi Pattern Beauty Team,",     "brand": "Pattern Beauty"},
    {"to": "influencers@thehoneypot.co",        "name": "The Honey Pot Team",      "greeting": "Hi Honey Pot Team,",          "brand": "The Honey Pot"},
    {"to": "contact@rizoscurls.com",            "name": "Rizos Curls Team",        "greeting": "Hi Rizos Curls Team,",        "brand": "Rizos Curls"},
    {"to": "pr@glamnetic.com",                  "name": "Glamnetic Team",          "greeting": "Hi Glamnetic Team,",          "brand": "Glamnetic"},
    {"to": "influencers@livetinted.com",        "name": "Live Tinted Team",        "greeting": "Hi Live Tinted Team,",        "brand": "Live Tinted"},
    {"to": "creators@hauslabs.com",             "name": "Haus Labs Team",          "greeting": "Hi Haus Labs Team,",          "brand": "Haus Labs"},
    {"to": "marketing@jonesroadbeauty.com",     "name": "Jones Road Beauty Team",  "greeting": "Hi Jones Road Beauty Team,",  "brand": "Jones Road Beauty"},

    {"to": "partnerships@cymbiotika.com",       "name": "Cymbiotika Team",         "greeting": "Hi Cymbiotika Team,",         "brand": "Cymbiotika"},
    {"to": "influencers@moonjuice.com",         "name": "Moon Juice Team",         "greeting": "Hi Moon Juice Team,",         "brand": "Moon Juice"},
    {"to": "press@seed.com",                    "name": "Seed Health Team",        "greeting": "Hi Seed Team,",               "brand": "Seed"},
    {"to": "press@drinksanzo.com",              "name": "Sanzo Team",              "greeting": "Hi Sanzo Team,",              "brand": "Sanzo"},
    {"to": "info@partakefoods.com",             "name": "Partake Foods Team",      "greeting": "Hi Partake Foods Team,",      "brand": "Partake Foods"},
    {"to": "pr@skinnydipped.com",               "name": "Skinny Dipped Team",      "greeting": "Hi Skinny Dipped Team,",      "brand": "Skinny Dipped"},
    {"to": "goodday@brightland.co",             "name": "Brightland Team",         "greeting": "Hi Brightland Team,",         "brand": "Brightland"},
    {"to": "hi@chamberlaincoffee.com",          "name": "Chamberlain Coffee Team", "greeting": "Hi Chamberlain Coffee Team,", "brand": "Chamberlain Coffee"},
    {"to": "partnerships@setactive.co",         "name": "Set Active Team",         "greeting": "Hi Set Active Team,",         "brand": "Set Active"},
    {"to": "collabs@whitefoxboutique.com",      "name": "White Fox Boutique Team", "greeting": "Hi White Fox Team,",          "brand": "White Fox Boutique"},
    {"to": "collab@touchland.com",              "name": "Touchland Team",          "greeting": "Hi Touchland Team,",          "brand": "Touchland"},
    {"to": "partnerships@chillhouse.com",       "name": "Chillhouse Team",         "greeting": "Hi Chillhouse Team,",         "brand": "Chillhouse"},
    {"to": "partnerships@wildone.com",          "name": "Wild One Team",           "greeting": "Hi Wild One Team,",           "brand": "Wild One"},
    {"to": "friends@basksuncare.com",           "name": "Bask Suncare Team",       "greeting": "Hi Bask Suncare Team,",       "brand": "Bask Suncare"},
    {"to": "creator@ogee.com",                  "name": "Ogee Team",               "greeting": "Hi Ogee Team,",               "brand": "Ogee"},
    {"to": "partners@materialkitchen.com",      "name": "Material Kitchen Team",   "greeting": "Hi Material Kitchen Team,",   "brand": "Material Kitchen"},
    # Branch Basics -- follow up June 2027 (peyton@branchbasics.com)
    {"to": "marketing@pfcandleco.com",          "name": "P.F. Candle Co. Team",    "greeting": "Hi P.F. Candle Co. Team,",    "brand": "P.F. Candle Co."},
    {"to": "hello@medicube.us",                 "name": "Medicube Team",           "greeting": "Hi Medicube Team,",           "brand": "Medicube"},
    {"to": "marketing@owalalife.com",           "name": "Owala Team",              "greeting": "Hi Owala Team,",              "brand": "Owala"},
    {"to": "press@stanley1913.com",             "name": "Stanley Team",            "greeting": "Hi Stanley Team,",            "brand": "Stanley"},
    {"to": "pr@simplemodern.com",               "name": "Simple Modern Team",      "greeting": "Hi Simple Modern Team,",      "brand": "Simple Modern"},
    # --- ADDITIONAL DEC 31 SENDS ---
    {"to": "influencer@sheglam.com",            "name": "SHEGLAM Team",            "greeting": "Hi SHEGLAM Team,",            "brand": "SHEGLAM"},
    {"to": "support@elloproducts.com",          "name": "Ello Team",               "greeting": "Hello Ello Team,",            "brand": "Ello"},
    {"to": "yottoy@yottoy.com",                 "name": "YOTTOY Team",             "greeting": "Hi YOTTOY Team,",             "brand": "YOTTOY"},
    {"to": "essieDMI@mmlpr.com",                "name": "essie Team",              "greeting": "Hi essie Team,",              "brand": "essie"},
    {"to": "info@sweetjuly.com",                "name": "Sweet July Team",         "greeting": "Hi Sweet July Team,",         "brand": "Sweet July"},
    {"to": "info@linalily.com",                 "name": "Lina and Lily Team",      "greeting": "Hi Lina and Lily Team,",      "brand": "Lina and Lily"},
    {"to": "support@waydamin.com",              "name": "WAYDAMIN Team",           "greeting": "Hi WAYDAMIN Team,",           "brand": "WAYDAMIN"},
    # --- UK PLUS-SIZE FASHION (Dec 31) ---
    {"to": "collabs@snagtights.com",            "name": "Snag Team",               "greeting": "Hi Snag Team,",               "brand": "Snag"},
    {"to": "press@yoursclothing.co.uk",         "name": "Yours Clothing Team",     "greeting": "Hi Yours Clothing Team,",     "brand": "Yours Clothing"},
    {"to": "press@simplybe.co.uk",              "name": "Simply Be Team",          "greeting": "Hi Simply Be Team,",          "brand": "Simply Be"},
    {"to": "influencer@asos.com",               "name": "ASOS Curve Team",         "greeting": "Hi ASOS Curve Team,",         "brand": "ASOS Curve"},
    {"to": "press@riverisland.com",             "name": "River Island Plus Team",  "greeting": "Hi River Island Plus Team,",  "brand": "River Island Plus"},
    {"to": "press@ullapopken.com",              "name": "Ulla Popken Team",        "greeting": "Hi Ulla Popken Team,",        "brand": "Ulla Popken"},
    {"to": "affiliates@hotter.com",             "name": "Hotter Shoes Team",       "greeting": "Hi Hotter Shoes Team,",       "brand": "Hotter Shoes"},
    {"to": "press@evans.co.uk",                 "name": "Evans Team",              "greeting": "Hi Evans Team,",              "brand": "Evans"},
    # --- UK CREATOR BRANDS (Dec 31) ---
    {"to": "press@wearetala.com",               "name": "TALA Team",               "greeting": "Hi TALA Team,",               "brand": "TALA"},
    # Shreddy -- follow up June 2027 (hello@shreddy.com)
    {"to": "press@refybeauty.com",              "name": "REFY Team",               "greeting": "Hi REFY Team,",               "brand": "REFY"},
    {"to": "care@maebe.co.uk",                  "name": "Maebe Team",              "greeting": "Hi Maebe Team,",              "brand": "Maebe"},
    {"to": "partnerships@drinkprime.com",       "name": "PRIME Hydration Team",    "greeting": "Hi PRIME Hydration Team,",    "brand": "PRIME Hydration"},
    {"to": "hello@deliciouslyella.com",         "name": "Deliciously Ella Team",   "greeting": "Hi Deliciously Ella Team,",   "brand": "Deliciously Ella"},
    # --- INDIE BEAUTY BRANDS ---
    {"to": "pr@saltnewyork.com",                "name": "Salt New York Team",      "greeting": "Hi Salt New York Team,",      "brand": "Salt New York"},
    {"to": "INFO@BLENDBUNNYCOSMETICS.COM",      "name": "Blend Bunny Cosmetics Team","greeting": "Hi Blend Bunny Cosmetics Team,","brand": "Blend Bunny Cosmetics"},
    {"to": "support@sushyglow.com",             "name": "SushyGlow Cosmetics Team","greeting": "Hi SushyGlow Cosmetics Team,","brand": "SushyGlow Cosmetics"},
    {"to": "help@unearthlycosmetics.com",       "name": "Unearthly Cosmetics Team","greeting": "Hi Unearthly Cosmetics Team,","brand": "Unearthly Cosmetics"},
    {"to": "info@terramoonscosmetics.com",      "name": "Terra Moons Cosmetics Team","greeting": "Hi Terra Moons Cosmetics Team,","brand": "Terra Moons Cosmetics"},
    {"to": "naturium@laforce.nyc",              "name": "Naturium PR Team",        "greeting": "Hi Naturium Team,",           "brand": "Naturium"},
    {"to": "support@pinkybbeauty.com",          "name": "Pinky B Beauty Team",     "greeting": "Hi Pinky B Beauty Team,",     "brand": "Pinky B Beauty"},
    # --- EVENTS / HOSTING (Jan 1 sends) ---
    {"to": "allie.betti@alsac.stjude.org",      "name": "Allie Betti",             "greeting": "Hi Allie,",                   "brand": "St. Jude Gala"},
    # --- SUN CARE / SELF-TANNER ---
    {"to": "partnerships@lovingtan.com",         "name": "Loving Tan Team",         "greeting": "Hi Loving Tan Team,",         "brand": "Loving Tan"},
    {"to": "press@sttropeztan.com",             "name": "St. Tropez Team",         "greeting": "Hi St. Tropez Team,",         "brand": "St. Tropez"},
    {"to": "press@coola.com",                   "name": "COOLA Team",              "greeting": "Hi COOLA Team,",              "brand": "COOLA"},
    {"to": "hello@sunbum.com",                  "name": "Sun Bum Team",            "greeting": "Hi Sun Bum Team,",            "brand": "Sun Bum"},
    {"to": "partnerships@maelyscosmetics.com",  "name": "MAELYS Team",             "greeting": "Hi MAELYS Team,",             "brand": "MAELYS"},
    {"to": "press@dibsbeauty.com",              "name": "DIBS Beauty Team",        "greeting": "Hi DIBS Beauty Team,",        "brand": "DIBS Beauty"},
    {"to": "hello@cocoandeve.com",              "name": "Coco and Eve Team",       "greeting": "Hi Coco and Eve Team,",       "brand": "Coco and Eve"},
    {"to": "marketing@maono.com",               "name": "Maono Team",              "greeting": "Hi Maono Team,",              "brand": "Maono"},
    {"to": "ad-sales@libsyn.com",               "name": "Libsyn Team",             "greeting": "Hi Libsyn Team,",             "brand": "Libsyn"},
    {"to": "hannahl@ragan.com",                 "name": "Hannah",                  "greeting": "Hi Hannah,",                  "brand": "Ragan Communications"},
    {"to": "AlyssaS@ragan.com",                 "name": "Alyssa Smith",            "greeting": "Hi Alyssa,",                  "brand": "Ragan Communications"},
    {"to": "kimberlye@ragan.com",               "name": "Kimberly Egan",           "greeting": "Hi Kimberly,",                "brand": "Ragan Communications"},
    {"to": "support@podfestexpo.com",           "name": "Podfest Team",            "greeting": "Hi Podfest Team,",            "brand": "Podfest Expo"},
    # --- FOOD / ENTERTAINMENT / CORPORATE (sent by research agent Dec 31) ---
    {"to": "press@cinnabon.com",                "name": "Cinnabon Team",           "greeting": "Hi Cinnabon Team,",           "brand": "Cinnabon"},
    {"to": "press@gap.com",                     "name": "Gap Inc. Team",           "greeting": "Hi Gap Inc. Team,",           "brand": "Gap Inc."},
    {"to": "affiliates@shutterfly.com",         "name": "Shutterfly Team",         "greeting": "Hi Shutterfly Team,",         "brand": "Shutterfly"},
    {"to": "Jacob.Ron@Marriott.com",            "name": "Jacob Ron",               "greeting": "Hi Jacob,",                   "brand": "Marriott Bonvoy"},
    {"to": "PHPR@yum.com",                      "name": "Pizza Hut PR Team",       "greeting": "Hi Pizza Hut Team,",          "brand": "Pizza Hut"},
    {"to": "popeyes@abmc-us.com",               "name": "Popeyes Team",            "greeting": "Hi Popeyes Team,",            "brand": "Popeyes"},
    {"to": "MediaRelations@t-mobile.com",       "name": "T-Mobile Team",           "greeting": "Hi T-Mobile Team,",           "brand": "T-Mobile"},
    {"to": "SamsungMobilePR@edelman.com",       "name": "Samsung PR Team",         "greeting": "Hi Samsung Team,",            "brand": "Samsung"},
    {"to": "help@adoreme.com",                  "name": "Adore Me Team",           "greeting": "Hi Adore Me Team,",           "brand": "Adore Me"},
    {"to": "neighborservices@beekman1802.com",  "name": "Beekman 1802 Team",       "greeting": "Hi Beekman 1802 Team,",       "brand": "Beekman 1802"},
    {"to": "help@shapercult.com",               "name": "Shapercult Team",         "greeting": "Hi Shapercult Team,",         "brand": "Shapercult"},
    {"to": "influencer@awaytravel.com",          "name": "Away Team",               "greeting": "Hi Away Team,",               "brand": "Away"},
    {"to": "hello@graza.co",                    "name": "Graza Team",              "greeting": "Hi Graza Team,",              "brand": "Graza"},
    {"to": "info@liquid-iv.com",                "name": "Liquid IV Team",          "greeting": "Hi Liquid I.V. Team,",        "brand": "Liquid I.V."},
    {"to": "pr@slip.com",                       "name": "Slip PR Team",            "greeting": "Hi Slip Team,",               "brand": "Slip"},
    {"to": "press@thehomeedit.com",             "name": "The Home Edit Team",      "greeting": "Hi The Home Edit Team,",      "brand": "The Home Edit"},
    {"to": "hello@beatricevalenzuela.com",      "name": "Beatrice Valenzuela Team","greeting": "Hi Beatrice,",                "brand": "Beatrice Valenzuela"},
    {"to": "hello@witanddelight.com",           "name": "Wit and Delight Team",    "greeting": "Hi Wit and Delight Team,",    "brand": "Wit and Delight"},
    {"to": "info@candiceluter.com",             "name": "Candice Luter Team",      "greeting": "Hi Candice,",                 "brand": "Candice Luter Studio"},
    # --- FOUNDER BEAUTY BRANDS ---
    {"to": "influencer@onesizebeauty.com",      "name": "ONE/SIZE Team",           "greeting": "Hi ONE/SIZE Team,",           "brand": "ONE/SIZE"},
    {"to": "partnerships@povbeauty.com",         "name": "POV Beauty Team",         "greeting": "Hi POV Beauty Team,",         "brand": "POV Beauty"},
    {"to": "hello@rhodeskin.com",                "name": "Rhode Team",              "greeting": "Hi Rhode Team,",              "brand": "Rhode"},
    {"to": "support@sacheu.com",                 "name": "SACHEU Team",             "greeting": "Hi SACHEU Team,",             "brand": "SACHEU"},
    # --- FAUX FLORAL (Dec 31) ---
    {"to": "afloral@gen3marketing.com",         "name": "Afloral Team",            "greeting": "Hi Afloral Team,",            "brand": "Afloral"},
    {"to": "collaboration@lingsmoment.com",     "name": "Lings Moment Team",       "greeting": "Hi Lings Moment Team,",       "brand": "Ling's Moment"},
    {"to": "info@sbblooms.com",                 "name": "Something Borrowed Blooms Team","greeting": "Hi Something Borrowed Blooms Team,","brand": "Something Borrowed Blooms"},
    # --- PRESS-ON NAILS (Dec 31) ---
    {"to": "partnerships@pearlmanonails.com",   "name": "Pearlmano Team",          "greeting": "Hi Pearlmano Team,",          "brand": "Pearlmano"},
    {"to": "support@staticnails.com",           "name": "Static Nails Team",       "greeting": "Hi Static Nails Team,",       "brand": "Static Nails"},
    {"to": "hello@oliveandjune.com",            "name": "Olive and June Team",     "greeting": "Hi Olive and June Team,",     "brand": "Olive and June"},
    {"to": "help@impressbeauty.com",            "name": "imPRESS Team",            "greeting": "Hi imPRESS Team,",            "brand": "imPRESS"},
    {"to": "info@dashingdiva.com",              "name": "Dashing Diva Team",       "greeting": "Hi Dashing Diva Team,",       "brand": "Dashing Diva"},
    {"to": "info@paintlab.co",                  "name": "PaintLab Team",           "greeting": "Hi PaintLab Team,",           "brand": "PaintLab"},
    {"to": "hello@urbanstudionails.com",        "name": "Urban Studio Nails Team", "greeting": "Hi Urban Studio Nails Team,", "brand": "Urban Studio Nails"},
    {"to": "sandra@sogelly.com",                "name": "SO GELLY Team",           "greeting": "Hi SO GELLY Team,",           "brand": "SO GELLY"},
    {"to": "UNAGELLANAIL@OUTLOOK.COM",          "name": "UNA GELLA Team",          "greeting": "Hi UNA GELLA Team,",          "brand": "UNA GELLA"},
    {"to": "eclairenailstudios@gmail.com",      "name": "Eclaire Nail Studio Team","greeting": "Hi Eclaire Nail Studio Team,","brand": "Eclaire Nail Studio"},
    {"to": "support@pressies.com",              "name": "Pressies Team",           "greeting": "Hi Pressies Team,",           "brand": "Pressies"},
    # --- HAIR / ACCESSORIES (Dec 31) ---
    {"to": "marketing@graceeleyae.com",         "name": "Grace Eleyae Team",       "greeting": "Hi Grace Eleyae Team,",       "brand": "Grace Eleyae"},
    {"to": "support@glowbydaye.com",            "name": "Glow By Daye Team",       "greeting": "Hi Glow By Daye Team,",       "brand": "Glow By Daye"},
    {"to": "support@thewrap.life",              "name": "The Wrap Life Team",      "greeting": "Hi Wrap Life Team,",          "brand": "The Wrap Life"},
    {"to": "hereforyou@hairbrella.com",         "name": "Hairbrella Team",         "greeting": "Hi Hairbrella Team,",         "brand": "Hairbrella"},
    # TELETIES -- follow up June 2027 (info@teleties.com)
    {"to": "info@glitterbels.com",              "name": "Glitterbels Team",        "greeting": "Hi Glitterbels Team,",        "brand": "Glitterbels"},
    {"to": "peacecrown.d@gmail.com",            "name": "Peace Crownd Team",       "greeting": "Hi Peace Crown'd Team,",      "brand": "Peace Crown'd"},
    {"to": "hello@sassyhaircap.com",            "name": "Sassy Hair Cap Team",     "greeting": "Hi Sassy Hair Cap Team,",     "brand": "Sassy Hair Cap"},
    {"to": "contact@curlytwirlygirl.com",       "name": "Curly Twirly Girl Team",  "greeting": "Hi Curly Twirly Girl Team,",  "brand": "Curly Twirly Girl"},
    {"to": "hello@hiimachete.com",              "name": "MACHETE Team",            "greeting": "Hi MACHETE Team,",            "brand": "MACHETE"},
    {"to": "hello@shopchunks.com",              "name": "CHUNKS Team",             "greeting": "Hi CHUNKS Team,",             "brand": "CHUNKS"},
    {"to": "hello@babytress.com",               "name": "Baby Tress Team",         "greeting": "Hi Baby Tress Team,",         "brand": "Baby Tress"},
]

total = len(SENDS)
print(f"Jan 11 follow-up -- sending to {total} brands...", flush=True)

for i, s in enumerate(SENDS):
    body = build_body(s['greeting'], s['brand'])
    payload = {
        'sender': {'name': 'Danni Adams', 'email': 'partnerships@danniadams.me'},
        'to': [{'email': s['to'], 'name': s['name']}],
        'subject': 'Following Up -- Danni Adams / @AmaPoundCake',
        'htmlContent': body,
        'trackClick': False,
        'trackOpens': False,
    }
    r = requests.post(
        'https://api.brevo.com/v3/smtp/email',
        headers={'accept': 'application/json', 'content-type': 'application/json', 'api-key': API_KEY},
        json=payload,
        timeout=30
    )
    status = 'OK' if r.status_code in (200, 201) else f'FAILED {r.status_code}'
    print(f"[{i+1}/{total}] {s['brand']} -- {status}", flush=True)
    if r.status_code not in (200, 201):
        print(f"  Error: {r.text[:200]}", flush=True)
    if i < total - 1:
        delay = random.randint(90, 150)
        print(f"  Waiting {delay}s...", flush=True)
        time.sleep(delay)

print("Done.", flush=True)

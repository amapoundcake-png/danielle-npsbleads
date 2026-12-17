"""
Jan 5, 2027 resend -- all brand partnership outreach emails
Resends to every brand contacted in Dec 2026 as a touchpoint for 2027 campaigns.

Run from /home/user/danielle-npsbleads with:
  python3.13 resend_jan5.py
"""
import sys
import os
import logging

env_path = os.path.join(os.path.dirname(__file__), '.env')
if os.path.exists(env_path):
    with open(env_path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                k, v = line.split('=', 1)
                os.environ.setdefault(k.strip(), v.strip())

logging.basicConfig(level=logging.INFO, format='%(asctime)s  %(levelname)s  %(message)s', datefmt='%H:%M:%S')

from email_sender import send_email

DRIVE_LINK = "https://drive.google.com/file/d/1DyilsDpLQyjxY37XyDbhoyOkRe2X15hF/view?usp=share_link"
IG_LINK = "https://www.instagram.com/amapoundcake"


def sig():
    return (
        "Best,<br>"
        "Danni Adams<br>"
        f'<a href="{IG_LINK}">@amapoundcake</a><br>'
        "partnerships@danniadams.me"
    )


def p(text):
    lines = text.strip().split('\n\n')
    return ''.join(f'<p style="margin:0 0 14px 0;line-height:1.6">{l.strip().replace(chr(10), "<br>")}</p>' for l in lines)


def html_wrap(body_html):
    return f"""<html><body style="font-family:Arial,sans-serif;font-size:14px;color:#1a1a1a;max-width:600px;padding:20px">
{body_html}
</body></html>"""


def build_body(brand, personalization):
    return html_wrap(
        p("Hello,") +
        p(f"I'm Danni Adams, the creator behind Ama Pound Cake. I'm following up on my December outreach regarding paid creator partnership opportunities with {brand}.") +
        p("My platform reaches approximately 75,000 followers -- 74% women, ages 25 to 54, with a 4% engagement rate. I have television credits including The Jennifer Hudson Show, Tamron Hall, and national commercial campaigns for Sixt and T-Mobile. My editorial work has been featured in Vogue, British Vogue, Essence, and Ebony.") +
        p(personalization) +
        p("If your team is building out 2027 paid creator campaigns, I'd love to be part of that conversation.") +
        p(f'<a href="{DRIVE_LINK}">View my media kit here.</a>') +
        p(sig())
    )


SENDS = [
    # --- Wave 1 / Batch 1 ---
    {
        "org": "Caraway",
        "to": "partnerships@carawayhome.com",
        "note": "Caraway's cookware is built for people who cook with intention -- my audience is exactly that. I'd love to bring that authentic enthusiasm into a paid partnership."
    },
    {
        "org": "ColourPop",
        "to": "PR@colourpop.com",
        "note": "ColourPop has built something really loyal around accessible, high-quality color -- and my community is squarely in that audience. I'd love to explore a paid partnership."
    },
    {
        "org": "BH Cosmetics",
        "to": "pr@bhcosmetics.com",
        "note": "BH Cosmetics' commitment to inclusive, affordable beauty resonates with the community I've built. I'd love to explore a paid creator partnership."
    },
    # --- Wave 1 / Monday Dec 15 ---
    {
        "org": "Juvia's Place",
        "to": "affiliates@juviasplace.com",
        "note": "Juvia's Place has consistently shown up for representation in beauty in a way that feels genuine. My audience notices that, and I'd love to reflect it in a paid partnership."
    },
    {
        "org": "NYX Professional Makeup",
        "to": "info@nyxcosmetics.com",
        "note": "NYX has built a loyal community around bold, accessible beauty. The brand's range and my audience's appetite for creative color feel like a natural match for a paid partnership."
    },
    {
        "org": "OLIPOP",
        "to": "partnerships@drinkolipop.com",
        "note": "OLIPOP has done something remarkable -- made functional soda feel like a cultural moment. My audience is invested in both the wellness angle and the brand personality. I'd love to explore a paid partnership."
    },
    {
        "org": "Torrid",
        "to": "torrid@hunterpr.com",
        "note": "Torrid has consistently shown up for plus-size women who want fashion that actually fits and looks good. That's a conversation I'm part of every day. I'd love to build on that in a paid creator partnership."
    },
    # --- Wave 1 / Tuesday Dec 16 ---
    {
        "org": "SheaMoisture",
        "to": "sheamoisture@laforce.nyc",
        "note": "SheaMoisture has been part of real hair care conversations in my community for years. The brand's commitment to natural ingredients and inclusivity resonates deeply with my audience. I'd love to explore a paid partnership."
    },
    {
        "org": "Milani Cosmetics",
        "to": "emun@sequel-inc.com",
        "note": "Milani has built a strong following around professional-quality makeup at an accessible price. My audience appreciates that value proposition, and I'd love to explore a paid creator partnership."
    },
    {
        "org": "OUAI Haircare",
        "to": "phoebe@theouai.com",
        "note": "OUAI has built a lifestyle brand around haircare that people actually want on their shelves. The brand aesthetic and my audience's interest in elevated self-care feel like a natural fit."
    },
    {
        "org": "e.l.f. Beauty",
        "to": "corpcomms@elfbeauty.com",
        "note": "e.l.f. has demonstrated that clean, affordable beauty isn't a compromise -- it's a philosophy. My audience appreciates that positioning, and I'd love to explore a paid creator partnership."
    },
    {
        "org": "JCPenney (Ashley Graham)",
        "to": "jcpnews@jcp.com",
        "note": "The Ashley Graham x JCPenney collaboration speaks directly to my audience -- women who want fashion that actually fits and celebrates their bodies. I'd love to explore a paid creator partnership around that collection."
    },
    # --- Wave 1 / Wednesday Dec 17 ---
    {
        "org": "Magic Spoon",
        "to": "partnerships@magicspoon.com",
        "note": "Magic Spoon has made high-protein, low-carb cereal genuinely fun -- and my audience is into it. The nostalgia angle combined with clean nutrition is a natural conversation for my content."
    },
    {
        "org": "Daily Harvest",
        "to": "press@daily-harvest.com",
        "note": "Daily Harvest makes it easier to eat well without the prep time -- and that convenience, combined with quality, is exactly what my audience is looking for in their routines."
    },
    {
        "org": "Our Place",
        "to": "press@fromourplace.com",
        "note": "Our Place has built something beyond cookware -- it's a cultural brand around community and shared meals. That storytelling resonates with how I think about content, and I'd love to explore a paid partnership."
    },
    {
        "org": "Ruggable",
        "to": "ruggable@derris.com",
        "note": "Ruggable has solved a real problem in a beautiful way -- washable rugs that actually look good. My audience is invested in creating intentional spaces at home, and that makes this a natural partnership."
    },
    {
        "org": "Spindrift",
        "to": "media@drinkspindrift.com",
        "note": "Spindrift's real-fruit sparkling water has built a genuinely loyal following around clean refreshment. My audience responds to brands that do simple things exceptionally well."
    },
    # --- Wave 1 / Thursday Dec 18 ---
    {
        "org": "Poppi",
        "to": "natalie@solcomms.co",
        "note": "Poppi has made prebiotic soda a cultural conversation, not just a health product. My audience is exactly that crossover of wellness-curious and culture-aware."
    },
    {
        "org": "Siete Foods",
        "to": "rachel@three-pr.com",
        "note": "Siete has built something remarkable -- grain-free Mexican-inspired foods that bring people together without compromise. My audience appreciates brands with a real story behind them."
    },
    {
        "org": "Good American",
        "to": "press@goodamerican.com",
        "note": "Good American's commitment to inclusive sizing and body-positive fashion resonates deeply with my community. I'd love to bring that authentic brand connection into a paid creator partnership."
    },
    {
        "org": "Camille Rose",
        "to": "press@camillerose.com",
        "note": "Camille Rose has built a loyal following in textured hair care with formulas that deliver real results. That audience overlaps significantly with mine, and I'd love to explore a paid partnership."
    },
    {
        "org": "Flamingo Estate",
        "to": "flamingo@dialoguenyc.com",
        "note": "Flamingo Estate has built something really compelling -- luxury home and body products with a farm-to-table philosophy. The brand's aesthetic and storytelling feel distinct, and I'd love to explore a paid partnership."
    },
    # --- Wave 1 / Friday Dec 19 ---
    {
        "org": "Uoma Beauty",
        "to": "press@uomabeauty.com",
        "note": "Uoma Beauty's commitment to Afro-centric beauty and radical inclusivity is something I talk about with real conviction. I'd love to bring that authentic enthusiasm into a paid creator partnership."
    },
    {
        "org": "Sakara Life",
        "to": "press@sakaralife.com",
        "note": "Sakara Life has built a brand around nutrition as transformation -- and that philosophy resonates with my audience of women who are investing in their whole health."
    },
    {
        "org": "Fly By Jing",
        "to": "flybyjing@isetta.co",
        "note": "Fly By Jing has built a genuinely distinct food brand -- real Sichuan flavors with a modern, storytelling-driven approach. My audience responds to brands with that kind of authenticity."
    },
    {
        "org": "Flamingo",
        "to": "press@shopflamingo.com",
        "note": "Flamingo's approach to body care -- clean, effective, design-forward at an accessible price -- resonates with my audience's investment in self-care that doesn't break the bank."
    },
    {
        "org": "Magic Spoon (influencers)",
        "to": "influencers@magicspoon.com",
        "note": "Magic Spoon has made high-protein, low-carb cereal genuinely fun -- and my audience is into it. I'd love to explore a paid creator partnership around the brand."
    },
    # --- Wave 2 / Monday ---
    {
        "org": "Sol de Janeiro",
        "to": "soldejaneiro@laforce.nyc",
        "note": "Sol de Janeiro has built a genuinely joyful body care brand -- the Brazilian Bum Bum Cream alone has become iconic. My audience loves that kind of confident, indulgent self-care."
    },
    {
        "org": "Glossier",
        "to": "press@glossier.com",
        "note": "Glossier built its brand on the idea that skin is good as it is -- and that philosophy resonates with my community in a real way. I'd love to explore a paid creator partnership."
    },
    {
        "org": "Charlotte Tilbury",
        "to": "Influencer@charlottetilbury.com",
        "note": "Charlotte Tilbury has created a brand around the idea that makeup is transformative and joyful -- not intimidating. That energy speaks directly to my audience, and I'd love to explore a paid partnership."
    },
    # --- Wave 2 / Tuesday ---
    {
        "org": "Drunk Elephant",
        "to": "press@drunkelephant.com",
        "note": "Drunk Elephant's clean-compatible philosophy and clinical results have built a genuinely devoted following. My audience is exactly that skincare-educated, results-focused consumer."
    },
    {
        "org": "Olaplex",
        "to": "pr@olaplex.com",
        "note": "Olaplex has become synonymous with bond repair and healthy hair in a way that's earned rather than marketed. My audience includes a lot of women who rely on it, and I'd love to explore a paid partnership."
    },
    {
        "org": "Urban Decay",
        "to": "urbandecay@mmlpr.com",
        "note": "Urban Decay has always stood for bold, unapologetic beauty -- and that energy is something my community responds to. The All Nighter setting spray is practically a staple. I'd love to explore a paid creator partnership."
    },
    # --- Wave 2 / Wednesday ---
    {
        "org": "Cantu",
        "to": "cantu@tractenberg.com",
        "note": "Cantu has built real credibility in the textured hair community -- affordable formulas that actually work. My audience is in that community, and I'd love to explore a paid creator partnership."
    },
    {
        "org": "Physicians Formula",
        "to": "PhysiciansFormula@Kaplow.com",
        "note": "Physicians Formula's clean, dermatologist-tested approach to makeup builds trust that my audience values. I'd love to explore a paid creator partnership."
    },
    {
        "org": "Ritual Vitamins",
        "to": "ritual@dreamday.la",
        "note": "Ritual has built a brand around transparency in supplements -- knowing exactly what's in your vitamins and why. That science-backed, honest approach resonates deeply with my audience."
    },
    # --- Wave 2 / Thursday ---
    {
        "org": "Carol's Daughter",
        "to": "patricia.rappaport@civic-us.com",
        "note": "Carol's Daughter has been a cornerstone of the natural hair care movement. My audience has a deep relationship with the brand, and I'd love to bring that authentic connection into a paid partnership."
    },
    {
        "org": "True Religion",
        "to": "fkane@bcg-pr.com",
        "note": "True Religion has evolved from denim staple to full lifestyle brand -- and that evolution resonates with an audience that grew up with the brand and is rediscovering it now. I'd love to explore a paid creator partnership."
    },
    {
        "org": "Premier Protein",
        "to": "kzibell@hunterpr.com",
        "note": "Premier Protein has made high-quality protein shakes genuinely convenient and tasty -- and my audience of active women is exactly that customer. I'd love to explore a paid creator partnership."
    },
    # --- Wave 3 / Monday ---
    {
        "org": "Naturium",
        "to": "influencers-naturium@elfbeauty.com",
        "note": "Naturium's biocompatible, ingredient-forward approach to skincare is exactly what my audience is looking for. The Niacinamide and Vitamin C serums are already on my radar, and I'd love to build on that in a paid partnership."
    },
    {
        "org": "Lancôme",
        "to": "PR_Lancome@abmc-us.com",
        "note": "Lancôme occupies a space in beauty that's about aspiration and accessibility at the same time -- that tension is something my audience feels deeply. I'd love to explore a paid creator partnership."
    },
    # --- Wave 3 / Tuesday ---
    {
        "org": "TIRTIR",
        "to": "413708@email4pr.com",
        "note": "TIRTIR's cushion foundation has become one of the most talked-about products in the K-beauty space -- my audience is part of that conversation, and I'd love to bring it into a paid partnership."
    },
    {
        "org": "Glow Recipe",
        "to": "press@glowrecipe.com",
        "note": "Glow Recipe has built a genuinely distinct brand around fruit-powered skincare with real personality. The Watermelon Glow and Plum Plump lines come up organically in my content. I'd love to explore a paid creator partnership."
    },
    {
        "org": "Benefit Cosmetics",
        "to": "jmitchell@benefitcosmetics.com",
        "note": "Benefit has built a brand that makes beauty feel fun again -- the Gimme Brow and Hoola bronzer are classics for a reason. My audience loves that energy, and I'd love to explore a paid partnership."
    },
    # --- Wave 3 / Wednesday ---
    {
        "org": "Rare Beauty",
        "to": "hello@rarebeauty.com",
        "note": "Rare Beauty has built something genuinely meaningful -- Selena Gomez's vision for beauty that celebrates authenticity and mental wellness. My audience connects with that message, and I'd love to explore a paid creator partnership."
    },
    {
        "org": "Tower 28",
        "to": "press@tower28beauty.com",
        "note": "Tower 28's clean, sensitive-skin-safe formulas have built real trust in a market full of claims. My audience includes a lot of women navigating sensitive skin, and I'd love to explore a paid partnership."
    },
    {
        "org": "StriVectin",
        "to": "Strivectin@5wpr.com",
        "note": "StriVectin's science-backed approach to anti-aging has built real credibility with the audience that cares most about results. That consumer is well-represented in my community, and I'd love to explore a paid partnership."
    },
    # --- Wave 3 / Thursday ---
    {
        "org": "Clarins",
        "to": "lucas.petry@clarins.com",
        "note": "Clarins has decades of credibility in skincare -- plant-powered formulas with real efficacy. My audience includes women who invest in skincare that lasts, and I'd love to explore a paid creator partnership."
    },
    {
        "org": "Anastasia Beverly Hills",
        "to": "info@anastasiabeverlyhills.com",
        "note": "Anastasia Beverly Hills set the standard for brow products and has built a loyal following in complexion and color as well. My audience has a deep relationship with the brand, and I'd love to explore a paid partnership."
    },
    {
        "org": "Fenty Beauty",
        "to": "press@fentybeauty.com",
        "note": "Fenty Beauty set the standard for inclusive beauty -- not as a marketing move but as a foundation. My audience includes a large percentage of women who have been vocal supporters since launch, and I'd love to explore a paid creator partnership."
    },
    # --- New Batch A ---
    {
        "org": "Peach & Lily",
        "to": "peaches@peachandlily.com",
        "note": "Peach & Lily's K-beauty innovation made accessible resonates deeply with my audience. The Glass Skin Refining Serum has come up in my community organically, and I'd love to bring that into a paid partnership."
    },
    {
        "org": "OLEHENRIKSEN",
        "to": "OLE@tractenberg.com",
        "note": "OLEHENRIKSEN's clean, results-driven skincare has real personality behind it. The Truth Serum and Glow2OH are products I talk about genuinely, and I'd love to explore a paid creator partnership."
    },
    {
        "org": "Philosophy",
        "to": "philosophypr@cotyinc.com",
        "note": "Philosophy has always occupied a specific space -- skincare that feels thoughtful and accessible at the same time. The brand story around hope and kindness resonates with the values I bring to my own platform."
    },
    {
        "org": "Farmacy Beauty",
        "to": "influencer@farmacybeauty.com",
        "note": "Farmacy's clean-meets-clinical approach is exactly what my audience responds to. The Green Clean Cleansing Balm and Honey Halo are consistent community favorites, and I'd love to explore a paid partnership."
    },
    {
        "org": "Good Molecules",
        "to": "pr@goodmolecules.com",
        "note": "Good Molecules has built a loyal, ingredient-aware fanbase around accessible, transparent formulas. The Discoloration Correcting Serum and Niacinamide Toner come up constantly in my skincare conversations."
    },
    # --- New Batch B ---
    {
        "org": "Bubble Skincare",
        "to": "press@hellobubble.com",
        "note": "Bubble's clean, clinically-backed skincare has built impressive community loyalty. The Slam Dunk Moisturizer and Day Dream SPF have both made it into my actual routine, and I'd love to explore a paid partnership."
    },
    {
        "org": "Starface",
        "to": "influencers@starfaceworld.com",
        "note": "Starface turned a skincare essential into a cultural moment. The Hydro-Stars are practically iconic, and my audience -- bold, confident, not afraid of a fun product -- is exactly the right fit."
    },
    {
        "org": "OSEA Malibu",
        "to": "pr@oseamalibu.com",
        "note": "OSEA's sustainable, seaweed-based skincare with serious results resonates with what my audience wants. The Ocean Cleansing Milk and Undaria Algae Body Oil are favorites in my community."
    },
    {
        "org": "Saltair",
        "to": "jpj@lion-viprelations.com",
        "note": "Saltair's elevated body care at an accessible price point speaks directly to my audience. The body washes and serums have come up in my community in a really organic way."
    },
    {
        "org": "VOESH",
        "to": "influencer@voesh.com",
        "note": "VOESH's vegan, clean-formula pedicure and body care products are exactly the kind of elevated self-care my audience is invested in. The pedi-in-a-box concept is genuinely unique."
    },
    # --- New Batch C ---
    {
        "org": "Bath & Body Works",
        "to": "Communications@bbw.com",
        "note": "Bath & Body Works has a genuinely loyal following, and I'm part of it. The seasonal candle and body care launches are consistent moments in my community -- my audience shops here and comes back every season."
    },
    {
        "org": "La Roche-Posay",
        "to": "larocheposay@purplepr.com",
        "note": "La Roche-Posay has built exceptional credibility as a dermatologist-trusted brand. The Toleriane Hydrating Gentle Cleanser and Effaclar products have come up organically in my skincare conversations."
    },
    {
        "org": "Kitsch",
        "to": "PR@mykitsch.com",
        "note": "Kitsch has become a go-to for hair accessories and self-care essentials that feel both elevated and affordable. The brand's aesthetic and audience alignment with mine is strong."
    },
    {
        "org": "BYOMA",
        "to": "Byoma@chasencreative.com",
        "note": "BYOMA has done something smart -- barrier-focused skincare at a price that makes the conversation accessible. The microbiome angle is exactly what my skincare-aware community is tracking right now."
    },
    {
        "org": "Morphe",
        "to": "influencer@morphe.com",
        "note": "Morphe and I have a history -- I've worked with the brand before, and the community I've built is exactly the audience Morphe speaks to. I'd love to revisit that partnership in a paid capacity for 2027."
    },
    # --- New Batch D ---
    {
        "org": "Alpine Butterfly Swim",
        "to": "heybabe@alpinebutterflyswim.com",
        "note": "Alpine Butterfly Swim has been on my radar for a while -- I appreciate what the brand is doing around size-inclusive swimwear with real style. I've worked with Alpine Butterfly Swim before and would love to revisit that in a paid capacity."
    },
    {
        "org": "Universal Standard",
        "to": "us@universalstandard.net",
        "note": "Universal Standard's commitment to true size inclusivity -- not just extended sizing as an afterthought -- is something I talk about with genuine conviction. I'd love to explore a paid creator partnership."
    },
    {
        "org": "Calm",
        "to": "influencers@calm.com",
        "note": "Calm has become synonymous with mental wellness in a way that feels earned. My audience includes women actively investing in their mental and physical wellbeing -- stress, sleep, and mindfulness come up organically in my content."
    },
    {
        "org": "MasterClass",
        "to": "partnerships@masterclass.com",
        "note": "MasterClass aligns naturally with the community I've built -- women who are investing in themselves, their careers, and their creative lives. The platform's aspirational positioning and my audience's drive toward growth feel like a genuine fit."
    },
    {
        "org": "Parachute Home",
        "to": "press@parachutehome.com",
        "note": "Parachute has built a compelling brand around the idea that your home should feel as good as it looks. My audience is invested in creating intentional spaces at home, and that aesthetic and value alignment feels natural."
    },
    # --- New Batch E ---
    {
        "org": "Bobbi Brown",
        "to": "pr@bobbibrown.com",
        "note": "Bobbi Brown has always stood for makeup that enhances rather than masks -- real, skin-first beauty. That philosophy resonates deeply with my community, and I'd love to explore a paid creator partnership."
    },
    {
        "org": "REM Beauty",
        "to": "info@rembeauty.com",
        "note": "REM Beauty's creative vision and formulas that actually deliver feel distinct in a crowded market. My audience is exactly the kind of beauty-forward consumer who notices that, and I'd love to explore a paid partnership."
    },
    {
        "org": "Fenty Beauty",
        "to": "pr@fentybeauty.com",
        "note": "Fenty Beauty set the standard for inclusive beauty from day one. My audience has been vocal supporters since launch, and I'd love to continue building on that authentic brand connection in a paid capacity."
    },
    {
        "org": "Tarte Cosmetics",
        "to": "social@tarte.com",
        "note": "Tarte's high-performance, natural formulas have built a loyal community that overlaps significantly with mine. The Shape Tape foundation and Amazonian Clay products come up in real conversations in my community."
    },
    {
        "org": "Estee Lauder",
        "to": "mediarequests@estee.com",
        "note": "Estee Lauder occupies a unique space -- heritage, credibility, and aspiration all at once. My audience includes women who invest in skin health and beauty that lasts, and I'd love to explore a paid creator partnership."
    },
    {
        "org": "Golde",
        "to": "hello@golde.co",
        "note": "Golde has carved out a really distinct space -- superfood wellness that's approachable, beautiful, and actually enjoyable. The Coconut Collagen Boost and Cacao Turmeric Latte mix come up in conversations my audience is already having."
    },
    {
        "org": "amika",
        "to": "pr@loveamika.com",
        "note": "amika has built a genuinely cool haircare brand that works and looks good. The perk up dry shampoo and normcore shampoo are consistent community favorites, and I'd love to explore a paid creator partnership."
    },
    {
        "org": "Made In Cookware",
        "to": "hello@madeincookware.com",
        "note": "Made In has positioned itself well in the cookware space -- professional quality, honest pricing, a real brand story. My audience is invested in building intentional kitchens, and I'd love to explore a paid partnership."
    },
    {
        "org": "Skillshare",
        "to": "skillshare@dmipartners.com",
        "note": "Skillshare's platform is built around creative growth and professional development -- exactly what my audience is invested in. Women who follow me are actively building skills, careers, and creative lives."
    },
    # --- TIRTIR direct contact ---
    {
        "org": "TIRTIR",
        "to": "info@tirtir.us",
        "note": "TIRTIR's cushion foundation has become one of the most talked-about products in K-beauty -- my audience is part of that conversation. I'd love to bring it into a paid creator partnership."
    },
]


def run():
    total = len(SENDS)
    print(f"Starting Jan 5 resend -- {total} brands")
    success = 0
    failed = 0

    for i, send in enumerate(SENDS, 1):
        org = send["org"]
        to = send["to"]
        note = send["note"]
        body = build_body(org, note)
        subject = "Paid Creator Partnership Inquiry -- Danni Adams / @amapoundcake"

        print(f"[{i}/{total}] Sending: {org}")
        try:
            result = send_email(
                to_address=to,
                subject=subject,
                body=body,
                profile="brand",
                is_html=True,
                respect_rate_limit=True,
                org=org
            )
            if result:
                success += 1
                print(f"  {org}: OK")
            else:
                failed += 1
                print(f"  {org}: FAILED")
        except Exception as e:
            failed += 1
            print(f"  {org}: ERROR -- {e}")

    print(f"\nResend complete: {success} sent, {failed} failed out of {total} total.")


if __name__ == "__main__":
    run()

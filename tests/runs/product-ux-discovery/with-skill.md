We start before any redesign, and before any diagnosis. Traffic without sales is a symptom, not yet a problem we can design against, and I will not guess at what is wrong.

I'm running the `product-ux-discovery` orchestrator skill. It works through five stages in a fixed order, with no stage skipped, and produces one Discovery Dossier in a `discovery/` folder:

1. `problem-framing-validation` — is the problem real, evidenced, and stated without a solution baked in?
2. `user-psychology-mapping` — what does your buyer think, doubt, and need, based on evidence rather than invented psychology?
3. `business-ux-strategy` — what do you promise, to whom, and what will you deliberately not do?
4. `psych-driven-journey-ia` — what journey and page structure carry that buyer to the main action?
5. `pre-build-ux-gate` — a PASS, PASS WITH RISKS, or FAIL verdict on the whole dossier before anything is built.

Every factual claim in the dossier carries an evidence label, and nothing is fabricated. If we reach the end with a passing verdict, I close with a one-page Build Handoff Brief that you hand to whoever redesigns the shop. I do not do the redesign inside this skill.

Before stage 1 can start, I need three inputs from you, and I gather missing ones by interview rather than guessing them. Here is where we stand:

- **What is being offered:** partly known. You sell handmade candles online. I still need the specifics: what kinds of candles, at roughly what prices, and sold where (your own site, a marketplace, or both)?
- **Who it is for, in one sentence:** missing. Who is the one buyer this shop most needs to serve? Not "anyone who likes candles", but the specific person, for example someone buying for their own home, or someone buying gifts.
- **The one main action you want from that person:** missing, and I will not assume it. Is it simply to buy a candle on the first visit, or is there a different single action you care about most?

So, to begin:

1. What exactly do you sell, and where do you sell it?
2. In one sentence, who is it for?
3. What is the one action that matters most when that person lands on a product page?

Once you answer those, I will set up the dossier index (`00-index.md`) with what you have told me, and then invoke `problem-framing-validation` by name as the first stage, where we dig into what actually happens when visitors leave without buying.

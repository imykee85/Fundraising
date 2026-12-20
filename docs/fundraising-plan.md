# Fundraising plan for our apps

This is a working plan, not a finished strategy. Fill in the open questions as we learn more.

## Goals

- Raise money for our apps through a mix of existing platforms and our own system.
- Keep one source of truth for campaigns, donors, and funds raised.
- Start with the lowest-effort channels, then build our own system where the platforms fall short.

## Track 1: Existing platforms (start here)

| Channel | Best for | Notes |
|---|---|---|
| Crowdfunding (Kickstarter, Indiegogo, Wefunder) | Launch, product pre-orders, equity | Fees and all-or-nothing rules apply |
| Donation/membership (Patreon, Ko-fi, Buy Me a Coffee) | Ongoing community support | Low setup, platform takes a cut |
| Grants and accelerators | Non-dilutive funding | Slow; needs a reusable pitch |
| Angel and VC outreach | Growth capital | Needs a deck and metrics |
| In-app purchases and subscriptions (RevenueCat, App Store, Google Play) | Revenue from users | Already in scope for mobile apps |

## Track 2: Our own system

Build only what the platforms cannot do for us, for example:

- A donation page per app, with Stripe Checkout or Payment Links.
- A donor record and receipt flow (email, tax receipts where needed).
- A campaign tracker: goal, deadline, funds raised, and progress.
- Reporting: one dashboard that combines all channels.

## Decisions so far

- **App:** Eclipse (confirm whether this means Eclipse Studio).
- **Reach:** Worldwide. We need multiple currencies, and tax receipt rules vary by country.
- **Funding types:** All of them: donations, pre-orders, equity, and grants.
- **Target:** About $1M total.
- **Deadline:** None. We raise on a rolling basis.
- **Stage:** Eclipse's product is fully built. The money is needed to run it (operations, hosting, team, marketing), not to build it. This makes it closer to a growth or operating round than a pre-seed round.

## What this changes

- Eclipse is built, but it still needs ongoing development: bug fixes, maintenance, and new features over time. The funds therefore cover three things: running the product, ongoing development, and growth.
- The deck's "use of funds" split (40% product and engineering) is out of date. It should be rebuilt around running costs, ongoing development and growth, with the development share sized from a real roadmap and budget.
- Pre-seed framing in the deck may not fit. Pitch it as funding to operate and grow a built product.
- We need the monthly running cost to calculate runway: how many months $1M covers.

## Implications and risks

- **Equity is the most regulated part.** Offering shares to the public is restricted by country, and US crowdfunding exemptions do not cover worldwide offers. Equity needs legal advice per country before any offer goes out, so we should start with donations, pre-orders, and grants.
- **$1M is large for donations alone.** Realistically it needs a mix: pre-orders or in-app revenue, a few grants or investors, and donations on top.
- **No deadline** means we can run a steady campaign instead of a launch-day push, but we need a clear way to measure progress toward $1M.

## Open questions

- Who owns the money and the donor data, and in which legal entity?
- Which countries do we exclude, if any, because of equity or sanctions rules?

## Next steps

1. Confirm the app name and whether it is Eclipse Studio.
2. Get legal input on equity and the entity structure before any equity offer.
3. Pick the first channels: a donation page, a pre-order or in-app offer, and grant applications.
4. Build a simple tracker for progress toward $1M, with donors and funds by channel and currency.

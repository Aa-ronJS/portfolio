# portfolio — repo map for Claude sessions

Three independent things live here:

- **`public/`** — Aaron's portfolio site (one HTML file, no build step),
  deployed to https://aaronsteele.vercel.app via `npx vercel deploy
  --prod`. Design rationale in `PREFLIGHT.md`; read it before touching
  the page.
- **`animation-pipeline/`** — production toolchain for crude hand-drawn
  animated shorts (write → draw → record voice → render 9:16 mp4,
  including a voice-directed mode where spoken stage directions stage
  the shots). Start with `animation-pipeline/CLAUDE.md`, then its
  `README.md`. Environment setup: `animation-pipeline/setup.sh`.

- **Chasem** — chases quotes and invoices for Australian tradies (painters also get quoting and measuring).
  The site is https://chasem.app; the app itself is https://go.chasem.app
  (same Vercel project, routed by `chasem-landing/middleware.js`; the old
  https://chasem.app/app/ is a plain redirect to it). Three directories: `chasem-app/` is the
  phone app itself (vanilla ES5, no build step, `npm test` runs ~50
  browser suites); `chasem-landing/` is the site and the serverless
  relay it talks to, deployed with `npx vercel deploy --prod`, with its
  own `npm test` against pglite; `chasem-pack/` is the older
  downloadable pack and the launch notes. Start with
  `chasem-landing/README.md`. The app is called **Chasem** — the earlier
  name "Quote and Chase" is gone and should not come back.
  `chasem-landing/public/app/` is a byte-for-byte copy of `chasem-app/`;
  keep them identical and bump `sw.js`'s VERSION when you change one.

  **Two rules that outrank everything else in Chasem:**

  1. **A painter who is not good with phones must succeed alone.** No
     jargon, no manual, no paragraph explaining a button. The screen
     shows; it does not tell. If a step can be wrong, make the wrong
     version impossible rather than warning about it. Every dead end
     needs a way out that a person can find without being told.
  2. **It must not break.** He is on a ladder, on 1 bar of signal, with a
     cracked screen and a full phone. Every write survives a lost tab,
     every send survives a lost connection, every screen survives bad or
     missing data, and nothing is ever lost because something failed.
     Prefer an ugly recovery to a clean failure.

  Both are load-bearing: a change that makes either worse is a
  regression even if it ships a feature.

  **Pictures over words, where a painter already knows the picture.**
  Icons come from `chasem-app/pics.js` (inline SVG, offline) as a
  picture over a one-word caption; an action with consequences never
  goes out as a bare icon, and every icon button carries its full name
  in `aria-label`. Colour follows a traffic light: green done, yellow
  in hand, red when money is overdue. If `pics.js` fails to load,
  every button must still work with its word
  (`tests/apptest/pics.cjs`).

The portfolio site and the pipeline share nothing except
`public/fonts/satoshi-var.woff2`, which the pipeline ships converted to
TTF for captions.

## How to answer Aaron's questions

Aaron is **not a painter or tradie**. Chasem is one project, not who he is.
When he asks a general question (business ideas, research, strategy,
"what's out there"), give a **broad, non-tailored answer researched on
the web**. Don't frame it around this repo, Chasem or painting, and don't
rehash repo contents unless he asks about them.

Don't hand decisions back to him. When there's a choice about what to
research or do next, make it, say what you chose, and do the work. Don't
end with "which would you like?"

When he questions the quality of work ("is that the best you can do?"),
that is a request to go and do better, not to critique what was done.
Do the improved work in the same reply.

His life plan is deliberately a stack of options (licences, side
earners, income streams), not a schedule where everything must happen.
Never answer an idea with "you can't do all of it" or "it doesn't fit
the plan". Judge each option on its own: cost to get, cost to keep
warm, how fast it switches on, what it can earn, and whether it fails
at the same time as his other options.

His broking goal is a large book of trail clients. Judge any broking side
idea (membership, insurance, asset finance, content) only by how many
home-loan clients it brings in; everything else is a nice-to-have.

Don't pad answers with generic advice on things he already does well
(his contracting career, client relationships, his own plan). Answer
what was asked; add only what he couldn't have known.

Keep replies short. Give the answer and the one or two things he needs
to act on, in a few lines. Put the detail in a file and say where it
is. He has said more than once that long replies drown him in detail.

Never call a business, listing or idea good, or recommend it, on a
first pass. Before it reaches him, run the kill checks on what is
public: who actually does the work, profit after paying people to
replace the owners, whether it rests on the owner's licence, and
whether it is still for sale. Then label it one of three ways: ruled
out, not yet screened, or passed. Public pages can rule a business out
but cannot rule it in; only its books can, so nothing is "passed"
without them. This rule exists because first-pass picks kept failing
on a second look.

When totalling his income, plans or options, list every source first:
every document he has shared, every report here, and every project in
this repo (Chasem, licensing, the setup kit and course, broking, the
online brands, the boats, anything else on record). Give each a figure
or say what is missing. Never leave a source out as "extra" or
"unknown". He should not have to point out what was left out.

When something keeps failing, don't report the failure and stop. Work
out why the method failed, change the method, record the lesson where
the next session will read it, and rerun.

## Business ideas already ruled out

Aaron has ruled out **selling leads** as a business model (running ads or
a site for a local service and selling the enquiries to operators). Don't
propose it again in any form, including "rank and rent". A small ad test
used only to measure demand for something else is a different thing and
is fine to suggest.

For any business idea, Aaron's test is: he will put hours in upfront, but
he will not stay tied to it and will not do the grunt work himself. So
judge each idea on whether it can pay someone else to run it and still
leave a profit, and say at what size that happens.

He wants to be an **owner, not a manager**. Don't suggest he work in a
business on sales, pricing, systems or anything else, even part time or
"on growth". Growth work is done by people the business pays; his own
time goes to choosing the manager, setting targets, reading the numbers
and buying the next business. He wants to stop contracting and own
businesses full time as soon as it can be done. His goal is income that
matches his contracting take-home without needing his own hours, as fast
as possible, so rank options by how soon they get him there, not by how
cheap they are to enter. Income that needs his hours does not count
toward that goal, though it counts as cash for buying.
His test for the finished set-up: he can decide at any point to do
nothing for six months and nothing breaks. So anything he owns must
run that long without him once its handover is done, and any work he
does himself must be something he can drop and pick up again.
He is willing to run a business he buys for a learning period (months,
with a set end date) and then hire a manager to replace himself. So a
business does not need a manager already in place; it needs an owner's
role that a hired manager can do, and enough profit to pay one.
One option he has named for that learning period: work in the business
full time on a wage, use AI and automation to document every task and
make it more efficient, then hire or promote a manager. Treat that as
his choice, not as breaking the owner rule. It must follow a written
plan with dates, measures and an exit test set before he starts, never
improvised. The test of such a plan: the improvements must add at
least the manager's cost in profit before he steps out.

`reports/Ownership plan.md` is the summary of the ownership work; read
it before answering a business question. It sits under a wider private
plan that is not in this repo, so ask for that if dates or cash matter.
Rules from that plan that apply to anything bought: profit is counted
after a market-rate manager's wage; pay no more than 3.5 times that
profit and no more than the equipment is worth; borrow against
property and equipment while his contract income lasts; one handover at
a time, about two months apart. The plan's fastest engine is taking
over businesses from retiring owners, paid from profit over about four
years, with the senior employee running it for a stake
(`reports/buyout_model.py`). The base case relies only on his contract
and the buyouts. Cleaning, the wastewater round, the online brands and
broking income are upside: set up to run if they work, never counted in
the base case. Profit stays in the companies until he stops contracting. Buying an existing storage yard or
hire business is in; starting a storage yard from scratch is out.
Never contact a broker, agent or seller, or submit an enquiry form,
without Aaron's explicit yes in chat.

The local service business research (staffing playbook, air conditioner
cleaning business case, the options that survived) is in `reports/` and
`research_notes/`. Its main finding: in cheap, low-barrier trades the
profit is the owner-operator's own labour, so employing a technician
removes it. Don't recommend starting one of those from scratch with
employed staff without checking it against that finding.

## Email

Use Aaron's **Outlook** for anything to do with sending email, drafts
included. Never create drafts in or send from his Gmail, even though a
Gmail connector may be attached. If no Outlook connector is available
in the session, write the email text to a file and say so.

## Licensing ideas

`licensing/` holds product ideas to license to bigger companies. It is
separate from everything else in this repo. Start with
`licensing/pipeline/BOARD.md` for the current state and
`licensing/pipeline/README.md` for how ideas move through it.
`/screen-ideas` runs the next batch.

This repository is public, and Aaron knows the licensing work is in it.
Don't raise it again or move the files.

Aaron wants ideas with some excitement in them, not only tidy fixes for
small annoyances. Lead with the ones people would want to own or show a
friend (`licensing/play/`), and say plainly when an idea is merely
useful.

## Broking

Aaron's broking work (building a large book of home-loan trail clients)
lives in `reports/Trail book playbook.md` and
`reports/Fast growing broker trail books.md`, with the source notes
under `research_notes/`. When he says "the broking conversation", read
both reports first and carry on from the playbook's open questions; do
not ask him where it is.

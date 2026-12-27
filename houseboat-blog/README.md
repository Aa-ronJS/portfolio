# houseboat-blog

Static blog for the houseboat / debt-free living project. Plain HTML in
`public/`, one stylesheet, no build step. "Paid Off Afloat" is a working
name: change it with a find-and-replace across `public/`.

Not deployed yet. Before it goes live:

1. Create the signup form in Kit and replace `KIT_FORM_ID` in every page
   (the form posts `email_address` and a custom field `interest`).
2. Pick the name and domain.
3. Deploy from this directory: `npx vercel deploy --prod`.

`public/rules/index.html` makes legal claims. Each one links its official
source and the page carries a "checked" date. Recheck the sources and
update the date when editing. Two gaps are flagged in the text
(which Queensland waters need a living-on-board approval; whether
Victoria's 2024 Lake Eildon regulations limit time aboard). The Northern
Territory is not covered.

New posts: copy `public/rules/index.html` to `public/<slug>/index.html`,
keep the header, signup form and footer, and link it from the home page.

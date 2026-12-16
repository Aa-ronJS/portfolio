# Goodscoop pre-order test

One page that takes real money for a dog powder before any is made. The point is
to find out whether strangers will pay, for about $200, before anything else is
set up.

## Switching it on

Three fields at the top of `index.html`, in `CONFIG`:

1. `payLink.skin` and `payLink.gut`: a payment link for each version, $39,
   collecting a postal address. Until these are filled the button says
   "Opening soon" and takes no money.
2. `contact`: an email address buyers can write to.

Then put the folder online: `cd store/presale && npx vercel deploy --prod`.

The two versions are `/?v=skin` and `/?v=gut`.

## Ads

Equal spend on each version, $100 each, aimed at dog owners in Australia.

Skin
- Headline: One scoop a day for skin and coat
- Text: A daily powder you stir into dinner, made in Australia to support healthy
  skin and a soft coat. First batch is 200 tubs. Pre-order for $39, posted free.

Gut
- Headline: One scoop a day for a settled gut
- Text: A daily powder you stir into dinner, made in Australia to help maintain
  normal digestion. First batch is 200 tubs. Pre-order for $39, posted free.

Never say it stops, treats, cures or prevents anything.

## Pass mark

Five or more paid orders from the $200. That is $40 a customer, about the
benchmark for pet brands. The version with more orders is the product.

Fewer than two: refund everyone and try a different product on the same page.

## The promise being made

Every buyer is told: posted by 31 March 2027 or refunded automatically, ingredient
list emailed before the batch is made, cancel any time before posting. If the test
fails, every order is refunded.

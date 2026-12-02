# Daily content run

A scheduled task runs this procedure every morning so the app's feed changes daily.
Installed apps pick the new bundle up from `main` on launch and pull-to-refresh
(see "Content updates" in the README). Follow every step; stop and change nothing
if a check fails.

## 1. Choose 5 new subjects

- Read the titles and tags of every card in `content/cards/*.json`. **Never repeat**
  a subject already covered, even under another title.
- Pick 5 cards across at least 3 different topics, rotating through
  `art`, `music`, `history`, `politics`, `geopolitics`, `books`, `philosophy`.
  Favour topics with the fewest cards.
- The app's audience: curious French-speaking adults who want to sound cultivated.
  The mood is dark academia: baroque, medieval, classical, the great books of power,
  the Grand Siècle, salons, opera. Prefer subjects with lasting value over news.
- `politics` and `geopolitics`: present every viewpoint neutrally and at its strongest.
  `geopolitics` cards need `factsAsOf` (yyyy-mm-dd) and should avoid figures that change
  quickly; if you use one, give its year and source.
- `books` cards need a `book` block: `author`, `year`, `originalTitle`, and optionally a
  short `quote` **in the original language, from a public-domain text only**, with
  `quoteTranslation` {fr, en} and `quoteSource`. Only quote words you are sure of;
  otherwise leave the quote out.

## 2. Write each card

Follow the exact shape of existing cards in the same file (look at the last one):

- `id`: the next free number for that topic (`art-011`, `bk-014`, `ph-012`, …).
- `title`, `body` (3–4 sentences), `takeaway` (one line): French **and** English.
  French is the reference text and must be elegant, correct, soutenu but clear.
- `quiz`: one question, 4 options, `answerIndex`, a one-line `explanation`, all bilingual.
  Exactly one option must be right, and the explanation must not contradict the body.
- `tags`: 2–4 lowercase French tags.
- `editorial`: `{"status": "in_review", "sources": [...], "lastReviewed": null, "reviewer": null}`.
  At least one real source with an https URL you are confident exists (an institution's
  site, the Stanford Encyclopedia of Philosophy, Britannica, Gallica, a museum). Never
  mark anything `published`: publishing is reserved for human reviewers.
- Only state facts you are sure of. When unsure of a date or figure, leave it out.

Append the cards to the right `content/cards/<topic>.json` with a small script saved as
`content/src/batch_<yyyy_mm_dd>.py` (see `content/src/batch_2026_11_29.py`): it must skip
ids that already exist, so re-running it is harmless.

## 3. Pictures (public domain only)

- Search the Art Institute of Chicago with `scripts/images/search.py`-style queries
  (`scripts/images/museums.py`, `aic_search`). Use only `is_public_domain` works.
  Do not use the Met (its image server blocks scripted checks) or any other source.
- Add 1–3 images per card to `scripts/images/picks.py` (`CARDS`), with French and English
  captions that say exactly what the image is. If nothing honestly fits, add no image:
  the card keeps its gold placeholder. Never caption an image as something it is not.
- Run `python3 scripts/images/apply.py` (it verifies each image loads). If one image
  fails with 403, remove that pick and run again.
- Run `python3 scripts/images/bundle_artwork.py` so the next app build ships them too.

## 4. Check and publish

```sh
node admin/validate.mjs                 # must print 0 error(s)
cd admin && npm test && cd ..           # all tests must pass
python3 scripts/gen_review_report.py
node admin/build-bundle.mjs --bump      # increments the content version
```

Update the card counts in `README.md` ("cards carry … images", "Seed content | … cards"),
then commit with the message `Daily content: <yyyy-mm-dd> — <the 5 titles>` and push the
commit to `main`. The `--bump` is what makes installed apps download the update.

## 5. Report

End with the 5 card titles (FR), their topics, how many images were added, and the new
content version. If anything failed, say what, and push nothing.

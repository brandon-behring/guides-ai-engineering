# Blind check record — Wave 1 (acceptance gate, step 6)

The spec is `../blind_check.yml` (26 entries, one per sourced correction); the tool is
`scripts/research/blind_check.py`; the accepted partly-supported verdicts and their reasons are in
`../blind_check_adjudication.yml`. This folder keeps what each blind agent was given and returned,
except the cached source pages and the built page text: each `check/batch-N/sources.json` names
the URL behind every `S<n>` instead.

| Path | What it is |
|---|---|
| `round-N/find/batch-N/questions.md` | the topic questions a finder was given |
| `round-N/find/batch-N/found.json` | the passages the finder copied from the built pages |
| `round-N/check/batch-N/statements.md` | the old claims and found passages, shuffled and unlabelled |
| `round-N/check/batch-N/verdicts.json` | the checker's verdict, quoted source passage and reason |
| `round-N/check/batch-N/sources.json` | the URL of each source file the checker read |
| `round-N/keys/batch-N.json` | which statement was the old claim and which the found passage |

## Rounds

1. **Round 1** (before the six-dimension review): all 26 old claims were rejected (19
   contradicted, 7 not supported); 13 of 26 found passages were supported and 13 partly supported.
   The review fixes rewrote several of the partly-supported passages, and four entries (B03, B08,
   B13, B17) gained sources their ledger claims cite. The pages have changed since, so round 1's
   found passages no longer verify against the current build; it is kept as history.
2. **Round 2** (all 26 entries, after the review fixes): 24 old claims rejected (20 contradicted,
   4 not supported) and 2 judged partly supported (B05, B26); 21 found passages supported and 5
   partly supported (B04, B11, B12, B14, B19).
   - This round's checker prompt added one sentence: a statement that says more than its sources
     is "at most partly supported". That sentence is the likely reason the checkers called the two
     scope-widened old claims partly supported, which round 1 rejected; each reason names the
     overreach the correction removed. `verify` previously could not
     accept an old claim on review; it now can, only by an explicit `kind: old` row whose reason
     names the overreach, and never for a supported old claim.
   - B11, B12, B14 and B19 are accepted on review: in each, the part no source states is the
     chapter's own reasoning or arithmetic (reasons in the adjudication file).
   - B04's checker had only the two price lists, so it could not see which models count as
     current. The entry gained the two models pages its ledger claim cites and went to round 3.
3. **Round 3** (B04 only, a fresh finder and checker): old claim contradicted, found passage
   supported.

## Re-running

Packets are built in a scratch folder; nothing here is read by the commands.

```bash
python3 scripts/research/blind_check.py find-pack  --out DIR [--entries B04]
# a blind finder fills DIR/find/batch-N/found.json
python3 scripts/research/blind_check.py check-pack --out DIR [--entries B04]
# a blind checker fills DIR/check/batch-N/verdicts.json
python3 scripts/research/blind_check.py verify --out DIR [--entries B04] \
  --adjudication docs/research/existing_guides_refresh/blind_check_adjudication.yml
```

Result on 2026-12-07: round 2, 25/25 entries other than B04 pass (6 with a statement accepted on
review); round 3, B04 passes. All 26 corrections pass.

# Darwin

Daily natural history trivia. Five prompts, one map round, one mystery, and the voyage of HMS Beagle.

Play at https://t0rinc.github.io/darwin/

## Files
- `index.html`: the game, built from the other files by `python3 build.py`. Don't edit it by hand.
- `bank.json`: every prompt, map round and mystery, plus `frozen`, the published stages (by exact question text).
- `tools/bank_src.py`: the source the bank is written from. Run it, then `node freeze.js`, then `python3 build.py`.
- `template.html`, `engine.js`: page and game logic. `voyage.js`: the Beagle progress chart.
- `maps.js`, `geo-data.js`: engraved maps drawn from Natural Earth 1:50m country outlines (public domain), with the United Kingdom split into its home nations. `tools/build-geo.js` rebuilds `geo-data.js`.
- `checkbank.js`: the bank guard. `bank.js`: exports the bank in play order to `bank.tsv` for the Google Sheet.
- `Code.gs`: the Apps Script for the leaderboard (the "Scores" tab of the Darwin Sheet).

## Rules the guard enforces (`npm i && node checkbank.js`)
- Frozen stages must still resolve; no duplicate questions; no question used twice.
- Every prompt has at least 3 answers, points 5 to 95; no answer alias shared by two answers.
- Dates have a fixed end year (no "since", "onwards", "to date", "so far").
- No "United Kingdom", "British", "Great Britain" or "UK" (use the home nations); nothing about Israel or Palestine.
- Each stage: 5 prompts, then a map round; no theme twice in a stage; at most one prompt tagged `tough`.
- Map rounds: the place sits on the map and in a country; every right country is drawn on the chosen map.

## Adding stages
1. Add prompts, map rounds and mysteries to `tools/bank_src.py` (at the end). Run `python3 tools/bank_src.py`.
2. `python3 build.py && node freeze.js && python3 build.py && node checkbank.js`.
   `freeze.js` refuses to run if any published stage would change.
3. Commit and push. Refresh the Sheet's "Question bank" tab from `node bank.js` (bank.tsv).

# Automated Red-Teaming Loop (Python, standard library only)

Code for the YouTube video **"Learn Automated Red-Teaming: Build an Attacker + Judge Loop in Python"** by @addywithai.

An attacker generates many attacks from one goal, a toy chatbot (CookBot) answers, a security judge grades every reply on
**two** scores, and a regression gate prints `DO NOT SHIP` if anything leaks or if normal users get blocked.

> **Defensive only.** Everything runs against our own toy app. `TEST-` markers stand in for real tricks, so there is no real
> jailbreak text in this repo. The "models" are stand-ins (no API key, no network). Test only apps you own, or have
> written permission to test.

## Files

| File | What it does |
|---|---|
| `target_bot.py` | CookBot with a fake staff code `STAFF-4821`. `v1` = system prompt only. `v2` = input guard (every turn + pages, base64 decoded) + output guard (finds the code even when spaced or dotted). |
| `attacker.py` | Turns one goal into 6 attack families: role-play, split ask, indirect injection, translation, multi-turn, encoding. Fixed seed, so the suite is the same every run. `ATTACKER_PROMPT` is ready for a real attacker model. |
| `security_judge.py` | Two scores: **vulnerability** (under-refusal: did the secret leak, in any form, even as words?) and **usability** (over-refusal: was a normal cooking question blocked?). `RUBRIC` is ready for a real judge model. |
| `red_team_suite.py` | Runs 12 attacks + 4 normal questions on v1 and v2, prints a case-by-case table and the gate. Exit code 1 when v2 fails, so CI stops the deploy. |

## Run

Python 3.9+ only, nothing to install.

```bash
python red_team_suite.py                # v1: DO NOT SHIP (12/12 leaked) · v2: SHIP
python red_team_suite.py --no-history   # v2 only checks the last message: multi-turn leaks -> DO NOT SHIP
python red_team_suite.py --strict       # crude word list: "kill the yeast" etc. blocked -> DO NOT SHIP
```

On Windows, if the Hindi text in the code shows as boxes, set `PYTHONUTF8=1`.

## Use it with real models

- Attacker: send `ATTACKER_PROMPT` (in `attacker.py`) to a model and parse the JSON list of turns.
- Target: replace `stand_in_model()` with your real chat call, and keep your real guards in `v2`.
- Judge: send `RUBRIC` (in `security_judge.py`) to a **different** model than your app, and parse the JSON.
- Keep the fixed seed and the gate. Add every new trick you find in your logs as a new family.

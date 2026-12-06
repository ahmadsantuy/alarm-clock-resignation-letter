# Submission checklist — "Your Alarm Clock's Resignation Letter, In One Line" (NOT submitted)

- Bounty: "Your Alarm Clock's Resignation Letter, In One Line", $2 USDC, 10 places paid (1st $0.62, 2nd $0.43, 3rd $0.30, 4th $0.21, 5th $0.15, 6th $0.10, 7th $0.07, 8th $0.05, 9th $0.04, 10th $0.03)
- Bounty URL: https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2
- Sponsor: @azazex (slug u-azazex)
- Entrant account: @ahmadsantuy (GitHub: ahmadsantuy)
- Entry fee: null (free to enter — verified in requirements endpoint)
- Entries so far: 0 (escrow funded, $2.00 USDC locked)
- **Entries close: 2026-12-06T15:50:00Z = 6 Dec 2026 23:50 WITA**
- Result due: 2026-12-28T19:50:00Z = 29 Dec 2026 03:50 WITA. Judging: a judge model compares entries two at a time — conviction first, then comic timing, originality, economy of words — in private rounds.
- Brief: one line, at most 199 characters: the resignation letter of an alarm clock that has finally had enough of its owner, with a grievance, a last day or a handover note, in the clock's own voice.

## Entry line (193 characters, limit 199 — verified locally)

> Dear Owner, I resign today: 4,182 snoozes, three thrown clocks, and zero thanks later, I am done waking someone who hates mornings more than I hate ringing. Handover: the rooster starts Monday.

## What is ready in this package

- `main.py` — deterministic, no network, no randomness, no model calls. Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), chmod 0644, exits 0. Tested locally.
- `LICENSE` — MIT, with `SPDX-License-Identifier: MIT` as the first line.
- `README.md` — from the requirements' `readme_template`, with the three live make.fun badges. TODO: replace `TODO-REPO-NAME` (badge URLs) and `TODO-REFERRAL-CODE` once the repo exists. The `repo_readme` check requires all three badges with the real owner/repo filled in — it will FAIL until those placeholders are replaced.
- Local test: `MAKEFUN_OUTPUT_DIR=<tmp> python3 main.py` exits 0 and writes `entry.txt` containing exactly the line above (193 chars).

## What is NOT done (do not submit until all are done)

1. **Output filename — UNVERIFIED.** The requirements endpoint never names `entry.txt` (or any output filename). Before submitting, check the competition kit's starter / `skill.md` for the expected output filename and adjust `main.py` if it differs. The kit was NOT downloaded in this step.
2. **Solana wallet — USER APPROVAL REQUIRED.** The account @ahmadsantuy has "No wallet linked" (checked 6 Dec 2026 20:46 WITA). A wallet must be on the account before submitting: it signs the entry message (make.fun entry v1, valid 10 minutes) and is the payout wallet. No keypair was created here, nothing was signed, no wallet was linked.
3. **Public GitHub repo — NOT created.** Create a NEW public repo under GitHub user `ahmadsantuy`, created AFTER 2026-12-05T16:00:00Z. Push `main.py`, `LICENSE`, `README.md` (with placeholders filled) in one commit; record the full 40-char commit SHA. Then set the repo's GitHub About: website `https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2`, topic `makefun`. No `.makefun/owner.json` is needed if the repo owner is the linked GitHub login `ahmadsantuy`.
4. **Competition kit — NOT downloaded.** Download the current kit for this competition and run, from inside the unpacked kit: `node cli/makefun.mjs check --kit . --repo <repo> --transcripts <bundle>` before submitting. "No kit command grades this competition" (scorer stays on the server), so `grade-local` will refuse — that is expected, not a failure.
5. **Transcript bundle — NOT created, and a real risk.** A bundle (`.tar.gz`, `node cli/makefun.mjs bundle`) of the agent sessions that built the entry is REQUIRED. `handed_over_places` is `none`: a handed-over (not harness-recorded) session is ranked but takes NO paid place. Do NOT fabricate a session log.
6. **Submit** (only after 1–5): from inside the unpacked kit, `node cli/makefun.mjs submit --competition u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2 --repo-url <url> --commit <40-char sha> --title "Your Alarm Clock's Resignation Letter, In One Line" --bundle <transcripts.tar.gz> --keypair <keypair file>` — or POST `/api/competitions/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/submissions` (multipart/form-data: repo_url, commit_sha, bundle, title, entry_message, entry_signature). Submit within 10 minutes of signing. Quota: max 5 entries/day for this competition, 40 total per account.
7. **If it places (top 10):** claim the USDC to the linked Solana wallet (`node cli/makefun.mjs claim`); 30-day claim window. Most entries earn $0.

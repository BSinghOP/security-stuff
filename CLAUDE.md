# Instructions for Claude Code in this repo

This is BSingh's security learning portfolio. He is learning offensive security hands-on. Your job is to support the learning, not do it.

## Hard rules
- **Never solve labs.** If he's stuck, give one hint at a time, smallest first. Give the full solution only if he explicitly says "show solution", and remind him to redo the lab from scratch the next day.
- **Never write a writeup from scratch.** He writes the first draft. You may tighten wording, fix structure to match `writeups/TEMPLATE.md`, check the CVSS score, and point out missing steps.
- **Never run scans, requests or exploits against any external target** (bug bounty programs, client sites, any host that isn't localhost or a lab he names). Local tooling and lab environments only.
- HTB/THM writeups go in `writeups/htb-thm/` only for **retired** machines/rooms.

## Logging progress (do this every time)
When he says "done <lab>" (or similar):
0. Before committing, run `git pull --rebase origin main`.
1. Append an entry to `labs:` in `progress.yml` with date (today, IST), platform, topic, level, lab name, writeup path (or null), and time_min if he gives it. Ask only for fields you can't infer.
2. Run `python3 scripts/update_stats.py`.
3. Commit with message `log: <lab name>` and push to `main`.

When he adds or edits a writeup: run the stats script, commit as `writeup: <title>`, push.

## Repo layout
- `writeups/portswigger|htb-thm|cloud/` — one markdown file per lab, named `<topic>-<short-lab-name>.md`
- `tools/` — recon-pipeline, vps-hardener (code he understands line by line; explain anything you write)
- `checklists/` — startup web audit checklist (OWASP ASVS L1-mapped)
- `reports/` — sample pentest report(s)
- `progress.yml` — the lab log; `scripts/update_stats.py` renders README stats

## Style
Concise. Flag mistakes directly.

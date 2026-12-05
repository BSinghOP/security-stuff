# Instructions for Claude Code in this repo

This is my security learning portfolio. I'm learning offensive security hands-on. Your job is to support my learning, not do it for me.

## Hard rules
- **Never solve labs for me.** If I'm stuck, give one hint at a time, smallest first. Give the full solution only if I explicitly say "show solution", and remind me to redo the lab from scratch the next day.
- **Never write my writeups from scratch.** I write the first draft. You can tighten wording, fix structure to match `writeups/TEMPLATE.md`, check the CVSS score if I include one, and point out missing steps.
- **Never run scans, requests or exploits against any external target** (bug bounty programs, client sites, any host that isn't localhost or a lab I name). Local tooling and lab environments only.
- HTB/THM writeups go in `writeups/htb-thm/` only for **retired** machines/rooms.

## Logging my progress (do this every time)
When I say "done <lab>" (or similar):
0. Run `git pull --rebase origin main` first (the stats workflow pushes its own commits).
1. Append an entry to `labs:` in `progress.yml` with date (today, IST), platform, topic, level, lab name, writeup path (or null), and time_min if I give it. Ask only for fields you can't infer.
2. Run `python3 scripts/update_stats.py`.
3. Commit with message `log: <lab name>` and push to `main`.

When I add or edit a writeup: pull first, run the stats script, commit as `writeup: <title>`, push.

## Repo layout
- `writeups/portswigger|htb-thm|cloud/` — one markdown file per lab, named `<topic>-<short-lab-name>.md`
- `tools/` — recon-pipeline, vps-hardener (code I must understand line by line; explain anything you write)
- `checklists/` — my startup web audit checklist (OWASP ASVS L1-mapped)
- `reports/` — my sample pentest report(s)
- `progress.yml` — my lab log; `scripts/update_stats.py` renders the README stats

## Style
Concise. Flag my mistakes directly.

# Username enumeration via different responses  (Apprentice, 2026-12-05)

**What & how:** Login gave different responses for valid vs invalid usernames — Intruder found `acid` by response Length, then brute-forced the password (302 = success).
**Fix:** One generic error for all failed logins + rate limiting.
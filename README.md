# Relay Zero

Offline eligibility and deadline digest. No network, no dependencies,
Python 3 standard library only.

Relay Zero reads a CSV queue of opportunities and prints a daily digest of
at most 3 actions that pass hard gates: trusted source, Nigeria eligible,
no KYC blocker, usable payout route, one-Android feasible, follower gate,
zero cost, enough time before deadline. Unknown eligibility fails closed.

## Run

```bash
python3 relay.py sample.csv --now "2026-12-21 11:30" --audit
```

Config in `config.json`: followers, daily budget minutes, buffer minutes.
CSV columns: id,title,kind,status,trusted,nigeria,kyc,payout,android,
min_followers,cost_ngn,minutes,deadline_wat,reward,action,url
Kind order: delivery, followup, pitch, fixed, bounty. Max 1 bounty per digest.

Built with Muse + Arena GPT Astra brainstorm/critique, 2026-12-21.
See PLAN.md for Day 3 / Day 7 kill gates.

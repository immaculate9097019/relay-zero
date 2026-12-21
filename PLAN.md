# Relay Zero v1.0 (Astra build, 2026-12-21)

Verdict from Arena GPT-6.3 Astra Medium + Max, after self-critique:
Do not build a Relay app/dashboard/DB. Run Relay Zero = existing Muse
discovery + existing Sheet/journal + one daily action message (max 3 actions,
max 5 active, max 1 bounty, zero spend, unknown eligibility fails closed).

Built and tested locally: relay.py (offline stdlib Python, no network),
config.json (251 followers, 90 min/day budget, 15 min buffer), queue.csv
seeded with Ordcraft, Decohere, Wizz, MMIX (rejected: untrusted/unverified
payout), Bitget. Sample run 2026-12-21 11:30 WAT produced 70m digest:
Ordcraft, Decohere, Bitget. Wizz skipped on schedule budget (60m record does
not fit after mints today; it is tomorrow's first action).

Gates:
- Day 3 20:00 WAT: setup <=45m, admin <=10m/day, acted >=2/3 digests,
  >=3 qualified, >=10 pitches, zero spent. Else shrink or kill.
- Day 7 20:00 WAT: 25-35 pitches, 10+ follow-ups, 2 samples,
  3-5 submissions, admin <=115m total, zero spent, plus >=NGN10,000 usable
  net OR 1 paid assignment OR 2 qualified buyer conversations.
  Points/airdrops/follower growth do not count.
- No feature development until Day 7. Software later only after 14 days use,
  >=10 eligible/week, >=70% completion, >=1 attributable paid outcome.

Time allocation (Astra): 40% client acquisition, 30% delivery/proof,
15% qualified bounties, 10% verification/admin, 5% audience, 0% Relay dev.
Offer to test: research-to-content microservice, NGN10,000-25,000 local /
$15-35 international pilot (experimental prices, Victor to approve).

Arena chat: https://arena.ai/c/01a29810-7bb9-7ade-af77-35f77df59f1f
Astra ZIP link returned 403; relay.py + config copied verbatim from report,
remaining Astra files (sample/tests/README) not retrieved, not needed.

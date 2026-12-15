# DigPay Points Ledger on Stellar (Testnet Prototype)

**Stellar Hacks: Full Orbit submission — built 15 December 2026, during the hackathon window.**

DigPay is a live financial-inclusion app from Indonesia (PT DIGPAY TEKNOLOGI
INDONESIA, founder Rizky Erlangga "Mr Elang"): users earn points in timed
sessions (up to 35 points per 4-hour session) and referrals, with a path to
merchant payments for people outside formal banking. It has an early live
community (54 registered users when this prototype was built) at
https://digpay.netlify.app

Today those points live in a central database — users must simply trust the
operator's balance. This prototype moves the points ledger onto Stellar so
every award and redemption is publicly verifiable, cheap, and auditable by
anyone, including the merchants who will one day accept the points.

## What it does

A classic Stellar asset, **`DGPT`** (DigPay Points, **testnet only** — not the
DIGP token, no market, never sold), with a fixed supply and a full
earn → redeem cycle:

1. Creates issuer / treasury / user / merchant accounts, funded free by Friendbot.
2. Treasury, user and merchant open trustlines for `DGPT`.
3. Issuer mints a fixed prototype supply of 10,000 DGPT to the treasury, then
   **locks its own master key (weight 0)** — supply can never grow after that.
4. Treasury awards the user **35 points for a full 4-hour session** (the live
   DigPay session cap) plus a **50-point referral bonus**, each payment
   carrying a human-readable memo (`digpay:session:35pts`, …).
5. The user **redeems 25 points at a merchant** account.
6. Writes `evidence.json` with public keys, transaction hashes and balances.
   Secret keys are generated in memory and never written to disk.

## Run it (one command)

```bash
pip install -r requirements.txt && python3 demo.py
```

Requires Python 3.10+ and internet access to Stellar testnet Horizon +
Friendbot. No environment variables, no secrets, no real funds: everything is
testnet and free. Each run creates fresh accounts and overwrites
`evidence.json`.

Verify the recorded run read-only against Horizon (no keys needed):

```bash
python3 verify.py
```

Unit tests for the points rules:

```bash
python3 -m unittest -v
```

## Verified testnet evidence (15 Dec 2026)

Asset `DGPT`, issuer `GBUDSX2XMMEF5PYKL2IMHTX4PZNJ2E4RLCEBPN5ZGBUYRT6TKWFLICCY`

| Step | Transaction hash | Ledger |
|---|---|---|
| Trustline treasury | `ead3df203e030d677d6929834d53168f47e64142ad2f459909c133fb7e837b29` | 6255373 |
| Trustline user | `16cea36247d3a2793f65cdd2852d1d194562b364984deaf82197d08156d7c9ee` | 6255374 |
| Trustline merchant | `94426008ff6daabec1f50b7aa02e7724b223c65a9184181de5e1afbb5578e00b` | 6255375 |
| Mint 10,000 DGPT → treasury | `4813167472e4aefeeba2803195b1fd041ec536b9a754fce008f4dfb9b5314129` | 6255376 |
| Lock issuer (fixed supply) | `0d4ec464aa41be331c25871067dda9ada6cacedbd0efe57123aee095967e4ae8` | 6255377 |
| Award session 35 pts → user | `03dd584d63a1abcdd07618f82ae541303859d9b14f27f6361c0558e6b9d224e2` | 6255378 |
| Award referral 50 pts → user | `4696a596cb3195c1d457c73658bc2e8b33d9f49fcd6cf3cbc1bc6fe19646128a` | 6255379 |
| Redeem 25 pts user → merchant | `4b0bfa95ccee77842b28e163fea4490d28d8c1519f3b83b9f908b8a8476ac7ba` | 6255380 |

Final balances: treasury 9,915 DGPT · user 60 DGPT · merchant 25 DGPT.
Explorer: https://stellar.expert/explorer/testnet/tx/<hash>
Full machine-readable record: [`evidence.json`](evidence.json), re-checkable
any time with `python3 verify.py`.

## Who it is for / market fit

Unbanked and underbanked earners in Indonesia who already use DigPay sessions
and referrals, and the small merchants who will accept points. A public,
fixed-supply points ledger removes the "trust our database" problem: users
can prove what they earned, merchants can prove what they received, and the
operator cannot silently inflate points — the issuer key is locked.

## Honest status / what is mocked

- **Prototype, testnet only.** No mainnet asset, no real value, points are
  not DIGP and are not sold anywhere.
- Accounts are ephemeral demo accounts; production would need user key
  custody/recovery design (e.g. passkey smart wallets), sponsored reserves
  so users never hold XLM, and anti-farming checks before awards.
- Session/referral amounts mirror DigPay's live rules in miniature
  (`points.py`, unit-tested); the live app itself is not connected to this
  ledger yet.
- Next steps if continued: Soroban contract for award rules with caps
  enforced on-chain, sponsored trustlines, merchant QR redemption flow.

## Files

- `demo.py` — end-to-end testnet demo (the one command above)
- `points.py` — DigPay session/referral points rules (pure logic)
- `test_points.py` — unit tests (4 tests)
- `verify.py` — read-only Horizon verification of `evidence.json`
- `evidence.json` — recorded testnet run (public keys + tx hashes only)

## Licence

MIT — see `LICENSE`.

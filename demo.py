#!/usr/bin/env python3
"""DigPay Points Ledger -- Stellar TESTNET prototype for Stellar Hacks: Full Orbit.

What it does, end to end, with fresh ephemeral testnet accounts:
  1. Creates issuer / treasury / user / merchant accounts, funded by Friendbot
     (free testnet XLM only -- no mainnet, no real funds, no fees paid by us).
  2. Issues a classic Stellar asset "DGPT" (DigPay Points, testnet only).
     Treasury, user and merchant open trustlines.
  3. Issuer mints a fixed prototype supply to the treasury, then locks its
     own master key (weight 0) so no more DGPT can ever be issued from it.
  4. Treasury awards the user points for a full 4-hour session (35 pts,
     the live DigPay session cap) and a referral bonus, each with a memo.
  5. The user redeems points at a merchant account (payment with memo).
  6. Prints and saves evidence.json: public keys, tx hashes, final balances.
     Secret keys are generated in memory and NEVER written to disk.

Run:  python3 demo.py
"""
import json
import sys
import time
import urllib.request

from stellar_sdk import Asset, Keypair, Network, Server, TransactionBuilder
from stellar_sdk.exceptions import NotFoundError

from points import referral_bonus, session_points

HORIZON = "https://horizon-testnet.stellar.org"
FRIENDBOT = "https://friendbot.stellar.org/?addr={}"
ASSET_CODE = "DGPT"
SUPPLY = "10000"


def fund(public_key: str) -> None:
    # Friendbot rejects the default urllib User-Agent with 403, and
    # occasionally drops connections -- retry a few times.
    last = None
    for attempt in range(4):
        req = urllib.request.Request(
            FRIENDBOT.format(public_key), headers={"User-Agent": "Mozilla/5.0"}
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                if r.status == 200:
                    return
                last = RuntimeError(f"friendbot status {r.status}")
        except Exception as e:  # noqa: BLE001 - retry any transient failure
            last = e
            # A 400 can mean the account was already funded by a prior attempt.
            try:
                req2 = urllib.request.Request(
                    f"{HORIZON}/accounts/{public_key}",
                    headers={"User-Agent": "Mozilla/5.0"},
                )
                with urllib.request.urlopen(req2, timeout=30) as r:
                    if r.status == 200:
                        return
            except Exception:  # noqa: BLE001
                pass
        time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"friendbot failed for {public_key}: {last}")


def submit(server: Server, source: Keypair, build_ops, memo: str) -> str:
    account = server.load_account(source.public_key)
    tx = TransactionBuilder(
        source_account=account,
        network_passphrase=Network.TESTNET_NETWORK_PASSPHRASE,
        base_fee=100,
    )
    build_ops(tx)
    tx.add_text_memo(memo[:28])
    envelope = tx.set_timeout(300).build()
    envelope.sign(source)
    resp = server.submit_transaction(envelope)
    return resp["hash"]


def balance(server: Server, public_key: str, asset: Asset) -> str:
    try:
        acct = server.accounts().account_id(public_key).call()
    except NotFoundError:
        return "0"
    for b in acct["balances"]:
        if b.get("asset_code") == asset.code and b.get("asset_issuer") == asset.issuer:
            return b["balance"]
    return "0"


def main() -> int:
    server = Server(HORIZON)
    issuer, treasury, user, merchant = (Keypair.random() for _ in range(4))
    roles = {"issuer": issuer, "treasury": treasury, "user": user, "merchant": merchant}
    for name, kp in roles.items():
        fund(kp.public_key)
        print(f"funded {name}: {kp.public_key}")

    dgpt = Asset(ASSET_CODE, issuer.public_key)
    txs = {}

    for name in ("treasury", "user", "merchant"):
        txs[f"trustline_{name}"] = submit(
            server, roles[name],
            lambda tx: tx.append_change_trust_op(asset=dgpt),
            f"digpay:trustline:{name}",
        )
        print(f"trustline {name}: {txs[f'trustline_{name}']}")

    txs["mint_to_treasury"] = submit(
        server, issuer,
        lambda tx: tx.append_payment_op(destination=treasury.public_key, asset=dgpt, amount=SUPPLY),
        "digpay:mint:fixed-supply",
    )
    print(f"mint {SUPPLY} DGPT -> treasury: {txs['mint_to_treasury']}")

    # Lock the issuer: master weight 0 => supply can never grow.
    txs["lock_issuer"] = submit(
        server, issuer,
        lambda tx: tx.append_set_options_op(master_weight=0),
        "digpay:lock-issuer",
    )
    print(f"issuer locked (fixed supply): {txs['lock_issuer']}")

    award = session_points(240)  # full 4-hour session = 35 pts (live DigPay cap)
    txs["award_session"] = submit(
        server, treasury,
        lambda tx: tx.append_payment_op(destination=user.public_key, asset=dgpt, amount=str(award)),
        f"digpay:session:{award}pts",
    )
    print(f"award session {award} pts -> user: {txs['award_session']}")

    bonus = referral_bonus(5)
    txs["award_referral"] = submit(
        server, treasury,
        lambda tx: tx.append_payment_op(destination=user.public_key, asset=dgpt, amount=str(bonus)),
        f"digpay:referral:{bonus}pts",
    )
    print(f"award referral {bonus} pts -> user: {txs['award_referral']}")

    redeem = 25
    txs["redeem_merchant"] = submit(
        server, user,
        lambda tx: tx.append_payment_op(destination=merchant.public_key, asset=dgpt, amount=str(redeem)),
        f"digpay:redeem:{redeem}pts",
    )
    print(f"redeem {redeem} pts user -> merchant: {txs['redeem_merchant']}")

    evidence = {
        "network": "stellar-testnet",
        "horizon": HORIZON,
        "asset": {"code": ASSET_CODE, "issuer": issuer.public_key, "fixed_supply": SUPPLY},
        "accounts": {name: kp.public_key for name, kp in roles.items()},
        "transactions": txs,
        "balances_dgpt": {name: balance(server, kp.public_key, dgpt) for name, kp in roles.items()},
        "explorer": "https://stellar.expert/explorer/testnet/tx/",
        "note": "Testnet prototype points only. Not DIGP, no market, never sold. Secret keys were ephemeral and are not stored.",
    }
    with open("evidence.json", "w") as f:
        json.dump(evidence, f, indent=2)
    print(json.dumps(evidence, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Read-only verification of evidence.json against Stellar testnet Horizon.

Usage: python3 verify.py [evidence.json]
Checks every transaction hash exists and succeeded, and prints live DGPT
balances for each account. No keys needed, nothing is signed or submitted.
"""
import json
import sys
import urllib.request

HORIZON = "https://horizon-testnet.stellar.org"


def get(path: str) -> dict:
    with urllib.request.urlopen(HORIZON + path, timeout=30) as r:
        return json.load(r)


def main() -> int:
    path = sys.argv[1] if len(sys.argv) > 1 else "evidence.json"
    ev = json.load(open(path))
    ok = True
    for name, tx_hash in ev["transactions"].items():
        tx = get(f"/transactions/{tx_hash}")
        status = "OK" if tx.get("successful") else "FAILED"
        ok &= bool(tx.get("successful"))
        print(f"{status} {name}: {tx_hash} ledger={tx.get('ledger')}")
    code, issuer = ev["asset"]["code"], ev["asset"]["issuer"]
    for name, pub in ev["accounts"].items():
        acct = get(f"/accounts/{pub}")
        bal = next(
            (b["balance"] for b in acct["balances"]
             if b.get("asset_code") == code and b.get("asset_issuer") == issuer),
            "0 (no trustline)",
        )
        print(f"balance {name}: {bal} {code}  {pub}")
    print("ALL TRANSACTIONS VERIFIED" if ok else "SOME TRANSACTIONS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

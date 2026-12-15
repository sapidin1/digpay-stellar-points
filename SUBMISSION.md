# Paket Submission — Stellar Hacks: Full Orbit (DoraHacks)

Status per 15 Des 2026 09:xx WIB: **SIAP SUBMIT, BELUM TERKIRIM.**
Blocker: submission hanya lewat DoraHacks (perlu sign-in akun) dan syarat repo
PUBLIK — keduanya butuh browser task induk + akun GitHub/DoraHacks Sa'id/Rizky.
Tidak ada fee. Deadline: **29 Des 2026 20:00 UTC = 30 Des 2026 03:00 WIB**
(sumber: halaman resmi via mirror; verifikasi ulang jam persis di DoraHacks
saat submit).

## Aturan terverifikasi (15 Des 2026)
- Pool $10.000 dibayar XLM, 10 pemenang: $3.000/$2.000/$1.250/$1.000/$750/5×$400.
- Submit 14–29 Des 2026, online, gratis, tema bebas, wajib jalan di Stellar
  testnet/mainnet + contract ID/tx hash.
- Repo publik (GitHub/GitLab/Bitbucket) + README jelas + instruksi jalan.
- Hanya kerja selama hackathon yang dinilai (modul ini dibangun 15 Des 2026).
- Penilaian /100: working product 30, innovation 25, market fit 25, code quality 20.
- Pemenang: KYC ID+selfie (Didit) + W-8BEN dalam 14 hari (payee Rizky/PT —
  siapkan sejak sekarang, jangan tunggu menang).
- Sumber: https://devgrantsdaily.com/items/2026-12-11-stellar-hacks-full-orbit/
  dan halaman resmi https://dorahacks.io/hackathon/stellar-hacks-full-orbit/rules
  (fetch teks ke DoraHacks ditolak 405; isi aturan konsisten di mirror
  moonhub/risein/hackathonradar/lumenloop — WAJIB baca ulang halaman resmi
  di browser sebelum klik submit).

## Langkah submit persis (browser task induk)
1. Buat repo publik GitHub (akun sapidin1) mis. `digpay-stellar-points`,
   push isi folder ini TANPA `.venv/` (sudah di .gitignore). Cek tidak ada
   secret key di repo (evidence.json hanya public key + tx hash).
2. Buka https://dorahacks.io/hackathon/stellar-hacks-full-orbit — sign-in
   (akun siapa = keputusan Sa'id; payee pemenang wajib KYC orang yang sama,
   sarankan Rizky sebagai Founder).
3. Register/join hackathon bila diminta, lalu Submit BUIDL/project, isi field
   dari teks siap-tempel di bawah, tempel URL repo publik.
4. Submit, screenshot konfirmasi + URL BUIDL, catat jam WIB.
5. Bila menang: KYC Didit + W-8BEN ≤14 hari; hadiah XLM ke wallet yang
   ditunjuk saat itu (jangan pakai alamat testnet demo).

## Teks siap tempel (Inggris, publik)

### Project name
DigPay Points Ledger on Stellar

### Tagline / one-liner
A fixed-supply, publicly verifiable points ledger on Stellar for DigPay's
financial-inclusion earners and merchants in Indonesia.

### Description
DigPay is a live financial-inclusion app from Indonesia (PT DIGPAY TEKNOLOGI
INDONESIA, founder Rizky Erlangga "Mr Elang", https://digpay.netlify.app):
users earn points in timed sessions (up to 35 points per 4-hour session) and
referrals, on a path to merchant payments for people outside formal banking.
Today those points sit in a central database users must blindly trust.

Built during this hackathon, this prototype moves the points ledger onto
Stellar testnet: a classic asset DGPT with a fixed 10,000-point supply whose
issuer key is locked (master weight 0) so points can never be silently
inflated. The demo runs the full cycle end to end — trustlines, mint to
treasury, issuer lock, a 35-point session award and 50-point referral bonus
with human-readable memos, and a 25-point merchant redemption — and records
every transaction hash in evidence.json, re-verifiable read-only against
Horizon with one command.

Honest status: testnet prototype with ephemeral demo accounts; points are
not a token for sale and carry no market. Next steps: on-chain award caps
(Soroban), sponsored reserves so users never hold XLM, merchant QR redemption.

### What runs on Stellar (tx hashes)
Asset DGPT, issuer GBUDSX2XMMEF5PYKL2IMHTX4PZNJ2E4RLCEBPN5ZGBUYRT6TKWFLICCY
(testnet). Mint: 4813167472e4aefeeba2803195b1fd041ec536b9a754fce008f4dfb9b5314129
Issuer lock: 0d4ec464aa41be331c25871067dda9ada6cacedbd0efe57123aee095967e4ae8
Session award 35 pts: 03dd584d63a1abcdd07618f82ae541303859d9b14f27f6361c0558e6b9d224e2
Referral award 50 pts: 4696a596cb3195c1d457c73658bc2e8b33d9f49fcd6cf3cbc1bc6fe19646128a
Merchant redemption 25 pts: 4b0bfa95ccee77842b28e163fea4490d28d8c1519f3b83b9f908b8a8476ac7ba
Explorer: https://stellar.expert/explorer/testnet/tx/<hash>

### How to run
pip install -r requirements.txt && python3 demo.py
(Python 3.10+, testnet only, free via Friendbot, no secrets/env vars.
Verify recorded run: python3 verify.py)

### Repo
<ISI URL REPO PUBLIK SETELAH PUSH — wajib sebelum submit>

### Demo video
Opsional menurut aturan. Belum dibuat; buat hanya bila Sa'id setuju
(screen-record terminal demo ±60 detik cukup).

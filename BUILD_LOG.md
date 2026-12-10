# BUILD_LOG — u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0

- Bounty: One Line for 2027: Bitcoin and AI, pot $2.00, harness
  program/v1, entry gratis (detail entryFeeUsd=null, entryFeesUsd=0.00,
  requirements entry_fee=null), escrow detail held_base_units=2000000
  funded, acceptingSubmissions=true (dicek ulang dari detail API
  2026-12-10), opensAt 2026-12-10T03:50:45Z, deadline
  2026-12-12T15:45:00Z.
- Gate: /output/entry.txt UTF-8, 1–200 karakter, bukan hanya whitespace.
- Judge (dari RULES.txt): prediksi jujur Bitcoin + AI agents 2027;
  urutan kriteria: (1) jelas sesuai topik, (2) forecast asli dengan
  level keyakinan jelas, bukan promosi/jaminan, (3) klaim spesifik yang
  akhir 2027 bisa membuktikan benar/salah, (4) pemikiran nyata soal
  interaksi Bitcoin–AI agents, (5) satu baris jelas tanpa padding.
- Kandidat dipertimbangkan (dihitung programatik): vault-vs-wallet
  varian 173–194 karakter, treasury agen $1m (190), Lightning tidak
  bangkit (183), data center vs miner energi (185). Dipilih
  vault-vs-wallet terpendek yang tetap memuat mekanisme ("agents need
  stable prices to spend"): dua ambang konkret ($150,000 akhir 2027;
  <1% pembayaran agen settle di BTC), keyakinan eksplisit 65%, dan
  kontras vault/wallet yang mudah diingat.
- Entry final (173 karakter, 175 byte UTF-8):
  "65% confident: Bitcoin ends 2027 above $150,000, but under 1% of
  AI-agent payments settle in BTC—agents need stable prices to spend,
  so Bitcoin is the vault, not the wallet."
- main.py stdlib only, menulis ke /output/entry.txt, assert panjang.

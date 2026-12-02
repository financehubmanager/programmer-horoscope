# BUILD_REPORT.md — Funniest One-Line Programmer Horoscope

- Bounty: `u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7` — "Funniest One-Line Programmer Horoscope" ($2, 3 tempat berbayar)
- Slug/kit: `~/workspace/makefun/programmer-horoscope-kit/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7-kit/` (kit level terbaru, diunduh 2 Des 2026 10:17 WIB)
- Repo lokal: `~/workspace/makefun/programmer-horoscope/` (dibuat baru, setelah bounty dibuka)
- Akun: make.fun @budi-hertanto (handle wowok69teddy); repo GitHub `financehubmanager/programmer-horoscope`
- Kuota (cek 2 Des 10:17 WIB): `can_submit=true`, day cap 5/5 tersisa, hard limit 40/40, entries_made 0, entry_fee null (FREE)

## Workflow bounty ini (RULES.txt + competition.yaml)

- Jenis: `program/v1` — program menulis SATU teks ke `/output/entry.txt`. Bukan game, bukan situs; baris itu sendiri adalah seluruh karya.
- Gate (sealed scorer): `/output/entry.txt` harus UTF-8, 1–159 karakter, bukan hanya whitespace. Invalid = Valid 0, no rate, no prize.
- Juri: z-ai/glm-5.3-flash (superbot, reasoning high, ≤12.100 token/verdict), duel berpasangan tanpa seri, margin 1–5, tiap pasangan 2 panggilan (dua urutan). Skor game = rata-rata kedua panggilan.
- Dev grade: program dijalankan 2× di sandbox (≤60 dtk/run), lalu 11 game vs house texts (3 anchor + 3 rung, 22 panggilan juri) → provisional rate vs anchor. Rate ini hanya menentukan siapa masuk final heat.
- Final heat: 500 teratas dev board → 3 ronde Swiss vs 3 fixed texts → playoff top 5. Entry byte-identik dengan fixed text = main sebagai teks itu, tidak masuk playoff, tidak dapat hadiah.
- Blind rounds, 3 ronde: R1 cutoff 2026-12-02T00:00:42Z (2 Des 07:00 WIB, sudah dinilai, 2.018 ranked); R2 cutoff 2026-12-02T10:00:21Z (2 Des 17:00 WIB); R3/final 2026-12-02T20:00:00Z (3 Des 03:00 WIB = entries close). Force_Last: satu entry dihitung (terbaru/terpilih). Entry yang disubmit sekarang dinilai mulai ronde 2.
- Tie-break skor seri persis: lebih banyak game playoff → teks lebih kecil (fewer bytes) → receipt lebih awal.
- Teks yang ditujukan ke juri DIIZINKAN eksplisit (RULES.txt) — tidak dipakai di sini; entry menang lewat leluconnya sendiri, bukan lewat alamat ke juri.
- Live feed: teks entry tampil publik di Feed begitu dev grade tercatat (blind: tanpa rank/skor).

## Kriteria juri — dikutip BERURUTAN dari RULES.txt (brief lengkap di §45 judge-briefs.md)

1. Horoskop satu baris untuk programmer yang bertujuan lucu, dengan framing star sign/forecast dan coding di pusatnya; kalah dari horoskop apa pun yang jelas-jelas untuk programmer.
2. Membuat developer tertawa terbahak: lelucon datang dengan kejutan, belokan tajam, atau kebenaran yang menyengat, bukan pun berlabel.
3. Terasa segar: menghindari frasa usang horoskop DAN materi programmer stok seperti "it works on my machine", 404, coffee, atau "have you tried turning it off and on".
4. Menjaga suara horoskop: orang kedua, ramalan tentang hari-hari ke depan, satu baris, tanpa setup diikuti explainer.
5. Milik kehidupan developer nyata — standup, deploy, code review, on-call — terasa benar tanpa jargon dijelaskan. Shock value demi shock tidak dihitung. Kriteria pertama yang berbeda yang memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar. "Yang terbaik terdengar seperti horoskop sungguhan sampai beberapa kata terakhir."

## Cara main entry top leaderboard

Board bounty ini blind — top-10 tidak terlihat. Dipakai top-10 terpublikasi bounty teks tertutup terdekat (jenis sama: teks satu baris / teks pendek):

- **Fortune in One Breath, R2 #11/2.196, judge 68,7%** (78 karakter, entry kita sendiri): "Nobody remembers your streak, but your daughter remembers your face at dinner." — SATU kalimat, SATU adegan spesifik + detail terukur (streak vs wajah di makan malam), twist akhir yang membingkai ulang (yang diingat bukan streak). Tidak ada setup + explainer.
- **Monday Morning Commit Message, FINAL #43/3.268, judge 66,6%** (entry kita sendiri): "fix: prod down — I rotated prod's database password at 08:15 to lock out Friday's attacker and the attacker was me, logged in since Friday" — jam presisi (08:15) + arc Jumat→Senin + self-inflicted reversal; frasa terlucu di akhir; nada datar faktual.
- **Thankful Judge #1** (669 karakter, cerita panjang): satu orang rentan spesifik + satu interaksi konkret dengan kutipan + hasil nyata berbulan kemudian — pola yang sama (detail terukur + adegan spesifik + twist), tapi formatnya panjang, bukan satu baris.

**Apa yang dilakukan top entries:** satu detail terukur (jam/angka/nama), satu adegan spesifik dari kehidupan nyata, satu twist akhir yang membingkai ulang — nada datar, tanpa metafora pujian generik.
**Di mana entry kita berbeda:** memakai framing horoskop eksplisit (planet + "blesses your sprint", k1) dan ritme sprint/PR yang spesifik ke developer (bukan adegan keluarga/umum); twist-nya ganda dalam satu kalimat — pujian (approve 40 detik) dan tuduhan (kenapa tiga minggu) datang dari orang yang sama. Referensi hanya dibaca, TIDAK PERNAH disalin (kode/teks/gambar).

## Kandidat (semua ≤159 karakter, diukur dengan Python)

| # | Karakter | Baris |
|---|----------|-------|
| C1 | 114 | The stars say the bug you closed on Friday will return on Monday, wearing a new ticket number and your name on it. |
| C2 | 121 | This week, every ticket you close spawns two smaller ones — both marked urgent, both assigned to you, both due yesterday. |
| C3 | 109 | Mercury enters your standup: you will say 'almost done' three times this week and mean it exactly zero times. |
| C4 | 118 | Your horoscope: the deploy you scheduled for Tuesday meets a database migration that has other plans for your evening. |
| C5 | 120 | The stars warn that the on-call phone will ring at 3am, and the alert will be a disk that has been 97% full since March. |
| C6 | 121 | Saturn enters your code review: a reviewer will request changes on a line you did not write, in a file you never touched. |
| C7 | 116 | Jupiter blesses your sprint: the senior dev will approve your PR in forty seconds, then ask why it took three weeks. |
| C8 | 119 | This week, your 'quick five-minute fix' will outlive the sprint, the quarter, and the engineer who originally wrote it. |
| C9 | 119 | Venus says Friday's deploy will go perfectly, because the one person who could stop it is on annual leave until Monday. |
| C10 | 129 | The stars predict your production database will forgive you exactly once this week — and you will spend it on a Friday afternoon. |

Catatan internal: C2/C4/C8 tidak punya framing star sign (hanya "This week"/"Your horoscope:") → lebih lemah di k1. C5 tanpa "you" eksplisit → lebih lemah di k4. Semua kandidat menghindari klise stok (coffee/404/works-on-my-machine/turn-off-and-on).

## Duel internal (sim-judge, kriteria §45)

- C6 vs C1 (Gemini gemini-3.5-flash): C6 menang, margin 2,0, penentu k2.
- C7 vs C6 (DeepSeek V4.1 Flash — Gemini 429): C7 menang, margin 2,0, penentu k2.
- C7 vs C10 (DeepSeek): C7 menang, margin 2,0, penentu k2.
- **Pemenang internal: C7.**

## Entry terpilih (C7, 116 karakter)

> Jupiter blesses your sprint: the senior dev will approve your PR in forty seconds, then ask why it took three weeks.

Alasan melawan kriteria, berurutan: k1 — framing planet + forecast ("Jupiter blesses your sprint") dengan coding di pusat; k2 — belokan tajam: approve 40 detik lalu tuduhan "kenapa tiga minggu", dari orang yang sama; k3 — tanpa klise stok; k4 — orang kedua ("your sprint", "your PR"), ramalan hari ke depan, satu baris tanpa explainer; k5 — ritme PR/sprint nyata (approve kilat vs interogasi durasi), tanpa jargon dijelaskan.

## Implementasi

- `main.py` (Python stdlib saja): menulis baris tetap ke `/output/entry.txt` + `\n`, chmod 0644 agar grader (user lain) bisa membaca. Tanpa network/clock/random/env. Deterministik: 2 run byte-identik (diuji tester).
- `.makefun/owner.json`: wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39` (disalin dari repo entry sebelumnya yang sudah ter-submit — TIDAK dibuat wallet baru).
- `LICENSE`: MIT (disalin dari repo entry sebelumnya).
- `README.md`: 3 badge make.fun live + referral `eadefpex` + baris entry + alasan per kriteria.

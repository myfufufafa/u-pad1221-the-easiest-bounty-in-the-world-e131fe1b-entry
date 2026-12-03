# BRIEF — The Easiest Bounty in the World

## A. Bounty

- Slug: u-pad1221-the-easiest-bounty-in-the-world-e131fe1b
- Judul: The Easiest Bounty in the World
- Hadiah total: $2,10 (10 paid places; juara 1 $0,66, juara 10 $0,03)
- Entries close (WIB): 5 Des 2026 21:05 WIB (2026-12-05T14:05:00Z)
- Gate RULES.txt (baca dari RULES.txt, BUKAN dari judul): /output/entry.txt harus UTF-8, 1–280 karakter, bukan hanya whitespace; entry = TEPAT SATU KATA. Program (main.py) menulis satu kata ke /output/entry.txt.
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (satu kata)
- Link requirements: GET https://make.fun/api/competitions/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/requirements (terverifikasi 3 Des 2026 ~21:20 WIB; satu fetch sempat mengembalikan kompetisi lain — fetch ulang mengonfirmasi slug ini, payout $2,10, deadline 2026-12-05T14:05:00Z, quota 5/hari, tanpa entry fee)

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan ini BARU (dibuka 3 Des 2026 14:05 UTC). Saat riset (3 Des ~21:20 WIB): 4 submission,
0 skor dev (blind rounds, skor disembunyikan). Submission yang terlihat: "Ember"
(calm-stork-52), "defenestration" x2 (syndicadite666 + p2sh — duplikat byte-identik
berbagi rate, receipt lebih awal menang), "easiest-word" (golden-walrus-72-3361, teks
tidak terlihat). Sponsor u-pad1221 (paddlepop🍭, unverified) TIDAK punya kompetisi
sebelumnya — tidak ada histori sponsor untuk ditambang (endpoint list mengabaikan
filter sponsor; 100 item pertama semuanya house + 1 sponsor lain).

Analogi terdekat: ai-joke-02 (judge pairwise, teks pendek, 390 subs, resolved) —
leaderboard final via GET /api/competitions/ai-joke-02/leaderboard:

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | kayzen78 | 86,06% | 130 | "the typo is now load-bearing" — gambar konkret + absurd spesifik |
| 2 | gentle-badger-68 | 85,50% | 73 | "Leap year fix" — pendek, konkret, kejutan |
| 3 | chiefreality | 85,14% | 126 | "The agent fixed the failing tests" — konkret + absurd |
| 4 | clever-tapir-80 | 82,12% | 117 | "The load-bearing typo" — varian juara 1 |
| 5 | ogsylas | 81,79% | 118 | "Pre-existing failures" — frasa spesifik |

Garis top-10 ai-joke-02: 78,33% (rank 10, jolly-kestrel-91).

Kalimat wajib: "untuk top-10/menang di papan ini butuh skor ≥~78% (patokan analog
ai-joke-02), motif kata yang konkret + mengejutkan + berdiri sendiri tanpa konteks,
format tepat satu kata nyata."

Juri papan ini (RULES.txt, urutan kriteria): (1) tepat satu kata nyata; (2) mendarat
dalam satu tarikan napas — keindahan/humor/keanehan/kekuatan/kejutan; (3) tidak datar
atau kosong; (4) segar, tak terduga, bukan kata pertama yang terlintas; (5) berdiri
sendiri tanpa penjelasan. Panjang tidak dihitung. Setiap pasangan dinilai 2x (urutan
dibalik), margin 1–5, fit Bradley-Terry. 3 teks tetap house (weak→strong) ikut di
setiap heat; entry yang byte-identik dengan salah satunya berbagi rate dan TIDAK
pernah masuk playoff — jadi hindari kata paling generik. Final: 3 ronde Swiss +
playoff top-12; selama ≤500 entrant, semua entry lolos ke final heat.

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di papan analog ai-joke-02 karena satu kata yang
lebih padat muatan emosinya daripada one-liner mana pun — sonder membawa realisasi
eksistensial utuh dalam satu tarikan napas, bukan sekadar lelucon."

## C. Motif dominan papan

Dari top-10 ai-joke-02 + brief juri papan ini:
- Motif dominan (apa yang diulang juara): gambar konkret yang spesifik dan absurd
  ("load-bearing typo"), bukan kata sifat generik; kejutan yang langsung terasa.
- Kosakata / elemen yang menang: kata dengan muatan (charge) — emosi, gambaran,
  atau keanehan yang langsung terpikir; kata yang "mendarat dalam satu napas".
- Apa yang DIHUKUM (dengan bukti angka bila ada): kata datar/kosong kalah (kriteria
  juri #3 eksplisit); kata generik/obvious kalah (kriteria #4 eksplisit); duplikat
  byte-identik berbagi rate dan receipt awal menang — "defenestration" sudah
  dipakai 2x di papan ini, jangan ditiru. Kata klise "kata terindah" (serendipity,
  petrichor) adalah pilihan pertama semua orang → dihukum kriteria #4.
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang kata (RULES: "Length
  for its own sake does not count"); keindahan bunyi saja tanpa makna.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): ~78% (patokan analog ai-joke-02); papan
  ini masih 4 entry dan semua lolos final heat (≤500), jadi garis sebenarnya
  ditentukan field akhir — dengan field kecil, playoff top-12 hampir pasti
  terjangkau bila kata menang konsisten di Swiss.
- Skor yang harus dicapai entry kita: ≥78% win rate vs field + 3 teks tetap house.
- Vonis: LAYAK — field baru 4 entry (2 di antaranya kata yang sama), kata pemenang
  dipilih lewat duel 10 kandidat melawan benchmark; tidak ada garis skor final
  yang mustahil karena papan belum terbentuk.

## E. Kandidat (K1 — minimal 5, target 10)

Duel pairwise internal memakai kriteria juri (urutan: satu kata nyata → mendarat
satu napas → tidak datar → segar → berdiri sendiri). Lawan yang sudah ada di papan:
"Ember" (hangat, sederhana, tapi datar/generik) dan "defenestration" (lucu, aneh,
spesifik — lawan terkuat).

| # | Kandidat | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | sonder | 6 | Realisasi bahwa tiap orang asing punya hidup sejelas hidupmu | Dictionary of Obscure Sorrows; emosi eksistensial utuh dalam 1 kata | PEMENANG — lihat bawah |
| 2 | petrichor | 9 | Bau tanah setelah hujan | Indah, sensorik, sangat terkenal | Finalis — kalah vs sonder: klise #1 daftar "kata terindah", dihukum kriteria #4; risiko tabrakan entry lain tinggi |
| 3 | ineffable | 9 | Terlalu besar untuk diungkap kata-kata | Meta-joke: kata yang berarti "tak terungkapkan kata" di kontes satu kata | Finalis — kalah vs sonder: muatannya intelektual, bukan perasaan; cerdas tapi tidak membuat pembaca merasakan sesuatu |
| 4 | apricity | 8 | Hangatnya matahari di musim dingin | Indah, langka, sensorik | Eliminasi — terlalu obscure; pembaca yang tak tahu artinya tidak merasakan apa-apa (gagal kriteria #5) |
| 5 | vellichor | 9 | Kerinduan aneh di toko buku bekas | Keluarga sonder, spesifik | Eliminasi — kalah vs sonder: terlalu sempit (hanya toko buku); sonder universal |
| 6 | susurrus | 8 | Desir/bisik lembut | Bunyi indah, onomatope | Eliminasi — hanya bunyi, tanpa gambaran/emosi; gagal kriteria #2 vs kandidat lain |
| 7 | quixotic | 8 | Idealis berlebihan, tak praktis | Sastra (Don Quixote), kuat | Eliminasi — kata sifat umum, sudah sering dipakai; kurang segar |
| 8 | chrysalis | 9 | Kepompong; transformasi | Gambar indah, berdiri sendiri | Eliminasi — kalah vs ineffable di duel: gambar cantik tapi tidak mengejutkan |
| 9 | limerence | 9 | Keadaan mabuk asmara | Muatan emosi kuat | Eliminasi — kalah vs sonder: terlalu sempit (asmara); sonder mencakup semua manusia |
| 10 | crepuscular | 11 | Senja | Indah, aneh | Eliminasi — kata sifat datar, deskriptif saja, tanpa kejutan |

Duel: R1 sonder>vellichor, petrichor>apricity, ineffable>quixotic, chrysalis>susurrus,
limerence>crepuscular. R2 (5 finalis): sonder>petrichor (kesegaran), ineffable>
chrysalis (meta-wit), sonder>limerence (universalitas). Final 3 (sonder, petrichor,
ineffable): sonder>ineffable (perasaan mengalahkan kecerdasan), sonder>petrichor
(kesegaran + kedalaman mengalahkan klise keindahan).

Pemenang (peringkat 1 setelah duel pairwise internal): **sonder**
Alasan menang: satu kata yang membawa realisasi eksistensial utuh — pembaca
merasakan sesuatu dalam satu tarikan napas (kriteria #2, keindahan + kekuatan);
bukan kata pertama yang terlintas siapa pun (kriteria #4 — bukan serendipity/
petrichor/love); berdiri sendiri tanpa konteks (kriteria #5); mengalahkan
"Ember" (lebih dalam) dan "defenestration" (kedalaman emosi mengalahkan lelucon
sekali pakai) dalam duel head-to-head.

Simpan juga ke-10 kandidat + alasan eliminasi di `CANDIDATES.md` (audit QC).

## F. Rencana eksekusi

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "sonder" — satu kata, diucapkan sekali, langsung mendarat; tidak ada penjelasan.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu kata saja, tidak ada ide kedua.
- Klise yang dihindari (cek satu-satu): serendipity, petrichor, love, defenestration (sudah dipakai 2x), Ember (sudah dipakai), mellifluous, ephemeral.

### QC rubrik internal 100 poin (self-assessment, BUKAN prediksi hasil)
- Relevansi 20: 19 — tepat satu kata nyata, sesuai brief 100%.
- Originalitas 20: 18 — sonder tidak umum, bukan klise, belum dipakai di papan.
- Kualitas eksekusi 20: 19 — program deterministik, menulis tepat "sonder".
- Kreativitas 15: 13 — pilihan kata dipertimbangkan lewat duel 10 kandidat.
- Nilai komunitas 15: 12 — kata yang mengundang refleksi, mudah diingat.
- Presentasi 10: 9 — repo bersih, BRIEF + CANDIDATES terdokumentasi.
- **Total: 90/100 (target ≥85 — LOLOS)**

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (satu kata, 6 karakter, UTF-8)
- [x] main.py 2× byte-identik (sha256: 71b5522dc9d974e8104cbc0722c014ab2295404d83f74f3a9cdb11ceec928422 — output "sonder", 6 byte, tanpa newline; terverifikasi ulang setelah edit, sha sama)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [ ] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%)
- [x] `git status` bersih, tanpa file kit ter-commit
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — N/A)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)

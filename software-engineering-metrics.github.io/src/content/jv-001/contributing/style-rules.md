# Aturan gaya (bareng, bisa ditegakake)

Gaya omah ing siji panggonan. Item sing ditandhani "(test)" ditegakake dening `tests/validate.py`; pelanggaran gawe build gagal. Versi naratif lengkap yaiku `spec/conventions.md` ing root repositori.

## Aturan keras

- **Ora ana em-dash.** Aja nggunakake "U+2014" (tandha garis dawa). Gunakna koma, titik loro, kurung, utawa rong ukara. En-dash "U+2013" mung diidini ing rentang angka kayata `1–9` utawa `2.1–2.8`. (test)
- **Ora ana frasa stok.** Aja nggunakake "not only ... but also", "but also", utawa "load-bearing". Hindari "It's important to note", "In today's fast-paced world", "It's crucial to consider", "It appears that", "One could argue", lan formula "it's not just X, it's Y". (test, kanggo telu pisanan)
- **Tetepna istilah nalika dienggo pisanan.** Jlentrehna akronim lan jargon nalika saben topik nggunakake pisanan, contone "mean time to recovery (MTTR)."
- **Sambungna konsep utama menyang Wikipedia** ing sebutan pisanan, sepisan saben topik, mung ing prosa. Wangun: `[term](https://en.wikipedia.org/wiki/Article_Title)`. Ora tau ing judul, tabel, kode, utawa bagean referensi. (wangun pranala iku tes)
- **Referensi nyata mung.** Penulis lan judul karya asli. Ora ana judul, penulis, utawa URL rekaan.
- **Jenengi vektor gaming.** Topik kulawarga metrik nyatakake kepriye metrik diakali lan pager pengaman apa sing nangkep (topik 1.2).

## Swara

- Anget, langsung, nyemangati. Sapa pamaca minangka "sampeyan." Ukara cendhak, tembung prasaja. Wiwiti karo intine.
- Duwe pendapat lan praktis. Netral vendor. Sebutna produk mung minangka conto faktual.

## Struktur (test)

- Topik isi nggunakake urutan bagian persis ing [`cithakan-topik.md`](chapter-template.md).
- Judul pisanan yaiku `# N.M Title` (nomer topik desimal), lan cocog karo awalan `PP-CC` file sing diisi nol.
- Penomoran ing saben bagian iku berurutan lan diwiwiti saka N.0.

## Sawise nyunting

- Yen sampeyan ngowahi set topik, anyari `spec/structure.md` lan lakokna `just nav`.
- Tansah lakokna `just test`.

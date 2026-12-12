# Nulis: nulis lan nyunting topik

## Sadurunge nulis

- Waca [aturan gaya](style-rules.md) lan `spec/conventions.md` ing root repositori.
- Priksa `spec/structure.md` ing root repositori kanggo ndeleng ing ngendi topik cocog lan nomer apa sing kudu dienggo.

## Nulis topik anyar

1. Pilih bagian lan nomer desimal bebas sabanjure ing bagian kuwi. Penomoran iku berurutan, mula topik anyar biasane njupuk nomer sawise sing pungkasan ing bagiane.
2. Gawe `locales/en-gb-oxendict/topics/PP-CC-slug.md` (awalan sing diisi nol lan dipisah garis, contone `02-01-...`) saka [cithakan topik](chapter-template.md). Tulisen nganggo ejaan Oxford (deleng `spec/oxford-spelling.md`); aja nyunting telung locale liyane kanthi langsung.
3. Tulisen miturut cithakan. Saben topik isi butuh kabeh bagiane: ringkesan, prinsip utama, rekomendasi, kompromi (nganggo tabel), pitakon kanggo dirembug, pandhangan miturut sektor (startup, usaha cilik, perusahaan gedhe, pamarentah), conto (siji perusahaan gedhe lan siji pamarentah), dasar bisnis, anti-pola, model kematangan limang tingkat, gagasan kanggo dirembug, poin utama, lan referensi.
4. Jenengi vektor gaming. Saben kulawarga metrik butuh jawaban eksplisit marang "kepriye tim nggawe angka iki katon apik tanpa ngapikake apa sing diukur, lan pager pengaman apa sing nangkep" (deleng topik 1.2).
5. Tetepna istilah nalika dienggo pisanan. Tambah pranala Wikipedia kanggo konsep utama ing sebutan pisanan, mung ing prosa.
6. Rujukan silang topik sing gegandhengan nganggo desimal, contone "(topik 2.1)."
7. Tambah topik menyang `spec/structure.md`.
8. Yen pambuka bagian (N.0) nyathet topik-topike, tambah poin ing kana.
9. Lakokna `python3 tools/localize.py` kanggo nurunake topik menyang `en-001`, `en-gb`, lan `en-us`.
10. Lakokna `just nav`, banjur `just test`.

## Nyunting topik sing wis ana

- Jaga urutan bagian lan judul tetep utuh. Tes mriksa yen topik isi isih duwe saben bagian sing dibutuhake.
- Lestarekna definisi inline, pranala Wikipedia, tabel, lan dhaptar referensi kajaba suntingan khusus babagan iku.
- Aja ngenalake em-dash utawa frasa sing dilarang. Yen ngrumusake maneh, owahi tembunge tinimbang nyelehake garis.
- Lakokna `python3 tools/localize.py` sawise iku kanggo nurunake maneh `en-001`, `en-gb`, lan `en-us` saka sumber `en-gb-oxendict` sing wis disunting.

## Ngganti jeneng utawa ngganti nomer

- Ganti jeneng file ing `locales/en-gb-oxendict/`, anyari judul `# N.M Title`, anyari `spec/structure.md`, lan anyari saben rujukan silang sing nuding nomer lawas.
- Lakokna `python3 tools/localize.py` kanggo ngganti jeneng file ing telung locale liyane uga (nurunake kabeh papat saka path relatif sing padha).
- Lakokna `just nav` lan `just test`. Tes bakal menehi tandha yen ora cocog antarane H1 lan jeneng file, celah penomoran, locale sing nyimpang saka sumber, utawa pranala rusak.

## Pangeling nada

Tulisen kaya kolega sing berpengalaman sing kepengin pamaca kasil. Anget, prasaja, langsung, lan migunani. Ukara cendhak. Ora ana pengisi.

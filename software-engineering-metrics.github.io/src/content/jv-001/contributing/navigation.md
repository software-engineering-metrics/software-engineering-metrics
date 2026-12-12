# Navigasi: kepriye file sing digawe kerja

Saben locale, patang artefak navigasi digawe saka topik locale kuwi, ora ditulis kanthi tangan (plus `README.md`, digawe sepisan kanggo locale rujukan, `en-gb-oxendict`):

- `README.md` (dhaptar isi ing kaca ngarep repositori; locale rujukan mung)
- `locales/<locale>/index.md` (kaca ngarep situs sing diterbitake)
- `locales/<locale>/front-matter/table-of-contents.md`
- `locales/<locale>/topics/09-07-index.md` (indeks subjek, kanthi pranala)

Digawe dening [`tools/gen_nav.py`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/tools/gen_nav.py). Aja nyunting kanthi tangan, amarga generasi sabanjure bakal nimpa owah-owahanmu.

## Kapan nggawe maneh

Lakokna `just nav` (utawa `python3 tools/gen_nav.py`) saben sampeyan:

- nambah, mbusak, ngganti jeneng, utawa ngganti nomer topik, utawa
- ngowahi judul `# N.M Title` topik (TOC nggunakake iku).

Lakokna `python3 tools/localize.py` dhisik yen sampeyan ngowahi apa wae ing `locales/en-gb-oxendict/`, supaya topik telung locale liyane (lan judul sing digawe) wis dianyari sadurunge `gen_nav.py` maca; deleng [`spec/locales.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md).

## Kepriye kerjane

Kanggo saben locale, `gen_nav.py` maca saben file `locales/<locale>/topics/*.md`, ngurutake miturut nomer desimal, ngelompokake miturut bagian, lan:

- mbangun dhaptar isi bagian-demi-bagian saka judul H1 saben topik,
- nulis menyang `locales/<locale>/index.md` lan `locales/<locale>/front-matter/table-of-contents.md` (lan, kanggo locale rujukan mung, `README.md`),
- mindai topik substantif (Bagian 1 nganti 8) kanggo dhaptar tetep istilah utama lan nulis indeks subjek menyang `locales/<locale>/topics/09-07-index.md`.

Teks boilerplate bareng (paragraf pambuka, "Carane maca buku iki", "Tema nyilang topik", lan judul bagian) dilokalisasi kanthi cara sing padha karo prosa topik, liwat fungsi locale `tools/localize.py`, supaya kaca sing digawe kebaca alami ing saben locale.

Judul bagian manggon ing kamus `PART_TITLES` cedhak ndhuwur skrip. Generator nggunakake header bagian gaya titik loro ("Part 2: Delivery and Flow Metrics"), ora tau em-dash.

## Apa sing ora disentuh

Spesifikasi ing root repositori (`spec/index.md`, `spec/structure.md`, lan kancane) iku sumber bebener sing ditulis kanthi tangan. Generator ora nulis, lan dudu bagean saka situs sing diterbitake. Yen sampeyan ngowahi struktur, anyari `spec/structure.md` dhewe, banjur lakokna `just nav` kanggo file turunan lan `just test` kanggo konfirmasi kabeh cocog.

# Babagan proyek iki

Dokumentasi proyek kanggo buku: kepriye disusun, kepriye mbangun lan mriksa, lan ing ngendi sumber bebener manggon. Kanggo buku dhewe, deleng [dhaptar isi](../index.md).

## Peta proyek

- **Buku:** diterbitake ing papat locale ing sangisore `locales/`; deleng [spec/locales.md](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/spec/locales.md). Locale iki, `en-gb-oxendict/topics/` (63 file), `en-gb-oxendict/front-matter/`, lan lampiran ing Bagian 9 yaiku sumber sing ditulis kanthi tangan; `en-001`, `en-gb`, lan `en-us` diturunake saka iku.
- **Sumber bebener:** `spec/` ing root repositori (ora diterbitake menyang situs). Struktur dinyatakake ing `spec/structure.md`, aturan nulis ing `spec/conventions.md`, lan ejaan ing `spec/oxford-spelling.md`. Kabeh liyane dibangun supaya cocog.
- **Piranti:** `tools/localize.py` nurunake telung locale liyane; `tools/gen_nav.py` nggawe navigasi; `tests/validate.py` negakake spec; `justfile` nyambungake kabeh.
- **Pituduh kontributor:** [`AGENTS.md`](https://github.com/software-engineering-metrics/software-engineering-metrics/blob/main/AGENTS.md) ing root repositori, lan pituduh ing [bagean nyumbang](../contributing/index.md).

## Mbangun lan mriksa

Suite validasi mlaku ing Python 3 tanpa gumantungan liyane lan tanpa akses jaringan. Tugas mlaku liwat [just](https://github.com/casey/just).

```sh
just test    # validasi struktur, gaya, pranala, lan spec-versus-disk
just nav     # nggawe maneh file navigasi sing digawe
just check   # nav, banjur test
just stats   # cacah topik lan tembung
```

Repositori iki nyimpen isi lan spesifikasi buku. Digawe dadi situs web dening repositori kapisah [`software-engineering-metrics.github.io`](https://github.com/software-engineering-metrics/software-engineering-metrics.github.io).

## Kepriye pangembangan sing didorong spesifikasi kerja ing kene

Spesifikasi teka dhisik. `spec/structure.md` ngandhani topik apa sing ana lan kepriye diwenehi nomer. `spec/conventions.md` ngandhani kepriye kudu ditulis. Topik ditulis kanggo nyukupi loro-lorone. `tools/gen_nav.py` nurunake navigasi saka topik, lan `tests/validate.py` mriksa asile marang spec. Yen topik lan spec tau ora setuju, tes gagal, yaiku sinyal kanggo nggawa bali selaras.

Iki njaga drift metu: owah-owahan mung "rampung" nalika spec, topik, navigasi sing digawe, lan tes kabeh setuju.

## Keputusan desain sing pantes dingerteni

- **Topik datar sing diwenehi nomer desimal.** File yaiku `locales/<locale>/topics/PP-CC-slug.md`, slug sing padha ing saben locale. Bagian iku angka bulat; topik iku desimal; N.0 iku pambuka bagian. Iki njaga pengenal stabil lan ngidini piranti ngurutake lan ngelompokake tanpa wit direktori.
- **Siji locale ditulis kanthi tangan, telu diturunake.** `en-gb-oxendict` iku ejaan Oxford, gaya omah umume badan standar internasional (deleng `spec/oxford-spelling.md`); `en-001`, `en-gb`, lan `en-us` diturunake kanthi mekanis saka iku, mula terjemahan ora tau drift saka sumber.
- **Navigasi sing digawe.** Dhaptar isi, kaca isi, lan indeks subjek digawe, mula ora tau drift saka topik.
- **Tes offline tanpa gumantungan.** Suite mung nggunakake pustaka standar supaya mlaku ing endi wae, kalebu CI lan hook pre-commit.
- **Rujukan silang tetep teks polos.** Prosa nyebut topik kanthi nomer desimal ("deleng topik 2.1"), kaya sing dibutuhake spec; situs sing nggawe tanggung jawab ngowahi rujukan kuwi dadi pranala.
- **Ora ana em-dash, miturut aturan lan miturut tes.** Pilihan gaya sing disengaja, ditegakake supaya tetep bener nalika buku tuwuh.
- **Saben kulawarga metrik nyebutake vektor gaming dhewe.** Iki siji-sijine aturan ing cithakan sing ora ana padhane ing proyek sedulur `software-engineering-guide`: ana amarga kabeh subjek buku iki yaiku pangukuran, mula risiko pangukuran dhewe kudu dadi kelas siji, dudu implisit.

## Bacaan luwih lengkap

- [Nulis](../contributing/authoring.md) : nulis lan nyunting topik.
- [Navigasi](../contributing/navigation.md) : kepriye file sing digawe kerja.
- [Tes](../contributing/testing.md) : apa sing dipriksa tes lan kepriye ndandani kegagalan.
- [Conto](../examples/index.md) : conto cilik lan konkret.
- [Changelog](changelog.md) : sejarah owah-owahan penting.

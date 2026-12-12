# Nyumbang

Matur nuwun wis mbantu ngapikake buku iki. Kontribusi saka ukuran apa wae ditampa, saka ndandani salah ketik nganti nulis topik anyar.

## Aturan dhasar

Buku iki ngetutake gaya omah sing ketat. Intine:

- Ora ana em-dash. Gunakna koma, titik loro, kurung, utawa rong ukara.
- Ora ana frasa stok ("not only ... but also", "load-bearing", lan sing padha).
- Tulisan anget, prasaja, langsung. Sapa pamaca minangka "sampeyan." Ukara cendhak.
- Tetepna istilah nalika dienggo pisanan. Sambungna konsep utama menyang Wikipedia ing sebutan pisanan.
- Referensi nyata mung.
- Saben topik kulawarga metrik nyebutake vektor gaming lan pager pengamane.

Aturan lengkap ana ing `spec/conventions.md` ing root repositori, lan versi cendhake yaiku [aturan gaya](style-rules.md). Tes negakake bagean mekanis.

## Persiapan

Sampeyan butuh Python 3 lan [just](https://github.com/casey/just). Repositori iki nyimpen isi lan spesifikasi buku, plus situs SvelteKit (`software-engineering-metrics.github.io/`) sing nggawe dadi situs web sing diterbitake.

```sh
just         # nyathet tugas
just test    # nglakokake suite validasi
just nav     # nggawe maneh file navigasi sing digawe
just stats   # cacah topik lan tembung
```

## Nggawe owah-owahan

1. Waca pituduh sing relevan: [nulis](authoring.md) kanggo topik, [navigasi](navigation.md) kanggo file sing digawe, [tes](testing.md) kanggo tes.
2. Gawe owah-owahan sing paling cilik sing nindakake karya.
3. Yen sampeyan nambah, mbusak, ngganti jeneng, utawa ngganti nomer topik, anyari `spec/structure.md` ing root repositori lan lakokna `just nav`.
4. Lakokna `just test`. Kudu lulus.
5. Tambah entri siji baris menyang [changelog](../project/changelog.md) ing sangisore **Unreleased**.

## Apa sing bisa digarap

- Ndandani kesalahan, wacana sing ora cetha, utawa rujukan sing wis lawas.
- Ngapikake conto, utamane conto perusahaan gedhe lan pamarentah sing konkret.
- Verifikasi kutipan marang sumber nyata.
- Ngisi celah ing cakupan topik tanpa ngrusak cithakan.

## Apa sing kudu dihindari

- Aja nyunting file sing digawe kanthi tangan (`README.md`, `index.md` saben locale, `front-matter/table-of-contents.md`, lan `topics/09-07-index.md`). Owahi topik lan lakokna `just nav` tinimbang.
- Aja nyunting `en-001`, `en-gb`, utawa `en-us` kanthi langsung; diturunake saka `en-gb-oxendict` dening `tools/localize.py`.
- Aja nambah topik tanpa uga nganyari `spec/structure.md`.
- Aja ngenalake em-dash utawa frasa sing dilarang; tes bakal gagal.

## Nglaporake masalah

Bukak isu sing nerangake masalah, file lan topik, lan, ing ngendi relevan, sumber utawa referensi sing bener. Laporan cilik lan spesifik paling gampang ditindakake.

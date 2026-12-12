# Tes: suite validasi

## Lakokna

```sh
just test
# utawa
python3 tests/validate.py
```

Mlaku saka ngendi wae lan mung butuh Python 3 (ora ana paket pihak katelu, ora ana jaringan). Nyithak siji baris saben pamriksan lan metu non-nol yen ana pamriksan sing gagal, mula bisa digunakake ing CI lan minangka hook pre-commit.

## Apa sing dipriksa

- **Cacah topik sing dikarepake** (konstanta ing ndhuwur skrip).
- **Penomoran berurutan** ing saben bagian, diwiwiti saka N.0.
- **H1 cocog karo desimal jeneng file** kanggo saben topik.
- **Judul H1 cocog karo `spec/structure.md`** karakter demi karakter, ora mung desimal ing wiwitan.
- **Bagian sing dibutuhake** ana ing saben topik isi (Bagian 1 nganti 8, topik N.1 lan munggah), **persis miturut urutan cithakan**.
- **Cacah tembung minimum** kanggo saben topik isi (1.500 tembung), kanthi dhaptar pengecualian ing skrip kanggo pengecualian sing disengaja.
- **Ora ana em-dash** ing file Markdown apa wae.
- **En-dash mung ing antarane digit**, mula "2.1–2.8" lulus lan liyane gagal.
- **Ora ana frasa sing dilarang** ("not only", "but also", "load-bearing").
- **Kabeh pranala `.md` internal bisa ditemokake.**
- **Rujukan silang prosa nuding topik nyata**: rujukan menyang nomer topik tanpa file sing cocog ing disk gagal, nggunakake pola rujukan sing padha karo auto-linking topik situs sing diterbitake.
- **Pranala Wikipedia wangune bener** (`https://en.wikipedia.org/wiki/...`).
- **`spec/structure.md` cocog karo file ing disk**, ing loro arah.
- **README, kaca ngarep, lan kaca isi nyambungake saben topik.**

## Nalika pamriksan gagal

Baris sing gagal nyebut file lan masalahe. Perbaikan umum:

- Em-dash ditemokake: rumusna maneh ukara kanggo mbusak "U+2014". Aja mung mbusak.
- Bagean ilang: tambah bagean `##` sing ilang saka cithakan topik.
- Struktur ora cocog: sampeyan nambah utawa ngganti jeneng topik tanpa nganyari `spec/structure.md`, utawa kosok balene. Gawa bali selaras.
- Pranala rusak: ndandani path, utawa anyari sawise ganti jeneng.
- Celah penomoran: ganti nomer supaya bagian berurutan saka N.0.

## Ngluwihi suite validasi

- `just spell` nglakokake [codespell](https://github.com/codespell-project/codespell) ing saindhenging repositori. Konfigurasi, kalebu dhaptar ignore positif-palsu, yaiku bagean `[tool.codespell]` ing `pyproject.toml`.
- `just stats` nyithak laporan Markdown (cacah tembung saben topik, topik tipis, pranala Wikipedia, entri referensi) saka `tools/stats.py`.

## Integrasi terus-terusan

- `.github/workflows/test.yml` mlaku ing saben pull request lan ing push menyang cabang non-main: suite validasi lan codespell. Repositori iki ora mbangun utawa deploy situs; rendering kedadeyan ing repositori `software-engineering-metrics.github.io` sing kapisah.
- `.github/workflows/links.yml` mriksa pranala njaba saben minggu nganggo [lychee](https://github.com/lycheeverse/lychee) (pola ignore ing `.lycheeignore`) lan nyimpen asile ing siji isu "Link checker report". Pranala njaba tetep ing njaba jalur PR kanthi sengaja.

## Ora dicakup tes

Suite mriksa struktur lan gaya, dudu bebener. Ora bisa ngandhani apa referensi iku nyata utawa apa prosa akurat. Verifikasi kutipan lan fakta kanthi tangan utawa nganggo pass riset. Orane pranala Wikipedia (beda karo wangune pranala) uga butuh pamriksan jaringan, sing sengaja ditinggal suite supaya bisa mlaku offline.

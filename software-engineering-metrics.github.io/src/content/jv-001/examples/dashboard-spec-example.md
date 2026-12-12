# Conto: spesifikasi dashboard kanggo dashboard metrik pangiriman

Spesifikasi dashboard sing wis dikerjakake, ngetutake [topik 8.1, Ngrancang dashboard metrik rekayasa](../chapters/08-01-ngrancang-dashboard-metrik-rekayasa.md). Intine yaiku wangune: pamirsa sing dijenengi, cacah tile sing sithik, standar visualisasi sing jujur, lan irama refresh sing dinyatakake.

## Pamirsa

Pimpinan rekayasa lan tim platform, ditinjau ing review pangiriman rong-mingguan. Ora dimaksudake kanggo evaluasi kinerja individu.

## Tile (miturut urutan tampilan)

1. **Frekuensi deployment**, 4 minggu pungkasan, miturut tim. Bagan garis, bucket mingguan, sumbu diwiwiti saka nol.
2. **Lead time for changes**, median lan persentil kaping 90, 4 minggu pungkasan. Bagan batang kanthi loro seri ditampilake, dudu mung median.
3. **Change failure rate**, 4 minggu pungkasan, kanthi definisi "kegagalan" sing disepakati tim disambungake saka tile.
4. **Failed deployment recovery time**, median, 4 minggu pungkasan.
5. **Error budget sing isih**, kuartal saiki, saben layanan, minangka persentase.

## Aturan visualisasi

- Saben bagan tren nuduhake paling ora wolung titik data, ora tau siji snapshot.
- Sumbu diwiwiti saka nol kajaba pengecualian sing dinyatakake didokumentasi ing tile.
- Deploy, insiden, lan preinan dianotasi ing garis wektu supaya pamaca bisa mbedakake pergeseran nyata saka gangguan.
- Ora ana sumbu dobel, ora ana efek 3-D, ora ana rentang tanggal sing dipilih-pilih.

## Irama refresh

Tile saka pipeline (frekuensi deployment, lead time) dianyari saben jam. Tile saka insiden (change failure rate, recovery time) dianyari nalika postmortem ditutup. Dashboard nyatakake wektu refresh pungkasane dhewe.

## Apa sing sengaja ora kalebu ing dashboard iki

Cacah commit individu, cacah pull request individu, lan baris kode. Iki metrik aktivitas kanthi sejarah sing didokumentasi apik saka diakali lan saka ngukur upaya tinimbang asil (topik 3.4).

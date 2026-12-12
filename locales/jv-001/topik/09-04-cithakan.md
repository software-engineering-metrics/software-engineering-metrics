# 9.4 Cithakan

Cithakan salin-tempel kanggo dokumen sing bola-bali. Conto lengkap sing wis diisi saka rong cithakan pisanan ana ing [`docs/examples/`](../conto/ringkesan.md).

## Cithakan piagam metrik

```markdown
# Piagam metrik: [jeneng tim utawa set metrik]

- **Tim:** [tim sing duwe]
- **Pemilik:** [wong utawa peran sing dijenengi]
- **Ditinjau:** [irama, contone saben kuartal]

## Tujuan

[Siji utawa rong ukara: apa sing diatur piagam iki lan kenapa.]

## Apa sing kita lacak

| Metrik | Sumber bebener | Pemilik |
| --- | --- | --- |
| [metrik] | [sistem] | [pemilik sing dijenengi] |

## Non-tujuan

[Pernyataan eksplisit babagan apa metrik iki ora digunakake kanggo, contone
evaluasi kinerja individu, peringkat antar-tim tanpa konteks.]

## Pager pengaman

[Kanggo saben metrik sing diinsentifake, jenengi pager pengaman sing
dipasangake lan pola gaming apa sing ditangkep.]

## Irama review

[Kapan lan kepriye piagam iki ditinjau maneh; apa sing micu pensiun metrik.]
```

## Cithakan spesifikasi dashboard

```markdown
# Spesifikasi dashboard: [jeneng dashboard]

## Pamirsa

[Dashboard iki kanggo sapa, lan keputusan apa sing diinformasekake. Nyatakna
kanthi eksplisit yen ora kanggo evaluasi individu.]

## Tile (miturut urutan tampilan)

1. **[Jeneng metrik]**, [jendela wektu], [jinis bagan]. [Cathetan
   visualisasi spesifik: aturan sumbu, anotasi.]
2. ...

## Aturan visualisasi

- Sumbu diwiwiti saka nol kajaba dinyatakake liyane, kanthi pengecualian
  didokumentasi ing tile.
- [Aturan kajujuran liyane khusus proyek.]

## Irama refresh

[Sepira kerep saben tile dianyari, lan saka sumber apa.]

## Apa sing sengaja ora kalebu ing dashboard iki

[Jenengi apa wae sing sengaja ditinggal, lan kenapa, contone cacah aktivitas
individu.]
```

## Cithakan agenda rapat review metrik

```markdown
# Review metrik: [tanggal]

## Peserta

[Jeneng lan peran]

## Metrik sing ditinjau

Kanggo saben metrik:
- Pambacaan lan tren saiki
- Gerakan apa wae ing njaba variasi normal (topik 1.6)
- Status pager pengaman sing dipasangake, yen ditrapake
- Keputusan sing diinformasekake pambacaan iki, yen ana

## Metrik anyar sing diusulake

[Lakokna saben metrik liwat daftar cek review metrik anyar, topik 9.3.]

## Metrik sing dipertimbangake kanggo pensiun

[Metrik endi sing ora menehi informasi marang keputusan ing rong siklus pungkasan?]

## Item tindakan

| Item | Pemilik | Tenggat |
| --- | --- | --- |
| | | |
```

## Cithakan postmortem tanpa nyalahake

```markdown
# Postmortem: [jeneng insiden], [tanggal]

## Ringkesan

[Siji paragraf: apa sing kedadeyan, dampak marang pangguna, durasi.]

## Garis wektu

- Deteksi: [wektu, kepriye dideteksi]
- Pangakuan: [wektu, sapa sing nanggapi]
- Resolusi: [wektu, apa sing ndandani]

## Keparahan

[Klasifikasi marang kriteria sing didokumentasi, topik 6.2.]

## Panyebab dhasar

[Apa sing ngidini iki kedadeyan, dibingkai minangka pitakon sistem, dudu
pitakon individu.]

## Apa sing mlaku kanthi apik

[Perkara spesifik sing bisa ing tanggapan.]

## Item tindakan

| Item | Pemilik | Tenggat |
| --- | --- | --- |
| | | |

## Tindak lanjut

[Konfirmasi yen item tindakan dilacak nganti rampung, miturut siklus review
sabanjure.]
```

## Cithakan kasus ROI

```markdown
# Kasus ROI: [jeneng inisiatif]

## Biaya (total biaya kepemilikan, topik 5.5)

- Ngarep: [biaya pangembangan]
- Terus-terusan: [pangreksan, infrastruktur, dhukungan, saben taun]
- Biaya kesempatan: [apa maneh sing bisa ditindakake kapasitas iki]

## Keuntungan (bukti sing didokumentasi, topik 5.1-5.3)

- [Keuntungan 1], dibuktekake dening [sumber data]
- [Keuntungan 2], dibuktekake dening [sumber data]

## Rentang lan asumsi

- Kasus konservatif: [angka]
- Kasus optimistis: [angka]
- Asumsi kunci sing ndorong rentang: [jenengi]

## Confound sing dipertimbangake lan disingkirake

[Apa maneh sing bisa nerangake keuntungan sing diproyeksi, lan kenapa
disingkirake utawa diitung.]

## Pamriksan sawise rampung (isi sawise inisiatif rampung)

- Asil nyata: [angka]
- Dibandhingake karo rentang sing diproyeksi: [ndhuwur / ing njero / ngisor]
- Apa sing diwulangake iki kanggo prakiraan sabanjure: [cathetan]
```

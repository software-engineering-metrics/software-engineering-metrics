# Pambuka

Buku iki yaiku pituduh kerja kanggo ngukur [rekayasa piranti lunak](https://en.wikipedia.org/wiki/Software_engineering) kanthi apik, kanggo tim ing endi wae saka startup limang wong nganti perusahaan ewonan insinyur utawa lembaga pamarentah sing nglaporake marang kerangka kinerja statutori. Ana amarga umume pituduh metrik yaiku ringkesan kerangka tanpa rincian operasional, utawa dhaptar fitur vendor piranti. Buku iki nyoba ora dadi salah siji: duwe pendapat babagan apa sing diukur, eksplisit babagan kepriye saben metrik diakali, lan praktis babagan kepriye mbukak program metrik sing dipercaya tim tinimbang diwedeni.

## Kanggo sapa buku iki

Pamirsa utama yaiku wong sing milih apa sing diukur organisasi: pimpinan rekayasa, insinyur staff lan principal, tim platform lan DevOps, lan manajer program lan produk. Pamirsa kapindho yaiku insinyur apa wae sing kepengin ngerti nalar ing mburi dashboard sing dijaluk dipindhah, lan kepriye nantang metrik sing wis mandheg ngladeni tujuane. Sampeyan ora perlu maca saka awal nganti pungkasan. Saben topik ngadeg dhewe, nyatakake prinsip dhisik, lan rampung karo poin praktis, model kematangan, lan referensi.

## Carane buku diatur

Buku dipérang dadi **bagian** (angka bulat) lan **topik** (desimal). Topik **N.0** nggenalake saben bagian lan nerangake kepriye topik-topike gegandhengan; topik **N.1, N.2, …** nutupi topik kanthi jero.

- **Bagian 1, Dhasar Pangukuran:** kenapa ngukur babar pisan, hukum Goodhart lan psikologi gaming, milih asil ngungkuli output, tata kelola lan kepemilikan, sumber data, lan literasi statistik sing dibutuhake saben program metrik.
- **Bagian 2, Metrik Alur:** Flow Framework, flow item lan limang metrik flow, cycle time, teori antrean, metrik value stream Lean klasik, metrik pull request lan code review, lan kerangka DORA minangka topik rujukan.
- **Bagian 3, Pengalaman Pangembang lan Kerangka SPACE:** kerangka SPACE lan limang dimensine, lan kepriye mbukak survei pengalaman pangembang tanpa dadi kontes popularitas.
- **Bagian 4, Metrik Kode lan Kualitas:** kompleksitas, cakupan lan efektivitas tes, churn lan hotspot, analisis statis, utang teknis, lan dokumentasi.
- **Bagian 5, Metrik Produk lan Bisnis:** cacat sing lolos, adopsi fitur, asil pelanggan lan bisnis, ekonomi unit, lan bali investasi.
- **Bagian 6, Metrik Keandalan, Operasi, lan Keamanan:** SLI, SLO, lan error budget, metrik insiden, on-call lan kapasitas, lan metrik keamanan lan kerentanan.
- **Bagian 7, Metrik ing Jaman AI:** pergeseran paradigma AI generatif, kepriye ngukur pangembangan sing dibantu AI, risiko inflasi metrik, lan kenapa telemetri asil dadi lintang lor nalika output dadi murah.
- **Bagian 8, Mbangun Program Metrik:** ngrancang dashboard, bangun versus tuku, ngluncurake metrik tanpa nuwuhake rasa wedi, model kematangan, lan peta dalan adopsi incremental.
- **Bagian 9, Lampiran:** glosarium, rujukan definisi lan rumus metrik, daftar cek, cithakan, penilaian dhiri kematangan, referensi, lan indeks.

## Prinsip pituduh

Wolung prinsip mbentuk balung buku iki:

1. **Ukuran sing dadi target mandheg dadi ukuran sing apik.** Rancang nglawan hukum Goodhart saka wiwitan, dudu sawise distorsi muncul.
2. **Asil ngungkuli output ngungkuli aktivitas.** Bobotana saben set metrik menyang apa sing owah kanggo pelanggan utawa bisnis, dudu apa sing diasilake tim utawa sepira sibuk.
3. **Saben metrik sing diinsentifake butuh pager pengaman.** Pasangna kacepetan karo kualitas, throughput karo stabilitas, lan aja ngoyak siji angka piyambak.
4. **Ukuren sistem, dudu wong.** Metrik sing nyalahake individu ngrusak kapercayan lan ngundang gaming; metrik sing mbukak kendala sistem ngundang perbaikan.
5. **Pilih instrumentasi tinimbang laporan dhewe yen bisa, lan laporan dhewe yen ora bisa.** Cacah deployment teka saka pipeline; kepuasan teka saka takon.
6. **Metrik entuk panggonane utawa dipensiunake.** Saben tile ing dashboard larang perhatian. Pangkas kanthi sengaja.
7. **Definisi luwih penting tinimbang dashboard.** Rong tim sing ngitung "lead time" kanthi beda bakal mbuwang wektu luwih akeh debat babagan angka tinimbang tumindak.
8. **AI generatif iku alesan kanggo mriksa maneh, dudu mung nyetel baseline maneh.** Nalika output dadi murah, metrik sing dibangun ing sakubenge volume output butuh pager pengaman anyar, dudu mung target anyar.

## Tema nyilang topik

[Hukum Goodhart](https://en.wikipedia.org/wiki/Goodhart%27s_law) yaiku siji tema sing mlaku ing saben bagian buku iki, dudu mung topik 1.2. Saben topik kulawarga metrik nyatakake kepriye metrik sing diliputi diakali lan pager pengaman apa sing nangkep. Kewajiban pelaporan pamarentah lan perusahaan, ing ngendi metrik bisa nggawa bobot statutori utawa kontraktual, dianggep minangka input desain ing saindhenging, dudu pikiran sing mburi sing diwatesi ing siji topik.

## Carane nggunakake

Adopsi kanthi incremental; aja big-bang dashboard marang tim sing durung tau duwe. Miwiti ing ngendi lara paling gedhe, gunakna model kematangan saben topik kanggo nemokake posisimu kanthi jujur, lan ben peta dalan adopsi (topik 8.5) ngurutake karya. Tujuane dudu tembok bagan. Iku organisasi sing bisa ngomong, kanthi bukti, apa sing ditindakake bisa kerja, lan percaya angkane dhewe cukup kanggo tumindak.

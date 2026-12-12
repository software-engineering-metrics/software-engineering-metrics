# 8.1 Ngrancang dashboard metrik rekayasa

## Ringkesan lan motivasi

Saben metrik sing dibahas buku iki pungkasane kudu manggon ing panggonan nyata sing sejatine dideleng wong, lan [dashboard](https://en.wikipedia.org/wiki/Dashboard_(business)) sing dirancang ala bisa mbatalake karya ati-ati saben topik sadurunge: metrik sing jujur, diatur kanthi apik, lan dipasangake pager pengaman sing dipresentasekake kanthi ora jujur, rame, utawa marang pamirsa sing salah ngasilake persis kebingungan lan ora percaya sing wis ditindakake buku iki kanggo nyegah. Topik iki babagan kerajinan spesifik desain dashboard: milih apa sing ditampilake marang sapa, nggambarake kanthi jujur, lan nata kabeh artefak supaya sejatine digunakake kanggo nggawe keputusan tinimbang diabaikan utawa, luwih ala, disalahwaca.

Disiplin utama sing disaranake topik iki yaiku desain khusus-pamirsa. Dashboard sing dibangun kanggo standup saben dina tim rekayasa individu butuh metrik beda, granularitas beda, lan kepadhetan visual beda tinimbang sing dibangun kanggo review eksekutif kuartalan, lan siji dashboard ukuran-siji-kanggo-kabeh sing nyoba nglayani loro pamirsa biasane ora nglayani salah siji kanthi apik. Topik iki nganggep desain dashboard minangka disiplin desain sejati, dudu mung pikiran sekunder pelaporan, ngandelake prinsip kajujuran statistik topik 1.6 sajrone: saben pilihan visualisasi salah siji mbantu utawa ngalangi kemampuan pamaca nggawe kesimpulan sing bener saka data.

Kanggo tim gedhe, desain dashboard ing ngendi pager pengaman tingkat-metrik individu buku iki salah siji slamet menyang praktik utawa ilang. Organisasi enterprise sing ngoperasikake puluhan dashboard tim butuh konsistensi tanpa kekakuan, standar bareng sing isih ngidini kabutuhan spesifik saben pamirsa dicukupi; organisasi pamarentah, sing dashboarde bisa ngadhepi pengawasan umum utawa dadi dhasar pelaporan pengawasan, butuh standar visualisasi jujur sing disaranake topik iki ditrapake kanthi ketatan khusus, amarga grafik nyasarake sing ditemokake reviewer njaba ngrusak kredibilitas ngluwihi metrik spesifik sing kalebu.

## Prinsip utama

- **Rancang kanggo pamirsa lan keputusan spesifik, dudu kanggo cakupan komprehensif.** Dashboard sing nyoba nglayani kabeh wong biasane ora nglayani sapa wae kanthi apik.
- **Saben pilihan visualisasi salah siji mbantu utawa aktif nyasarake.** Trapna kajujuran statistik topik 1.6 kanthi ketat: tren sejati, sumbu jujur, ketidakpastian katon.
- **Metrik sing sithik lan dipilih kanthi apik ngalahake cakupan komprehensif.** Prinsip mlaku buku iki, saka topik 1.1 maju, langsung ditrapake kanggo desain dashboard.
- **Dashboard butuh pemilik lan irama review**, persis kaya metrik sing diatur liyane (topik 1.4), utawa bakal bosok dadi artefak sing ora dijaga lan ora dipercaya.
- **Pasangan pager pengaman kudu ana ing tampilan sing padha.** Ora tau misahake metrik sing diinsentifake saka pager pengamane menyang dashboard beda utawa bagean beda.

## Rekomendasi

### Rancang dashboard sing beda kanggo pamirsa lan keputusan sing beda

Bangun tampilan kapisah lan khusus-tujuan tinimbang siji dashboard sing nglayani saben pamirsa: dashboard operasional tingkat tim (irama saben dina utawa minggu, metrik pangiriman lan kualitas sing granular kanggo kabutuhan tim dhewe), dashboard pimpinan (irama saben sasi utawa kuartal, dibobot-asil miturut topik 7.4, metrik luwih sithik, konteks luwih akeh), lan, ing ngendi relevan, dashboard sing madhep njaba (kanggo pelanggan, badan pengawas, utawa publik, diatur kanthi ati-ati miturut ketatan skala-akibat topik 1.4). Saben nglayani keputusan beda lan kudu dirancang khusus kanggo keputusan kuwi, dudu minangka tampilan sing disaring saka siji dashboard induk.

### Trapna standar visualisasi jujur kanthi konsisten

Ngetutake prinsip kajujuran statistik topik 1.6 minangka syarat desain sing keras, dudu polesan opsional: wiwiti sumbu nilai ing nol kajaba ana pengecualian sing dinyatakake lan katon didokumentasi, tampilna tren ing wektu tinimbang siji potret, gunakna median lan persentil tinimbang rata-rata kanggo data sing miring, lan cathet konteks (deploy, insiden, owah-owahan organisasi) supaya pamaca bisa mbedakake pergeseran sejati saka gangguan. Ngindhari manipulasi grafik spesifik sing dijenengake topik 1.6 langsung: sumbu ganda sing nuduhake korelasi palsu, rentang tanggal sing dipilih-pilih, lan efek 3-D sing ngowahi proporsi.

### Ora tau misahake metrik saka pager pengaman sing dipasangake ing antarane tampilan sing beda

Ngetutake prinsip pasangan-pager-pengaman topik 1.2 minangka aturan desain dashboard sing keras: frekuensi deployment lan change failure rate (topik 2.10) kalebu ing tampilan sing padha, tansah katon bareng, ora tau dipecah ing dashboard "kacepetan" lan dashboard "kualitas" kapisah sing bisa dideleng pamirsa beda kanthi piyambak-piyambak. Iki dudu preferensi tata letak minor; misahake metrik saka pager pengamane ing dashboard beda nggawe maneh persis risiko paparan-insentif sing diperingatake topik 1.2, sanajan loro angka kuwi sacara teknis dilacak ing endi wae.

### Wenehi pemilik sing dijenengi lan irama review kanggo saben dashboard

Trapna disiplin tata kelola topik 1.4 langsung marang artefak dashboard dhewe, ora mung marang metrik individu sing ditampilake: jenengana pemilik sing tanggung jawab kanggo akurasi lan relevansi dashboard sing terus-terusan, lan setel irama review ing ngendi metrik ditambah, dipensiunake, utawa dipikirake maneh. Dashboard tanpa pemilik bosok persis kaya metrik tanpa pemilik (topik 1.4), nglumpukake tile basi sing ora ana sapa wae sing duwe wewenang utawa tanggung jawab kanggo dipangkas.

### Lebokna pernyataan eksplisit lan katon babagan apa dashboard ora kanggo

Ngetutake pembedaan diagnostik-versus-evaluatif topik 1.1, nyatakna langsung lan katon ing dashboard apa wae sing metrike bisa masuk akal disalahgunakake kanggo evaluasi individu, persis apa dashboard ora kanggo: "metrik iki nggambarake kesehatan tim lan sistem; ora digunakake ing review kinerja individu." Pernyataan eksplisit iki, ditrapake utamane ing dashboard apa wae sing ngemot data aktivitas (topik 3.4) utawa data beban on-call (topik 6.3), iku pilihan desain cilik kanthi efek gedhe banget kanggo nyegah persis drift evaluatif sing diperingatake buku iki sajrone.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Siji dashboard komprehensif kanggo kabeh pamirsa | Gampang dibangun lan dijaga siji artefak | Ora nglayani pamirsa spesifik apa wae kanthi apik; nggegirisi kanggo sawetara, ora cukup kanggo liyane |
| Dashboard khusus-pamirsa | Saben nglayani keputusan nyata kanthi apik | Luwih akeh artefak kanggo dibangun, dijaga, lan dijaga tetep konsisten |
| Cakupan metrik komprehensif ing saben tampilan | Ora ana sing kelewatan | Kesel dashboard; ngubur metrik sing sejatine penting kanggo keputusan pamirsa kuwi |
| Pilihan metrik minimal lan didorong keputusan saben dashboard | Fokus, bisa ditindakake, luwih gampang dipercaya | Mbutuhake disiplin kurasi sing sengaja lan ngrisiko ngilangi sing relevan |

Ketegangan utama yaiku **komprehensif versus fokus**, ketegangan dhasar topik 1.1 ditrapake khusus kanggo desain dashboard. Dashboard komprehensif rumangsa luwih aman, ora ana sing ditinggal, nanging biasane nglayani pamirsa sejatine luwih ala tinimbang sing fokus sing dibangun khusus ing sakubenge keputusan sing kudu digawe pamirsa kuwi. Selesekna ketegangan kuwi kanthi mbangun pirang-pirang dashboard khusus-tujuan tinimbang siji komprehensif, nampa biaya pangreksan tambahan moderat saka pirang-pirang artefak fokus minangka ijol-ijolan saben siji sejatine migunani kanggo pamirsa sing dituju.

## Pitakon kanggo dirembug karo tim

1. **Apa dashboard kita saiki nyoba nglayani pirang-pirang pamirsa sekaligus, lan yen ya, sapa sing sejatine dilayani kanthi apik?** Telusuri dashboard sing wis ana lan identifikasi pamirsa utama sejati versus pamirsa sing dituju; ora cocog ing kene iku umum lan pantes dijenengake langsung.

2. **Apa ana dashboard kita sing misahake metrik sing diinsentifake saka pager pengaman sing dipasangake menyang tampilan beda?** Audit dashboard saiki khusus kanggo pola iki, mriksa saben metrik DORA Bagian 2 lan pasangane minangka titik wiwitan.

3. **Apa visualisasi dashboard kita bakal lulus standar visualisasi jujur topik 1.6: sumbu adhedhasar-nol, tren tinimbang potret, median tinimbang rata-rata kanggo data miring?** Tinjaunen grafik saiki sejatimu marang daftar cek iki langsung.

4. **Apa saben dashboard sing kita jaga duwe pemilik sing dijenengi lan irama review, utawa sawetara mung ana tanpa sapa wae sing tanggung jawab njaga tetep akurat lan relevan?** Yen dashboard apa wae ora duwe pemilik sing dijenengi, celah kuwi pantes ditutup langsung, amarga dashboard tanpa pemilik bosok persis kaya metrik tanpa pemilik.

5. **Apa dashboard apa wae sing metrike bisa masuk akal disalahgunakake kanggo evaluasi individu nyatakake kanthi eksplisit apa dashboard ora kanggo?** Priksa dashboard apa wae sing ngemot data aktivitas utawa beban on-call khusus kanggo pernyataan eksplisit iki.

6. **Yen kita ngrancang ulang dashboard kita saka nol dina iki, pamirsa demi pamirsa, miwiti saka keputusan sing kudu digawe saben pamirsa, pira beda asile katon saka sing saiki ana?** Eksperimen pikiran iki asring mbukak pira struktur dashboard wis nglumpuk liwat inersia tinimbang desain sing sengaja.

## Pandhangan miturut sektor

**Startup.** Siji dashboard prasaja biasane cocog ing skala iki, amarga kabeh tim lan pimpinan asring klompok cilik wong sing padha sing nggawe keputusan sing umume padha. Fokusna ing standar visualisasi jujur lan pernyataan ora-kanggo-evaluasi eksplisit sanajan ing skala cilik, amarga kebiasaan iki luwih gampang ditetepake awal tinimbang dipasang maneh mengko.

**Usaha cilik.** Umume piranti off-the-shelf nyedhiyakake dashboard standar sing wajar; disiplin utama yaiku nyuda menyang metrik sing sithik sing sejatine menehi informasi marang keputusan nyata kanggo bisnismu spesifik, tinimbang nampilake saben metrik sing kebeneran diitung piranti kanthi standar.

**Perusahaan gedhe.** Konsistensi tanpa kekakuan iku tantangan utama ing kene: puluhan dashboard tim butuh cukup standar bareng (aturan visualisasi jujur, pasangan pager pengaman, disiplin kepemilikan) supaya dipercaya lan bisa dibandhingake, nalika isih ngidini kabutuhan operasional spesifik saben tim mbentuk tampilane dhewe. Investasia ing standar desain dashboard bareng, ditegakake liwat tata kelola (topik 1.4), tinimbang salah siji cithakan kaku ukuran-siji-kanggo-kabeh utawa dashboard lokal tanpa struktur lan ora konsisten.

**Pamarentah.** Dashboard sing madhep njaba utawa pengawasan butuh ketatan khusus ing visualisasi jujur lan dokumentasi tata kelola eksplisit, amarga grafik nyasarake sing ditemokake reviewer njaba ngrusak kredibilitas institusi ngluwihi metrik spesifik sing kalebu. Trapna standar paling dhuwur saka rekomendasi topik iki marang dashboard apa wae sing madhep njaba khusus.

## Conto

**Perusahaan gedhe.** Perusahaan teknologi logistik, pirang-pirang taun, njaga siji dashboard "kesehatan rekayasa" sing dideleng loro-lorone tim rekayasa individu lan tim pimpinan eksekutif, kanthi luwih saka patang puluh tile sing nutupi saka cacah commit individu nganti asil bisnis kuartalan. Ora ana siji-sijine pamirsa sing nemokake tenan migunani: insinyur ngabaikan tile asil-bisnis minangka ora relevan karo karya saben dina, lan eksekutif kewalahan karo metrik pangiriman granular tanpa konteks kanggo interpretasi. Mecah dadi dashboard operasional tim enem-tile sing fokus lan dashboard pimpinan wolung-tile kapisah, loro-lorone ngetutake pasangan-pager-pengaman lan standar visualisasi jujur topik iki, ngasilake keterlibatan sing luwih dhuwur kanthi kaukur lan, kritis, eksekutif nglaporake kanggo pisanan bisa nerangake apa tegese angka-angka nalika ditakoni pimpinane dhewe.

**Pamarentah.** Dashboard layanan digital sing madhep publik sawijining pamarentah negara bagian wis dikritik kanthi umum amarga grafik sing nuduhake wektu pangolahan "rata-rata" nggunakake sumbu y sing dipotong sing kanthi visual nggedhekake perbaikan moderat, pelanggaran standar visualisasi jujur topik 1.6 sing wartawan teknologi njaba wis nangkep lan nglaporake. Dashboard lembaga sing dirancang ulang, dibangun kanthi eksplisit marang standar topik iki, sumbu adhedhasar-nol, median tinimbang rata-rata kanggo data wektu-pangolahan sing miring-tengen, lan konteks sing dicathet kanthi cetha kanggo owah-owahan sing nonjol, kanthi khusus dipuji ing artikel tindak lanjut minangka model presentasi data sektor publik sing transparan, langsung mulihake kredibilitas sing wis dirusak grafik sing nyasarake sadurunge.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka dashboard khusus-pamirsa lan dirancang kanthi jujur yaiku panggunaan sejati lan kapercayan sejati: conto perusahaan logistik ing ndhuwur nuduhake biaya langsung dashboard tunggal sing dirancang ala, keterlibatan kurang saka loro pamirsa sing dituju, lan keuntungan langsung saka desain ulang, keterlibatan sing luwih dhuwur kanthi kaukur sawise saben pamirsa entuk tampilan sing sejatine dibangun kanggo keputusane dhewe.

Total biaya kepemilikan yaiku upaya desain lan pangreksan kanggo pirang-pirang dashboard khusus-tujuan tinimbang siji artefak komprehensif, ditambah disiplin tata kelola terus-terusan (kepemilikan sing dijenengi, irama review) sing disaranake topik iki. Biaya kuwi moderat dibandhingake risiko dashboard sing ora digunakake, utawa luwih ala, sing aktif nyasarake pamirsane lan ngrusak kredibilitas, kaya conto pamarentah ing ndhuwur nuduhake kanthi konkret.

## Anti-pola lan jebakan

- **Siji dashboard sing nyoba nglayani saben pamirsa:** biasane ora nglayani sapa wae kanthi apik.
- **Misahake metrik sing diinsentifake saka pager pengamane ing antarane tampilan beda:** nggawe maneh risiko paparan-insentif sing diperingatake topik 1.2.
- **Pilihan visualisasi sing ora jujur:** sumbu sing dipotong, rentang tanggal sing dipilih-pilih, lan sumbu ganda kabeh nyasarake pamaca, kadhang kanthi akibat reputasi nyata.
- **Ora ana pemilik sing dijenengi utawa irama review kanggo dashboard dhewe:** artefak bosok persis kaya metrik tanpa pemilik.
- **Ora ana pernyataan eksplisit babagan apa dashboard ora kanggo:** ngundang drift evaluatif sing diperingatake buku iki sajrone.
- **Cakupan tile komprehensif tinimbang kurasi fokus lan didorong keputusan:** ngasilake kesel dashboard lan ngubur apa sing sejatine penting.

## Model kematangan

- **Tingkat 1, Miwiti:** Siji dashboard sing ora dikurasi, yen ana, nglayani kabeh pamirsa kanthi ala, tanpa standar visualisasi jujur utawa pasangan pager pengaman.
- **Tingkat 2, Ngembangake:** Sawetara tampilan khusus-pamirsa ana, nanging standar visualisasi ora konsisten lan kepemilikan ora cetha.
- **Tingkat 3, Standarisasi:** Dashboard khusus-pamirsa kanthi standar visualisasi jujur lan pasangan pager pengaman sing konsisten wis mapan saindhenging organisasi, saben duwe pemilik sing dijenengi.
- **Tingkat 4, Ngatur:** Dashboard ditinjau ing irama reguler, kanthi pernyataan ora-kanggo-evaluasi eksplisit ing ngendi relevan, lan tile basi dipangkas kanthi aktif.
- **Tingkat 5, Orkestrasi:** Praktik desain dashboard organisasi iku kapabilitas sing dipercaya lan diatur kanthi apik, lan organisasi bisa nuduhake conto spesifik ing ngendi dashboard sing jujur lan dirancang kanthi apik mulihake utawa mbangun kapercayan pemangku kepentingan.

## Gagasan kanggo dirembug

1. Sapa pamirsa utama sejati dashboard kita saiki, versus pamirsa sing dituju?
2. Apa ana dashboard kita sing misahake metrik saka pager pengamane?
3. Apa grafik kita saiki bakal lulus audit visualisasi jujur?
4. Apa saben dashboard sing kita jaga duwe pemilik sing dijenengi lan akuntabel kanthi cetha?
5. Kaya apa desain ulang dashboard kita saka nol lan pamirsa-dhisik?

## Poin utama

- Rancang **dashboard khusus-pamirsa** kanggo keputusan spesifik, dudu siji artefak komprehensif sing nyoba nglayani saben wong.
- Trapna **standar visualisasi jujur** (topik 1.6) minangka syarat keras: sumbu adhedhasar-nol, tren tinimbang potret, median tinimbang rata-rata kanggo data miring.
- **Ora tau misahake metrik sing diinsentifake saka pager pengamane** ing antarane tampilan beda; jaga pasangan pager pengaman ing dashboard sing padha.
- Wenehi **pemilik sing dijenengi lan irama review** kanggo saben dashboard, persis kaya sing dibutuhake topik 1.4 kanggo metrik sing diatur apa wae.
- Nyatakna kanthi eksplisit **apa dashboard ora kanggo**, utamane ing ngendi data aktivitas utawa beban operasional bisa disalahgunakake kanggo evaluasi individu.

## Referensi lan bacaan luwih lengkap

- *The Visual Display of Quantitative Information*, dening Edward R. Tufte (teks dhasar babagan visualisasi data sing jujur lan integritas dhuwur).
- *Storytelling with Data*, dening Cole Nussbaumer Knaflic (desain dashboard lan grafik praktis kanggo pamirsa bisnis).
- *Information Dashboard Design*, dening Stephen Few (prinsip desain khusus-dashboard kanggo komunikasi sing efektif lan jujur).
- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (disiplin pasangan-metrik sing ditrapake topik iki langsung marang tata letak dashboard).

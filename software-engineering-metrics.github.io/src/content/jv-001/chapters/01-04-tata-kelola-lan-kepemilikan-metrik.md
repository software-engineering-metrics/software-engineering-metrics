# 1.4 Tata kelola lan kepemilikan metrik

## Ringkesan lan motivasi

Metrik tanpa pemilik iku perdebatan permanen sing mung nunggu kedadeyan. Rong tim ngitung "pangguna aktif" kanthi beda lan ngentekake rapat kanggo nyocogake angka tinimbang ngatur tren; ubin dashboard sing ora dijaga ana wong meneng-meneng dadi basi pirang-pirang sasi sadurunge ana sing weruh; metrik sing asline dibangun kanggo diagnosis siji tim dijupuk tim liya kanggo tujuan sing definisi asline ora tau dirancang kanggo ndhukung. Ora ana saka iki masalah pangukuran ing pangertèn statistik. Iku masalah tata kelola, lan bisa dipecahake nganggo disiplin sing padha sing wis ditrapake organisasi marang kode: kepemilikan eksplisit, [sumber kasunyatan](https://en.wikipedia.org/wiki/Single_source_of_truth) sing didokumentasikake, lan proses review.

Tata kelola dudu birokrasi kanggo birokrasi. Iku sing nggawe program metrik slamet saka kontak karo skala organisasi. Siji tim bisa njaga definisi metrik ing sirahe wong lan mbenerake geseran liwat obrolan saben dina. Organisasi kanthi puluhan tim, saben ngasilake lan ngonsumsi metrik, ora bisa. Tanpa tata kelola, definisi geser meneng-meneng, metrik nambah tanpa ana sing ngresiki, lan nalika pimpinan weruh rong laporan ora cocog, biaya nyocogake wis dibayar kaping pirang-pirang ing rapat sing mbuwang-mbuwang lan kapercayan sing terkikis.

Kanggo organisasi perusahaan lan pamarentah, tata kelola nggawa bobot tambahan amarga metrik saya akeh menehi informasi marang keputusan kanthi akibat nyata, alokasi anggaran, pelaporan kinerja umum, kontrak vendor, sing ngluwihi umur wong siji sing mbangun dashboard asli. Piagam metrik sing slamet saka pergantian staf, sing bisa diwaca lan dimangerteni anggota tim anyar apa wae, yaiku sing njaga angka organisasi tetep ateges padha limang taun saka saiki kaya saiki.

## Prinsip utama

- **Saben metrik duwe persis siji pemilik.** Kepemilikan bareng iku ora ana kepemilikan; nalika kabeh wong duwe definisi, ora ana sing njaga.
- **Metrik duwe siji sumber kasunyatan.** Rong sistem ngitung metrik sing padha kanthi beda iku kegagalan tata kelola sing mung nunggu muncul.
- **Tata kelola ditulis, dudu kawruh lisan.** Piagam metrik sing mung ana ing ingatan wong ora slamet saka kepergiane.
- **Pensiun penting kaya adopsi.** Program metrik sing sehat ngresiki kanthi sengaja kaya tuwuh.
- **Tata kelola skala karo akibat, dudu karo cacah metrik.** Metrik sing nyuplai laporan umum butuh tata kelola sing luwih abot tinimbang sing digunakake siji tim kanggo debug sprint dhewe.

## Rekomendasi

### Tulis piagam metrik kanggo saben set metrik sing nyabrang wates tim

**Piagam metrik** yaiku dokumen cekak lan urip sing nyatakake tujuan set metrik, non-tujuan eksplisit (pembedaan diagnostik-versus-evaluatif topik 1.1 kalebu ing kene), pemilik lan sumber kasunyatan saben metrik, lan irama review. Gawe siji kaca. Berkas [conto-piagam-metrik.md](../examples/metrics-charter-example.md) ing repositori pendamping buku iki nuduhake wujude. Piagam sing cekak mangkono diwaca; piagam sing nyebar dadi dokumen kebijakan ora.

### Tetepake pemilik kanthi jeneng kanggo saben metrik, dudu tim

"Tim platform duwe metrik iki" nyebar tanggung jawab nganti ora ana sing bener-bener njaga. Jenengi wong utawa peran khusus sing akuntabel. Pemilik kuwi tanggung jawab supaya definisi metrik tetep akurat, instrumentasi tetep sehat, lan mangsuli pitakon "kenapa angka iki katon salah" nalika mesthi bakal muncul. Kepemilikan bisa lan kudune gilir nalika wong ngganti peran, nanging piagam kudu tansah nyebutake pemilik saiki, ora tau ninggalake kolom kosong.

### Tetepake siji sumber kasunyatan saben metrik lan larang etungan paralel

Nalika rong sistem ngitung metrik sing jenenge padha kanthi beda, contone siji tim ngitung "pangguna aktif" saka login lan liyane saka panggilan API, ora cocog kuwi larang luwih akeh ing rapat penyesuaian tinimbang biaya sarujuk ing siji sumber kasunyatan ing wiwitan. Jenengi sistem otoritatif kanggo saben metrik ing piagam, lan anggep etungan liyane saka metrik sing padha minangka bug sing kudu didandani utawa metrik sing jenenge beda sing kudu diganti jenenge.

### Bangun review pensiun menyang irama tata kelola

Program metrik sing mung nambah metrik nglumpukake kekacauan dashboard sing ora ana sing bisa tumindak (topik 1.1). Ing saben review tata kelola, bareng ngusulake metrik anyar, takon endi sing ana sing ora menehi informasi marang keputusan ing rong siklus pungkasan lan dadi calon pensiun. Pensiun dudu kegagalan; iku disiplin sing padha sing ditrapake basis kode sing sehat marang kode mati.

### Skalakake ketat tata kelola karo akibat, dudu karo volume

Ora saben metrik butuh proses sing padha. Metrik sing digawe siji tim kanggo debug sprint dhewe meh ora butuh tata kelola ngluwihi tim ngerti tegese. Metrik sing nyuplai scorecard eksekutif, laporan kinerja umum, utawa kompensasi individu butuh definisi sing didokumentasikake, pemilik kanthi jeneng, jejak audit, lan persetujuan sadurunge tayang. Cocogake bobot proses sampeyan karo akibat yen metrik salah, dudu karo pira metrik ana.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Ora ana tata kelola formal | Cepet, overhead murah kanggo tim cilik | Definisi geser; kepemilikan nyebar; dashboard nyebar tanpa kontrol |
| Piagam entheng saben set metrik | Murah, bisa diwaca, skala karo organisasi | Mbutuhake disiplin supaya tetep saiki; bisa dilewati ing sangisor tekanan tenggat |
| Dewan tata kelola metrik pusat sing abot | Konsistensi kuwat, jejak audit kuwat | Alon nyetujoni metrik anyar; bisa dadi bottleneck sing dilewati tim |
| Tata kelola sing diskalakake karo akibat | Cocogake upaya karo risiko nyata | Mbutuhake pertimbangan kanggo ngklasifikasikake akibat kanthi bener; bisa diakali kanthi ngremehake taruhan |

Ketegangan utama yaiku **konsistensi versus kacepetan**. Tata kelola pusat sing abot ngasilake metrik sing bisa dipercaya lan konsisten nanging nyuda kacepetan tim persis nalika pengin nginstrumentasi sawijining perkara kanthi cepet kanggo mangsuli pitakon urgen. Atasi ketegangan kanthi nyekalake bobot tata kelola karo akibat: ayo tim nginstrumentasi kanthi bebas kanggo panggunaan diagnostik dhewe, lan mbutuhake disiplin piagam lengkap, kepemilikan, lan persetujuan mung nalika metrik nyabrang wates tim utawa nyuplai panggunaan evaluatif utawa umum.

## Pitakon kanggo dirembug karo tim

1. **Apa saben metrik sing nyabrang wates tim duwe pemilik kanthi jeneng, lan apa pemilik kuwi bakal ngenali awake dhewe minangka akuntabel yen ditakoni saiki?** "Tim platform duwe" dudu jawaban; wong utawa peran khusus iku. Audit metrik lintas-tim sampeyan lan priksa apa pemilik sing dijenengi, yen ana, bener-bener ngerti yen dheweke nanggung tanggung jawab kuwi.

2. **Ing ngendi kita saiki ngitung metrik sing jenenge padha kanthi rong cara beda, lan pira wektu sing wis dientekake kanggo nyocogake ora cocog kuwi?** Iki salah siji kegagalan tata kelola paling larang lan paling umum ing organisasi gedhe, lan bisa dicegah babar pisan kanthi siji sumber kasunyatan sing didokumentasikake. Gawa conto nyata yen duwe lan lacak biayane.

3. **Kapan pungkasan kita mensiunake metrik, lan apa sing micu keputusan kuwi?** Organisasi sing mung bisa nerangake carane nambah metrik, ora tau carane mbusak, lagi nglumpukake utang dashboard. Yen sampeyan ora bisa ngelingi pensiun, ora anane kuwi minangka jawaban pitakon iki.

4. **Apa proses tata kelola kita sebanding karo akibat, utawa saben metrik ngliwati bobot review sing padha ora preduli taruhan?** Tata kelola sing kakehan abot ing metrik tim taruhan murah nyuda karya tanpa manfaat keamanan; tata kelola sing kakehan entheng ing metrik sing nyuplai laporan umum utawa keputusan kompensasi iku risiko nyata. Peta metrik sampeyan saiki miturut akibat lan priksa bobot proses marang kuwi kanthi jujur.

5. **Apa sing kedadeyan marang kepemilikan metrik nalika wong sing mbangun ngganti peran utawa lunga?** Piagam metrik sing mung ana ing sirahe siji wong ilang bareng dheweke. Tes iki kanthi milih metrik lan takon apa karyawan anyar bisa, saka dokumentasi tertulis wae, mangerteni definisi, sumber kasunyatan, lan tujuane.

6. **Kepiye carane kita bakal ngerti yen definisi metrik wis meneng-meneng owah?** Owah-owahan carane angka diitung, tanpa owah jeneng utawa cathetan ing riwayate, meh ora katon nganti ana wong mbandhingake data lawas lan anyar lan nemokake diskontinuitas sing ora bisa diterangake. Rembugen apa metrik sampeyan saiki nggawa wujud log owah-owahan apa wae.

## Pandhangan miturut sektor

**Startup.** Tata kelola formal biasane kakehan kanggo tim limang wong ing ngendi kabeh wong wis ngerti tegese saben angka. Siji disiplin sing pantes diadopsi awal sanajan mangkono yaiku njenengi siji pemilik saben metrik kanthi tulisan, amarga regane meh ora ana lan nyegah kebingungan nalika sawetara karyawan pisanan gabung lan wiwit takon tegese angka.

**Usaha cilik.** Tata kelola ing kene biasane tegese milih, lan tetep karo, siji piranti minangka sumber kasunyatan kanggo saben metrik tinimbang ngidini spreadsheet lan dashboard bawaan platform geser meneng-meneng. Tulis piagam minangka dokumen bareng tunggal, sanajan informal, supaya karyawan anyar bisa nemokake tegese angka tanpa takon nang endi-endi.

**Perusahaan gedhe.** Iki ing ngendi tata kelola mbayar. Standarisasi definisi ing unit bisnis, mbutuhake piagam kanggo apa wae sing nyuplai scorecard eksekutif, lan bangun review pensiun menyang irama tata kelola sing bola-bali, amarga kekacauan dashboard ing skala iki cepet dadi larang, ing biaya pangopènan lan ing ilange kredibilitas nalika rong divisi nglaporake angka sing bertentangan kanggo perkara sing padha.

**Pamarentah.** Tata kelola ing kene asring duwe dimensi hukum utawa audit: ukuran kinerja sing diterbitake bisa kudu nyukupi syarat pelaporan statutori, lan owah-owahan definisi bisa nggawa akibat politik nyata. Dokumentasikake metodologi kanthi umum, ethok definisi ing periode laporan kajaba owah-owahan dhewe dibenerake kanthi umum, lan anggep audit independen babagan definisi metrik, dudu mung nilai saiki, minangka praktik tata kelola permanen.

## Conto

**Perusahaan gedhe.** Perusahaan piranti lunak multinasional nemokake, sajrone integrasi pasca-akuisisi, yen rong unit bisnis paling gedhe nemtokake "frekuensi deployment" kanthi beda: siji ngitung saben push menyang lingkungan staging, liyane mung ngitung rilis produksi. Pimpinan wis mbandhingake kinerja pangiriman rong unit nganggo angka sing ora bener-bener bisa dibandhingake luwih saka setaun. Solusine yaiku dewan tata kelola metrik saindhenging perusahaan sing nerbitake glosarium tunggal definisi metrik (dicerminake ing topik 9.2 buku iki), mbutuhake saben tim nyertifikasi kepatuhan, lan mensiunake definisi lokal sing ambigu sajrone sakuartal.

**Pamarentah.** Kantor statistik nasional sing tanggung jawab nerbitake dashboard kinerja layanan digital nemokake yen owah-owahan carane "rampung ing SLA" diitung, digawe meneng-meneng dening tim rekayasa sing mbenerake apa sing dianggep bug, wis nggeser angka kepatuhan utama sawetara persentase tanpa dokumentasi umum babagan owah-owahan. Kantor nggawe proses kontrol owah-owahan formal kanggo definisi metrik apa wae sing nyuplai laporan umum: owah-owahan sing diusulake butuh alasan sing didokumentasikake, perbandhingan sadurunge-lan-sawise sing diterbitake bareng owah-owahan, lan persetujuan saka pejabat akuntabel kanthi jeneng, nutup jurang sing ngidini owah-owahan sadurunge liwat tanpa dingerteni.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali saka tata kelola yaiku ngindhari biaya penyesuaian. Saben jam sing dientekake ing rapat ing ngendi rong tim padu argumen angka sapa sing bener iku jam sing tata kelola sing disiplin, siji sumber kasunyatan, pemilik kanthi jeneng, bakal nyegah babar pisan. Ing skala perusahaan, biaya iki nambah ing puluhan tim lan bisa nelan bagean sing bener-bener signifikan saka perhatian pimpinan marang masalah sing siji piagam saben set metrik bakal ngindhari.

Total biaya kepemilikan praktik tata kelola entheng, piagam, pemilik kanthi jeneng, review periodik, iku sithik lan biasane ing ngarep. Alternatife, nemokake setaun ing inisiatif gedhe yen angka sing dipercaya pimpinan ora tau bener-bener bisa dibandhingake, larang luwih akeh, ing analisis sing mbuwang-mbuwang lan ing karusakan kredibilitas saka mbenerake cathetan umum utawa internal sawise kedadeyan.

## Anti-pola lan jebakan

- **Kepemilikan tim tinimbang kepemilikan wong kanthi jeneng:** nyebar akuntabilitas nganti ora ana sing bener-bener njaga definisi.
- **Etungan paralel metrik nominal sing padha:** njamin ora cocog pungkasane lan penyesuaian larang.
- **Piagam sing mung ana ing sirahe wong:** ilang nalika wong kuwi ngganti peran.
- **Program metrik sing mung nambah, ora tau mensiunake:** ngasilake kekacauan dashboard sing ora ana sing bisa tumindak.
- **Bobot tata kelola seragam ora preduli akibat:** nyuda karya taruhan murah nalika kurang nglindhungi metrik umum utawa sing disambungake karo kompensasi taruhan dhuwur.
- **Owah-owahan definisi meneng-meneng:** tegese metrik geser tanpa log owah-owahan, lan perbandhingan historis meneng-meneng dadi ora sah.

## Model kematangan

- **Tingkat 1, Miwiti:** Metrik ora duwe pemilik formal; definisi manggon ing ingatan individu lan geser meneng-meneng ing antarane tim.
- **Tingkat 2, Ngembangake:** Sawetara tim nulis dokumentasi informal kanggo metrik dhewe, nanging ora ana format piagam bareng utawa konsistensi lintas-tim.
- **Tingkat 3, Standarisasi:** Saben metrik sing nyabrang wates tim duwe piagam sing didokumentasikake, pemilik kanthi jeneng, lan siji sumber kasunyatan sing disepakati, ditegakake ing saindhenging organisasi.
- **Tingkat 4, Ngatur:** Irama tata kelola bola-bali ngreview metrik kanggo relevansi terus-terusan, mensiunake sing ora mbalekake biaya maneh, lan nglacak owah-owahan definisi kanthi riwayat sing katon.
- **Tingkat 5, Orkestrasi:** Tata kelola sebanding karo akibat, diotomatisasi ing ngendi bisa (katalog metrik sing menehi tandha metrik tanpa dokumentasi utawa tanpa pemilik), lan organisasi bisa nuduhake, nalika dijaluk, provenance lengkap angka apa wae sing diterbitake.

## Gagasan kanggo dirembug

1. Apa karyawan anyar bisa nemokake, saka dokumentasi wae, tegese telung metrik paling penting kita?
2. Metrik kita endi sing saiki diitung beda dening rong sistem?
3. Kapan pungkasan kita mensiunake metrik, lan kepiye carane kita mutusake?
4. Apa proses tata kelola kita luwih abot ing ngendi akibat paling dhuwur, utawa seragam?
5. Sapa sing duwe metrik madhep umum paling akibat ing organisasi kita, kanthi jeneng?

## Poin utama

- Saben metrik butuh **siji pemilik kanthi jeneng**, dudu tim, lan **siji sumber kasunyatan**, dudu etungan paralel.
- Tulis **piagam metrik** cekak lan urip kanggo set metrik apa wae sing nyabrang wates tim, nyatakake tujuan, non-tujuan, kepemilikan, lan irama review.
- **Pensiun** minangka disiplin tata kelola sing penting kaya adopsi; resiki kanthi sengaja.
- Skalakake ketat tata kelola karo **akibat**, dudu cacah metrik: proses sing luwih abot kanggo metrik umum, evaluatif, utawa sing disambungake karo kompensasi.
- Definisi metrik bisa geser meneng-meneng; lacak owah-owahan kanthi riwayat sing katon supaya kapercayan ing angka slamet saka pergantian staf.

## Referensi lan bacaan luwih lengkap

- *Data Governance: How to Design, Deploy, and Sustain an Effective Data Governance Program*, dening John Ladley (struktur tata kelola sing bisa ditrapake kanggo program metrik).
- *Measuring and Managing Performance in Organizations*, dening Robert D. Austin (disfungsi organisasi ngubengi kepemilikan lan panggunaan metrik).
- *Key Performance Indicators*, dening David Parmenter (kepemilikan metrik, disiplin definisi, lan irama review).
- Pandhuan U.S. Government Accountability Office (GAO) babagan pangukuran kinerja lan GPRA Modernization Act: tata kelola lan kontrol owah-owahan metrik sektor publik.

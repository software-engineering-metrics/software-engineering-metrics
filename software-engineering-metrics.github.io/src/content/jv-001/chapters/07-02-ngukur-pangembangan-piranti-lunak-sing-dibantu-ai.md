# 7.2 Ngukur pangembangan piranti lunak sing dibantu AI

## Ringkesan lan motivasi

Topik 7.1 netepake kenapa sawetara metrik sing wis ana ora maneh kanthi andal ngukur apa sing biyen diukur ing sangisore pangembangan sing dibantu AI. Topik iki babagan apa sing kudu diukur kanggo ngganti: kepriye ngerti, nganggo bukti nyata tinimbang kesan utawa pemasaran vendor, apa bantuan coding AI sejatine mbantu organisasimu, lan pira. Iki pitakon sing tenan penting kanthi akibat anggaran nyata, lisensi piranti AI makili biaya nyata lan terus-terusan, disiplin ekonomi unit topik 5.4 langsung ditrapake, lan organisasi sing ora bisa njawab nganggo bukti salah siji mbayar kakehan kanggo piranti sing ora mbantu utawa kurang nandur modal ing sing tenan mbantu.

Pendekatan topik iki ngandelake langsung prinsip asil-tinimbang-output topik 1.3, saiki ditrapake khusus kanggo evaluasi piranti AI. Pendekatan naif lan paling umum ngukur pangembangan sing dibantu AI miturut volume output, baris kode sing diasilake, saran sing ditampa, wektu sing disimpen saben tugas kaya sing dilaporake pangembang dhewe, persis metrik sing diperingatake topik 7.1 paling kena pergeseran iki. Pendekatan sing luwih ketat sing disaranake topik iki ngukur asil: apa bantuan AI sejatine nyuda cycle time tanpa nurunake kualitas, apa nyuda wektu sing dienggo kanggo karya sing tenan nilai kurang lan bola-bali, mbebasake kapasitas kanggo karya nilai luwih dhuwur, lan apa mengaruhi kanthi kaukur asil bisnis lan produk saka Bagian 5.

Kanggo tim gedhe, nggawe pangukuran iki bener nemtokake apa keputusan investasi piranti AI digawe adhedhasar bukti utawa klaim vendor lan momentum organisasi. Organisasi enterprise sing negosiasi kontrak piranti AI skala gedhe butuh bukti nilai sejati kanggo mbenerake belanja lan mbandhingake piranti saingan kanthi adil; organisasi pamarentah, asring ing sangisore pengawasan khusus kanggo belanja teknologi, butuh metodologi evaluasi sing ketat lan bisa dipertahanake sadurunge komitmen dana publik kanggo adopsi piranti AI ing skala.

## Prinsip utama

- **Ukur bantuan AI miturut asil, dudu volume output utawa statistik panggunaan sing dilaporake vendor.** Disiplin topik 1.3 ditrapake kanthi kekuwatan lengkap ing kene.
- **Gunakna [klompok pembanding](https://en.wikipedia.org/wiki/Treatment_and_control_groups) sejati ing ngendi bisa**, dudu mung perbandingan sadurunge-lan-sawise sing bisa dikacaukan dening garis dhasar saindhenging industri sing mundhak.
- **Wektu sing disimpen miturut laporan dhewe iku sinyal lemah piyambak.** Pasangna karo data cycle-time lan kualitas sing obyektif.
- **Ukur biaya lengkap, kalebu wektu review lan koreksi**, dudu mung kacepetan generasi.
- **Tugas beda lan insinyur beda bisa ndeleng nilai bantuan AI sing beda banget.** Ngindhari siji angka campuran saindhenging organisasi sing ndhelikake variasi iki.

## Rekomendasi

### Bangun perbandingan sejati, dudu mung potret sadurunge-lan-sawise

Ing ngendi bisa, bandhingna asil antarane klompok sing nggunakake bantuan AI lan klompok sing bisa dibandhingake sing ora nggunakake, sajrone periode sing padha, tinimbang mung mbandhingake angka sadurunge-lan-sawise organisasimu dhewe, sing ora bisa mbedakake efek bantuan AI saka owah-owahan bebarengan liyane (caveat variabel-confounding topik 1.6 langsung ditrapake). Ing ngendi klompok pembanding sejati ora praktis, paling ora bandhingna karo garis dhasar historis sing luwih dawa (bagan kontrol, miturut topik 1.6) tinimbang siji potret sadurunge-lan-sawise sing kena regresi menyang rata-rata utawa owah-owahan bebarengan sing ora gegandhengan.

### Ukur cycle time lan kualitas bareng, ora tau mung klaim kacepetan bantuan AI

Trapna disiplin topik 2.6 lan topik 2.10 langsung: lacaken apa karya sing dibantu AI obah luwih cepet liwat tahap cycle-time, lan bebarengan apa change failure rate utawa laju cacat sing lolos (topik 5.1) kanggo karya kuwi obah ing arah sing salah. Keuntungan produktivitas sejati nuduhake cycle time luwih cepet kanthi kualitas stabil utawa luwih apik; keuntungan palsu nuduhake cycle time luwih cepet kanthi kualitas mudhun, persis kompromi sing diperingatake topik 7.1, diketemokake ing kene liwat disiplin metrik-dipasangake padha sing ditrapake buku iki sajrone.

### Lebokna wektu review lan koreksi ing akuntansi biaya lengkap

Kode sing diasilake AI sing luwih cepet diprodhuksi nanging luwih alon direview, utawa sing mbutuhake koreksi lan rework luwih akeh sawise generasi awal, bisa nuduhake ora ana perbaikan cycle-time bersih sawise kabeh pipeline diukur, sanajan langkah generasi kode awal rumangsa luwih cepet banget kanggo insinyur individu. Ukur rantai cycle-time lengkap (topik 2.6), ora mung tahap coding, kanggo nangkep iki kanthi jujur tinimbang ngakoni bantuan AI adhedhasar rasa kacepetan sing dirasakake nanging ora lengkap.

### Perlakokna wektu sing disimpen miturut laporan dhewe minangka hipotesis awal, dudu kesimpulan

Laporan dhewe pangembang "iki ngirit sak jam kanggo aku" migunani minangka sinyal awal lan minangka konteks kualitatif (pendekatan kuantitatif-kualitatif gabungan topik 5.3 uga ditrapake ing kene), nanging kena bias ngelingi lan kepengin-diterima padha sing diperingatake topik 1.5 kanggo data laporan dhewe apa wae, lan ora ngandhani apa-apa babagan biaya review utawa koreksi sabanjure. Gunakna laporan dhewe kanggo ngasilake hipotesis babagan ing ngendi bantuan AI paling mbantu, banjur validasi hipotesis kuwi marang data cycle-time lan kualitas sing obyektif sadurunge nggawe kesimpulan tegas.

### Segmentasi pangukuran miturut jinis tugas lan ngindhari siji angka campuran

Bantuan coding AI mbokmenawa menehi nilai sing beda banget kanggo boilerplate lan tugas sing wis dimangerteni tinimbang kanggo pemecahan masalah sing tenan anyar lan kompleks. Ukur lan laporna miturut kategori tugas tinimbang siji rata-rata campuran saindhenging organisasi, sing bisa ndhelikake kasunyatan yen bantuan menehi nilai kuwat ing siji kategori nalika menehi nilai sithik utawa malah negatif ing liyane, informasi sing bakal ditutupi kanthi lengkap dening angka campuran.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Wektu sing disimpen miturut laporan dhewe mung | Cepet, gampang dikumpulake | Sinyal lemah; kena bias; ora nggatekake biaya review sabanjure |
| Perbandingan sadurunge-lan-sawise mung | Prasaja disiyapake | Dikacaukan dening owah-owahan bebarengan liyane utawa tren saindhenging industri |
| Klompok pembanding sejati | Bukti paling kuwat lan bisa dipertahanake | Luwih angel diatur; bisa ora mungkin kanggo rollout adopsi lengkap |
| Pangukuran asil sing disegmentasi miturut tugas | Mbukak ing ngendi nilai tenan konsentrasi | Mbutuhake upaya pelacakan lan kategorisasi sing luwih rinci |

Ketegangan utama yaiku **ketatan pangukuran versus kemungkinan praktis**. Klompok pembanding sing sejati lan dikontrol iku bukti paling kuwat nanging asring ora praktis sawise piranti wis di-rollout saindhenging organisasi tanpa klompok kontrol sing ditahan; kesan miturut laporan dhewe cepet lan gampang nanging lemah piyambak. Selesekna ketegangan kuwi kanthi nggunakake desain pembanding paling kuwat sing diidini rollout sejatimu, klompok kontrol sejati sajrone fase pilot awal yen bisa, bagan kontrol garis dhasar historis yen ora, lan nganggep laporan dhewe minangka piranti ngasilake hipotesis tinimbang tembung pungkasan, ora preduli desain pembanding endi sing pungkasane digunakake.

## Pitakon kanggo dirembug karo tim

1. **Apa kita duwe, utawa isih bisa mbangun, klompok pembanding sejati kanggo ngevaluasi adopsi piranti AI kita, utawa kita ngandelake kanthi lengkap perbandingan sadurunge-lan-sawise?** Yen klompok pembanding sejati ora tau ditetepake, rembugen apa bagan kontrol garis dhasar historis isih bisa menehi alternatif sing cukup ketat.

2. **Apa kita wis ngukur cycle time lan kualitas bareng kanggo karya sing dibantu AI, utawa kita mung duwe klaim kacepetan tanpa pengecekan kualitas sing cocog?** Tarik data apa wae sing ana lan priksa kanggo pasangan spesifik iki; yen ora ana, celah kuwi prioritas perbaikan paling dhuwur topik iki.

3. **Apa pangukuran cycle-time kita kanggo karya sing dibantu AI kalebu wektu review lan koreksi, utawa mung langkah generasi awal?** Klaim kacepetan sing mung adhedhasar wektu generasi, ora nggatekake biaya review sabanjure, ngrisiko jebakan akuntansi ora lengkap sing diperingatake topik iki langsung.

4. **Klaim wektu-sing-disimpen miturut laporan dhewe apa wae sing wis kita kumpulake, lan apa kita wis nvalidasi salah siji marang data obyektif?** Pilih klaim spesifik lan umum diulang lan priksa apa data obyektif sejatine ndhukung.

5. **Apa pangukuran kita saiki nyampur kabeh jinis tugas dadi siji angka, utawa kita ngerti kategori karya spesifik endi sing ndeleng nilai bantuan AI paling kuwat?** Yen dicampur, rembugen apa sing bisa dibukak rincian sing disegmentasi miturut tugas sing didhelikake angka saiki.

6. **Yen kita kudu mbela investasi piranti AI kita marang pemangku kepentingan finansial skeptis dina iki, nganggo bukti tinimbang kesan, apa sing bisa kita tuduhake marang dheweke?** Tes konkret iki mbukak celah antarane apa sing saiki dipercaya organisasimu babagan nilai bantuan AI lan apa sing bisa dituduhake nganggo bukti.

## Pandhangan miturut sektor

**Startup.** Panaliten klompok-pembanding resmi biasane ora praktis ing skala cilik, nanging sanajan katon prasaja lan jujur marang cycle time lan laju cacat, tinimbang ngandelake kanthi murni sepira cepet karya rumangsa, menehi sinyal sing luwih bisa diandelake kanthi bermakna tinimbang kesan piyambak.

**Usaha cilik.** Fokusna upaya pangukuran ing kategori tugas nilai paling dhuwur lan paling bola-bali dhisik, ing ngendi nilai bantuan AI paling mungkin cetha lan bisa diukur, tinimbang nyoba evaluasi komprehensif ing saben jinis karya sing ditindakake tim cilikmu.

**Perusahaan gedhe.** Pilot sing sejati lan dikontrol ing fase pilot awal, sadurunge rollout lengkap saindhenging organisasi, asring bisa dicapai ing kene lan sepadan upaya sing sengaja kanggo ngatur, amarga ngasilake bukti luwih bisa dipertahanake banget kanggo keputusan investasi piranti skala gedhe sing biasane ngetutake pilot sing sukses.

**Pamarentah.** Keputusan belanja teknologi publik, kalebu pengadaan piranti AI, asring ngadhepi pengawasan khusus lan bisa mbutuhake pembenaran biaya-manfaat resmi (topik 5.5). Bangun disiplin pangukuran sing disaranake topik iki menyang fase pilot apa wae saka wiwitan, amarga metodologi evaluasi sing ketat lan didokumentasi nguwatake kasus pendanaan utawa pengadaan pungkasan kanthi signifikan.

## Conto

**Perusahaan gedhe.** Perusahaan piranti lunak ngluncurake asisten coding AI marang setengah tim rekayasane minangka pilot sing sengaja, nahan setengah liyane minangka klompok pembanding sajrone siji kuartal sadurunge rollout lengkap. Klompok pilot nuduhake perbaikan cycle-time sing sejati lan bermakna sacara statistik kanggo tugas sing wis ditetepake lan akeh boilerplate, nanging ora nuduhake perbaikan sing bisa diukur, lan cacah iterasi review sing rada mundhak (topik 2.9), kanggo karya arsitektur kompleks lan anyar. Temuan sing disegmentasi miturut tugas iki, mung katon amarga desain pembanding sejati lan rincian kategori-tugas, nuntun perusahaan nargetake pesen rollout lan pelatihan bantuan AI khusus marang kategori tugas ing ngendi kabukten mbantu, tinimbang nampilake minangka dorongan produktivitas seragam ing kabeh karya.

**Pamarentah.** Lembaga federal sing nyoba bantuan coding AI kanggo subset tim program modernisasine kawitan ngandelake survei wektu-sing-disimpen miturut laporan dhewe, sing nuduhake tanggapan antusias lan positif seragam. Analisis obyektif tindak lanjut, mbandhingake cycle time lan laju cacat sing lolos antarane tim pilot lan kohort non-pilot sing bisa dibandhingake sing nggarap komponen sistem padha, nemokake perbaikan cycle-time obyektif iku nyata nanging kanthi nyata luwih cilik tinimbang prakiraan laporan dhewe, lan ngidentifikasi kenaikan moderat nanging nyata ing wektu review sing ngimbangi sebagian keuntungan kacepetan-generasi, temuan sing data laporan dhewe piyambak kelewatan kanthi lengkap. Gambar sing luwih akurat lan adhedhasar bukti iki langsung menehi informasi marang kasus bisnis sing luwih moderat lan luwih bisa dipertahanake kanggo pengadaan piranti sing terus lan ditambah.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka ngukur pangembangan sing dibantu AI kanthi ketat yaiku keputusan investasi sing yakin lan adhedhasar bukti: organisasi sing ngerti persis ing ngendi bantuan AI sejatine mbantu bisa nandur modal ing nggedhekake ing kono lan ngindhari mbayar kakehan kanggo lisensi ing kategori tugas ing ngendi menehi nilai sithik, persis wawasan segmentasi-tugas sing dituduhake conto perusahaan piranti lunak ing ndhuwur. Iki nyambung langsung karo ekonomi unit topik 5.4 lan disiplin ROI topik 5.5, amarga biaya piranti AI, asring dilisensi saben-kursi, butuh perlakuan biaya-manfaat ketat padha sing ditrapake buku iki marang investasi rekayasa utama liyane.

Total biaya kepemilikan yaiku upaya analitis kanggo mbangun perbandingan sejati, ngukur cycle time lengkap kalebu review lan koreksi, lan segmentasi miturut jinis tugas, sing luwih akeh karya tinimbang nampa statistik panggunaan sing dilaporake vendor utawa kesan miturut laporan dhewe kanthi nilai awake. Upaya kuwi dibenerake langsung dening skala biaya lisensi piranti AI ing organisasi gedhe lan risiko komitmen saindhenging organisasi sing larang lan kurang bukti adhedhasar kesan tinimbang data.

## Anti-pola lan jebakan

- **Ngukur bantuan AI miturut volume output utawa statistik panggunaan vendor mung:** mbaleni peringatan inti topik 7.1 langsung.
- **Ngandelake kanthi lengkap marang wektu sing disimpen miturut laporan dhewe:** sinyal lemah sing kena bias, lan buta marang biaya review lan koreksi sabanjure.
- **Ngukur mung langkah kacepetan-generasi, ora nggatekake cycle time lengkap:** ngasilake akuntansi ora lengkap lan bisa nyasarake babagan efek produktivitas sejati.
- **Nglaporake siji angka campuran saindhenging organisasi:** ndhelikake variasi nyata ing nilai ing antarane kategori tugas beda.
- **Ora ana klompok pembanding utawa garis dhasar historis:** ora bisa mbedakake efek bantuan AI sejati saka owah-owahan bebarengan liyane.
- **Nganggep asil survei laporan dhewe sing antusias minangka bukti sing cukup kanggo keputusan investasi skala gedhe:** ngrisiko celah persis sing ditemokake conto lembaga federal ing ndhuwur mung sawise mbangun perbandingan sing luwih ketat.

## Model kematangan

- **Tingkat 1, Miwiti:** Nilai pangembangan sing dibantu AI ditaksir, yen ana, liwat kesan laporan dhewe lan statistik panggunaan vendor piyambak.
- **Tingkat 2, Ngembangake:** Sawetara data cycle-time utawa kualitas ana, nanging ora ana klompok pembanding sejati utawa garis dhasar historis lan ora ana analisis sing disegmentasi miturut tugas.
- **Tingkat 3, Standarisasi:** Desain pembanding sejati (klompok kontrol utawa garis dhasar historis) kanthi pangukuran cycle-time lan kualitas sing dipasangake ditrapake kanthi konsisten, disegmentasi miturut jinis tugas.
- **Tingkat 4, Ngatur:** Akuntansi cycle-time lengkap, kalebu wektu review lan koreksi, dilacak; klaim laporan dhewe divalidasi kanthi sistematis marang data obyektif.
- **Tingkat 5, Orkestrasi:** Organisasi duwe pangerten dewasa lan adhedhasar bukti babagan persis ing ngendi bantuan AI sejatine mbantu, menehi informasi marang rollout sing ditargetake, investasi pelatihan, lan keputusan pengadaan kanthi ROI sing dituduhake lan bisa dipertahanake.

## Gagasan kanggo dirembug

1. Perbandingan sejati apa, yen ana, sing kita duwe kanggo adopsi piranti AI saiki?
2. Apa kita wis ngukur cycle time lan kualitas bareng, utawa mung klaim kacepetan?
3. Klaim bantuan AI miturut laporan dhewe endi sing kudu kita validasi marang data obyektif?
4. Kategori tugas spesifik endi sing nuduhake bukti paling kuwat babagan nilai bantuan AI sejati kanggo kita?
5. Apa kita saiki bisa mbela investasi piranti AI kita marang pemangku kepentingan finansial skeptis nganggo bukti?

## Poin utama

- Ukur pangembangan sing dibantu AI miturut **asil**, dudu volume output utawa statistik panggunaan sing dilaporake vendor.
- Gunakna **klompok pembanding sejati utawa garis dhasar historis**, dudu mung potret sadurunge-lan-sawise sing kena confound.
- Ukur **cycle time lan kualitas bareng**, kalebu pipeline lengkap, wektu review lan koreksi, ora mung kacepetan generasi.
- Perlakokna **wektu sing disimpen miturut laporan dhewe minangka hipotesis**, dudu kesimpulan, lan validasi marang data obyektif.
- **Segmentasi miturut jinis tugas**; siji angka campuran ndhelikake ing ngendi nilai tenan konsentrasi lan ing ngendi ora.

## Referensi lan bacaan luwih lengkap

- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (disiplin pangukuran-asil sing ditrapake topik iki marang evaluasi piranti AI).
- Riset GitHub babagan AI pair programming lan produktivitas pangembang (riset empiris skala industri babagan asil pangembangan sing dibantu AI).
- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, lan Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021) (disiplin pangukuran multi-dimensi sing ditrapake topik iki marang kategori piranti anyar spesifik).
- *How to Measure Anything*, dening Douglas W. Hubbard (mbangun perbandingan sing bisa dipertahanake lan ngitung nilai ing sangisore ketidakpastian sejati).

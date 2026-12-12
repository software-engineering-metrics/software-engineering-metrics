# 2.1 Flow Framework

## Ringkesan lan motivasi

**Flow Framework** iku model manajerial lan struktural sing digawe Mik Kersten lan diterbitake ing bukune taun 2018 *Project to Product*. Model iki ana kanggo njawab pitakon sing ora bisa dijawab metrik saluran murni: ora mung sepira cepet lan aman kode pindhah saka commit menyang produksi, nanging jinis nilai apa sing sejatine lagi mili liwat saluran kuwi, lan apa campurane nggambarake strategi bisnis sing nyata. Kerangka iki nganggep pangiriman piranti lunak minangka **[aliran nilai](https://en.wikipedia.org/wiki/Value_stream)**, urutan kegiyatan saka wiwitan nganti pungkasan sing ngowahi gagasan dadi nilai sing ditampa pelanggan, sing langsung nyilih saka tradhisi pemetaan aliran nilai ing manufaktur lean.

Buku iki nggunakake Flow Framework minangka struktur pangatur Bagian 2. Topik 2.2 ngenalake papat flow item, topik 2.3 lan 2.4 ngenalake lima metrik alure, topik 2.8 nglacak metrik-metrik kuwi menyang asale ing pemetaan aliran nilai Lean klasik, lan topik 2.10 nutupi metrik DORA minangka kerangka referensi sing luwih sempit lan fokus ing saluran, sing ora dadi pembuka bagian iki maneh. Iki pilihan sing disengaja, dudu nolak riset DORA. DORA ngukur throughput lan stabilitas sistem kanthi ketat sacara statistik, nanging meneng wae babagan pitakon sing paling dipeduli pimpinan bisnis: saka kabeh sing dikirim organisasi rekayasa kuartal iki, pira sing dadi nilai pelanggan anyar, lan pira sing meneng-meneng entek kanggo mbenerake cacat, ngatur risiko, utawa nyicil utang. Flow Framework ana khusus kanggo ndadekake campuran kuwi katon.

Kanggo tim gedhe, bedane iki dudu perkara akademik. Organisasi platform sing mbukak puluhan aliran nilai bisa duwe angka DORA sing apik banget, deployment sing cepet, kerep, lan stabil, dene output produke sejatine pelan-pelan nggeser meh murni menyang karya pangreksan, pola sing ora katon ing dashboard sing mung ngukur mekanika saluran. Organisasi enterprise lan pamarentah, sing kudu mbenerake investasi rekayasa marang pemangku kepentingan sing mikir nganggo istilah bisnis, dudu istilah saluran, butuh kosakata sing nyambungake kegiyatan pangiriman karo tujuan strategis. Kuwi sing diwenehake kerangka iki.

## Prinsip utama

- **Aliran nilai iku unit pangukuran, dudu tim utawa saluran.** Aliran nilai mbentang saka kabutuhan pelanggan utawa bisnis nganti asil sing dikirim, nyabrang wates tim apa wae sing sejatine dilewati karya kuwi.
- **Flow item ndadekake "apa" katon, ora mung "sepira cepet."** Papat kategori topik 2.2, fitur, cacat, risiko, lan utang, ngowahi keputusan prioritas sing implisit dadi eksplisit lan bisa diukur.
- **Alokasi kapasitas ing antarane flow item iku jumlahe tetep.** Kapasitas sing luwih akeh kanggo siji jinis item tegese kapasitas sing luwih sithik kanggo liyane; kerangka iki ndadekake kompromi kuwi katon, ora dibiyarake implisit.
- **Lima metrik alur njawab pitakon bisnis, ora mung pitakon rekayasa.** Dirancang supaya bisa dipresentasekake marang pemangku kepentingan non-teknis, ora disimpen ing njero tim rekayasa.
- **Manajemen aliran nilai kudu terus-terusan, dudu latihan pemetaan sepisan.** Peta aliran nilai statis dadi kadaluwarsa; kerangka iki dibangun supaya diinstrumentasi saka piranti sing wis dienggo tim.

## Rekomendasi

### Petakna aliran nilaimu sadurunge nginstrumentasi apa wae

Sadurunge nggunakake metrik alur apa wae, lakonana dalan nyata sing dilewati sawijining karya saka kabutuhan bisnis sing diidentifikasi nganti pelanggan nampa nilai, nyebutake saben tahap lan saben serah-terima antar tim. Iki latihan klasik [pemetaan aliran nilai](https://en.wikipedia.org/wiki/Value_stream_mapping), disesuaikan saka manufaktur lean, lan nglewati iki iku sebab paling umum kenapa adopsi Flow Framework ngasilake angka sing ora dipercaya: metrik sing diitung saka proses sing ora diteliti lan mung dimangerteni sacara ora resmi arang cocog karo apa sing sejatine kedadeyan.

### Sambungna metrik alur menyang piranti sing wis dienggo timmu

Flow Framework dibangun kanggo manajemen aliran nilai sing terus-terusan lan otomatis, dudu latihan pemetaan manual périodik. Integrasekna pelacakan flow item langsung menyang piranti sing wis dilewati karya, Jira, Azure DevOps, GitHub, tinimbang mbangun sistem pelacakan paralel sing kudu dianyari tim kanthi tangan. Status flow item kudu nganyari dhewe nalika tiket utawa pull request ing ngisore pindah, disiplin instrumentasi-tinimbang-laporan-dhewe padha sing disaranake topik 1.5 kanggo saben metrik ing buku iki.

### Presentasekna flow distribution langsung marang pemangku kepentingan bisnis, ora mung pimpinan rekayasa

Kesempatan paling gedhe sing kelewatan karo kerangka iki yaiku nganggep minangka piranti internal rekayasa. Flow distribution, proporsi karya sing menyang fitur versus cacat, risiko, lan utang (topik 2.3), dirancang khusus dadi rembugan karo pimpinan produk lan bisnis, amarga ndadekake keputusan prioritas sing implisit, pira kapasitas sing menyang nilai anyar versus njaga operasional, dadi eksplisit lan bisa dirundingake, ora mung dianggep.

### Perlakokna papat flow item minangka taksonomi sing tenanan, dudu formalitas

Wajibna saben unit karya diklasifikasikake dadi persis siji saka papat jinis flow item nalika intake, dudu mundur. Klasifikasi sing ditrapake sawise kedadeyan, utawa ditrapake sakenane amarga "pokoke iku fitur," ngrusak kabeh nilai taksonomi, amarga tujuan sakabehe iku cathetan sing jujur lan konsisten babagan kapasitas sejatine lunga menyang ngendi.

### Tinjaunen maneh peta aliran nilaimu nalika organisasi owah, dudu miturut jadwal tetep

Peta aliran nilai dadi kadaluwarsa saiki uga nalika wates tim, piranti, utawa produke dhewe owah kanthi signifikan, dudu miturut ritme taunan sing sembarangan. Anggepen reorganisasi, migrasi piranti gedhe, utawa pivot produk sing penting minangka pemicu kanggo nglakoni maneh aliran nilai kuwi, amarga metrik alur sing diitung saka peta kadaluwarsa meneng-meneng ngukur perkara sing salah.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Metrik saluran wae (DORA, topik 2.10) | Prasaja, wis divalidasi, murah diinstrumentasi saka data CI/CD sing wis ana | Meneng babagan jinis nilai sing dikirim |
| Adopsi Flow Framework kanthi lengkap | Nyambungake pangiriman karo strategi bisnis; ndadekake campuran nilai katon lan bisa dirundingake | Mbutuhake peta aliran nilai sing jujur lan disiplin klasifikasi flow item sing konsisten |
| Pemetaan aliran nilai statis sepisan | Murah, cepet dilakoni minangka workshop | Cepet kadaluwarsa; ngasilake potret, dudu metrik urip |
| Manajemen aliran nilai terus-terusan lan terintegrasi piranti | Data urip, tansah anyar; bisa skala ing akeh aliran nilai | Mbutuhake karya integrasi piranti sing nyata ing wiwitan |

Ketegangan utama yaiku **keterbacaan bisnis versus upaya instrumentasi**. Metrik saluran murah amarga saluran wis ngasilake datane; metrik aliran nilai mbutuhake peta jujur saka kabeh proses lan kebiasaan klasifikasi nalika intake sing disiplin, sing ora tau dituntut metrik saluran. Selesekna ketegangan kuwi kanthi miwiti saka siji aliran nilai, ora saka sakabehe organisasi bebarengan, petakna kanthi bener, lan lagi banjur ngintegrasekake pelacakan flow item menyang piranti sing wis ana, tinimbang nyoba peluncuran sakabehe sekaligus ing saben tim.

## Pitakon kanggo dirembug karo tim

1. **Apa kita bisa nggambar peta aliran nilai sing akurat kanggo produk kita sing paling penting saiki, utawa kita bakal nebak ing sawetara serah-terima?** Umume organisasi durung tau nglakoni dalan iki saka wiwitan nganti pungkasan. Cobanen latihan iki kanthi jujur lan catet saben panggonan sing klompok ora setuju babagan apa sing sejatine kedadeyan, amarga ora setuju kuwi dhewe wis dadi diagnosis.

2. **Yen kabeh sing dikirim tim kita kuartal kepungkur diklasifikasikake dadi fitur, cacat, risiko, lan utang, apa asile bakal ngagetake pimpinan produk kita?** Umume tim durung tau nggawe pamisah iki eksplisit, lan jawabane asring mbukak beban pangreksan utawa masalah utang sing sadurunge ora katon ing itungan prasaja "story point sing dikirim."

3. **Apa kita duwe cara sing tenanan lan terintegrasi piranti kanggo nglacak flow item, utawa iki bakal mbutuhake wong sing ngklasifikasi lan ngklasifikasi maneh karya kanthi tangan?** Sistem manual cepet bosok ing beban kerja nyata; sing terintegrasi piranti ora. Nilaien kanthi jujur endi sing pancen sampeyan siap njaga.

4. **Kapan peta aliran nilai kita pungkasan owah, lan apa kita wis nganyari metrik kanggo nggambarake kuwi?** Reorganisasi lan migrasi piranti meneng-meneng mbatalake peta aliran nilai, lan sithik organisasi sing eling nglakoni maneh nalika kuwi kedadeyan.

5. **Apa metrik alur kita tau dipresentasekake langsung marang pemangku kepentingan bisnis utawa produk, utawa mung ana ing njero rekayasa?** Kaluwihan paling gedhe kerangka iki tinimbang metrik saluran wae yaiku rembugan iki, lan nglewati kuwi ngilangake pirang-pirang nilai kerangka.

6. **Apa sing dibutuhake supaya ana wong bisa ngakali klasifikasi flow item kita tanpa nglakoni apa-apa sing ora jujur ing kertas?** Telusuri carane tim sing ditekan tenggat pangiriman bisa meneng-meneng ngganti label karya utang utawa risiko dadi fitur supaya katon luwih produktif, lan rembugen apa sampeyan saiki bakal weruh.

## Pandhangan miturut sektor

**Startup.** Peta aliran nilai lengkap biasane kakehan kanggo tim limang wong sing kabeh wis apal proses sakabehe. Kebiasaan sing migunani ing skala iki mung nyebutake papat jinis flow item kanthi seru ing rembugan perencanaan, supaya karya utang lan risiko ora ilang meneng-meneng saka pandelengan nalika tenggat fitur nyedhaki.

**Usaha cilik.** Terapna klasifikasi flow item ing piranti pelacakan ringan apa wae sing wis sampeyan enggo, kolom sing diwenehi label utawa kolom khusus, tinimbang produk manajemen aliran nilai khusus. Disiplin klasifikasi sing konsisten luwih penting tinimbang canggihe piranti ing mburine.

**Perusahaan gedhe.** Iki panggonan kerangka iki mbuktekake gunane, amarga organisasi gedhe sing mbukak puluhan aliran nilai ing pirang-pirang lini produk ora duwe cara liya sing dipercaya kanggo ndeleng, ing sak panggonan, kepiye kapasitas rekayasa dialokasikake ing antarane fitur, cacat, risiko, lan utang. Investasia ing integrasi piranti; alternatif manuale ora bisa tahan ing skala nyata.

**Pamarentah.** Flow distribution menehi organisasi rekayasa sektor publik jawaban sing bisa dipertahanake lan gampang diwaca bisnis kanggo "kenapa ora luwih akeh fungsi anyar sing dikirim," yen jawaban jujure yaiku bagean kapasitas sing saya gedhe menyang remediasi keamanan utawa utang warisan. Ndadekake kompromi kuwi katon lan eksplisit, tinimbang nyerep tekanane kanthi meneng, asring dadi perkara paling migunani sing bisa diwenehake kerangka iki marang pimpinan teknologi pamarentah.

## Conto

**Perusahaan gedhe.** Organisasi platform klaim ing sawijining perusahaan asuransi gedhe percaya yen utamane ngirim fitur anyar, adhedhasar laporan velocity sprinte. Latihan pemetaan aliran nilai lan klasifikasi flow item sing pertama mbukak yen karya utang lan risiko, sing akeh minangka utang teknis sing ora didokumentasi saka sistem inti sing wis sepuluh taun, sejatine nggunakake meh setengah saka total kapasitas rekayasa, kasunyatan sing durung tau diungkap laporan sadurunge amarga karya kuwi tansah dilebokake ing "tugas rekayasa" umum. Presentasi pamisah iki marang komite eksekutif entuk anggaran pangurangan utang khusus kanggo pisanan ing sejarah platform, tinimbang karya utang terus saingan meneng-meneng karo saben panjalukan fitur.

**Pamarentah.** Divisi layanan digital otoritas pajak nasional nggunakake pemetaan aliran nilai kanggo ndiagnosis kenapa fitur utama sing madhep warga wis "lagi dikerjakake" luwih saka setaun senajan sprint rampung kanthi tetep. Peta kuwi mbukak yen aliran nilai sejatine mbentang ing lima tim kapisah kanthi telung serah-terima sing ora digambarake bagan organisasi, lan klasifikasi flow item nuduhake yen wektu rekayasa sejati fitur kuwi mung bagean cilik saka total flow time, sisane entek ing tundha serah-terima ing antarane tim sing ora bisa dideleng metrik tim dhewe-dhewe. Divisi nata ulang mubeng aliran nilai tinimbang bagan organisasi kanggo lini produk kuwi, nyuda flow time kanthi akeh ing rong kuartal.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka adopsi Flow Framework yaiku jawaban sing bisa dipertahanake lan gampang diwaca bisnis kanggo pitakon sing ora bisa dijawab metrik saluran: apa kapasitas rekayasa dialokasikake kaya sing diyakini pimpinan. Conto asuransi ing ndhuwur, sing mbukak meh setengah kapasitas menyang karya utang sing sadurunge ora katon, iku pola umum yen organisasi wis ngklasifikasi karyane kanthi jujur, lan visibilitas kuwi biasane mbukak investasi sing ora bakal bisa dipikolehi panjalukan samar "kita butuh wektu luwih kanggo utang teknis."

Total biaya kepemilikan kakumpul ing rong panggonan: latihan pemetaan aliran nilai awal, sing mbutuhake wektu fasilitasi nyata supaya dilakoni kanthi jujur, lan integrasi piranti sing dibutuhake supaya data flow item tetep anyar tanpa pangreksan manual. Loro-lorone biaya sepisan utawa pangreksan sithik yen wis dilakoni kanthi bener, mula kerangka iki luwih murah dijaga tinimbang diadopsi.

## Anti-pola lan jebakan

- **Nganggep pemetaan aliran nilai minangka workshop sepisan, ora tau ditinjau maneh:** peta dadi kadaluwarsa saiki uga nalika organisasi owah, lan metrik sing diitung saka peta kadaluwarsa ngukur perkara sing salah.
- **Mbangun sistem pelacakan flow item paralel sing dijaga kanthi manual:** cepet bosok ing beban kerja nyata; integrasekna menyang piranti sing wis ana.
- **Ngklasifikasi flow item mundur, dudu nalika intake:** vektor pangakalan ing jantung topik iki. Ing sangisore tekanan pangiriman, tim bisa meneng-meneng ngganti label karya utang utawa risiko dadi fitur sawise kedadeyan supaya katon luwih produktif marang pemangku kepentingan sing mung ndeleng grafik flow distribution, tanpa ana sing tau nggawe keputusan eksplisit lan katon kanggo nglakoni kuwi. Pager pengamane yaiku mewajibake klasifikasi nalika intake, sadurunge asile dingerteni, lan périodik ngaudit conto item sing wis diklasifikasikake marang apa sing sejatine ditindakake owah-owahan ing ngisore, disiplin audit padha sing dijaluk topik 1.2 kanggo saben metrik ing buku iki.
- **Njaga metrik alur mung ing njero rekayasa:** ngilangake kaluwihan utama kerangka, kosakata bareng karo pemangku kepentingan bisnis.
- **Mapake bagan organisasi tinimbang aliran nilai sing sejati:** nutupi serah-terima antar tim sing asring dadi sumber tundha paling gedhe.
- **Ngadopsi kerangka ing saindhenging organisasi sadurunge divalidasi ing siji aliran nilai:** ngrisiko investasi gedhe ing metrik sing ora dipercaya amarga peta ing ngisore ora tau dikonfirmasi akurat.

## Model kematangan

- **Tingkat 1, Miwiti:** Ora ana peta aliran nilai; karya dilacak minangka tiket umum tanpa klasifikasi flow item.
- **Tingkat 2, Ngembangake:** Siji aliran nilai wis dipetakake lan flow item diklasifikasikake sacara ora resmi, nanging pelacakan manual lan ora ditrapake kanthi konsisten.
- **Tingkat 3, Standarisasi:** Klasifikasi flow item wis diintegrasekake menyang piranti sing ana lan ditrapake kanthi konsisten nalika intake ing aliran nilai utama.
- **Tingkat 4, Ngatur:** Flow distribution ditinjau rutin karo pemangku kepentingan bisnis, lan peta aliran nilai dijaga tetep anyar kanthi aktif nalika organisasi owah.
- **Tingkat 5, Orkestrasi:** Organisasi ngalokasikake investasi rekayasa kanthi sengaja ing antarane aliran nilai nganggo data alur, lan bisa nuduhake keputusan strategis tartamtu, anggaran pangurangan utang, penataan ulang tim, sing dijupuk amarga kerangka ndadekake kompromi sing sadurunge ora katon dadi katon.

## Gagasan kanggo dirembug

1. Apa kita bisa nggambar peta aliran nilai sing akurat kanggo produk unggulan kita saiki, tanpa nebak?
2. Pira persen kapasitas kuartal kepungkur sing bakal dibukak klasifikasi flow item sing jujur lunga menyang utang lan risiko, versus fitur?
3. Apa metrik alur kita saiki tekan pemangku kepentingan bisnis, utawa mung ana ing njero rekayasa?
4. Apa serah-terima antar tim paling gedhe ing aliran nilai kita sing ora digambarake bagan organisasi kita?

## Poin utama

- **Flow Framework**, saka *Project to Product* karya Mik Kersten, ngukur jinis nilai apa sing mili liwat saluran pangiriman, ora mung sepira cepet salurane dhewe mlaku.
- **Aliran nilai**, dudu tim utawa saluran, iku unit pangukuran kerangka, lan mapake kanthi jujur dilakoni sadurunge nginstrumentasi apa wae.
- **Klasifikasi flow item nalika intake, dudu sawise kedadeyan**, iku pager pengaman marang vektor pangakalan utama topik iki: meneng-meneng ngganti label karya utang utawa risiko dadi fitur supaya katon luwih produktif.
- **Sambungna metrik alur menyang piranti sing wis ana**, Jira, Azure DevOps, GitHub, tinimbang sistem pelacakan manual paralel sing ora bakal tahan beban kerja nyata.
- Presentasekna data alur **langsung marang pemangku kepentingan bisnis**; rembugan kuwi, dudu dashboard rekayasa internal, iku kaluwihan utama kerangka iki tinimbang metrik saluran wae.

## Referensi lan bacaan luwih lengkap

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Rother, Mike, lan John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Kim, Gene, Kevin Behr, lan George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, lan John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.

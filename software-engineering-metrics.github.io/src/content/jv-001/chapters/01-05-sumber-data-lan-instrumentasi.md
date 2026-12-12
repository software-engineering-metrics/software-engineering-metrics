# 1.5 Sumber data lan instrumentasi

## Ringkesan lan motivasi

Metrik mung bisa dipercaya kaya data ing sangisore, lan paling akeh program metrik ngentekake upaya luwih akeh kanggo ngrancang dashboard tinimbang mriksa pipeline sing nyuplai. Iki kosok balen. Grafik sing dirancang apik sing dibangun ing instrumentasi sing ora konsisten, dilaporake dhewe, utawa rusak meneng-meneng luwih elek tinimbang ora ana grafik babar pisan, amarga katon otoritatif nalika salah. Topik iki bab dhasar sing ora glamor sing dianggep buku iki liyane: saka ngendi data rekayasa bener-bener teka, kapan percaya instrumentasi otomatis tinimbang laporan dhewe, lan kegagalan kualitas data sing meneng-meneng ngrusak metrik sadurunge ana sing weruh.

Data rekayasa piranti lunak teka saka sawetara jinis sumber, saben duwe karakteristik keandalan beda. Kontrol versi lan pipeline [CI/CD](https://en.wikipedia.org/wiki/CI/CD) ngasilake cathetan objektif, kanthi cap wektu, angel dipalsu babagan apa sing bener-bener kedadeyan. Pelacak masalah lan piranti manajemen proyek ngasilake cathetan sing gumantung marang manungsa sing nganyari status kanthi bener lan cepet, sing asring ditindakake ora konsisten. Survei ngasilake data laporan dhewe sing ora ana gantine kanggo perkara sing ora bisa diamati sistem apa wae, kaya kepuasan, nanging kena bias elinga lan efek keinginan sosial. Platform observabilitas ngasilake telemetri tingkat sistem sing objektif nanging mung nutupi apa sing diinstrumentasi. Ngerti kategori endi sing dadi sumber data metrik tartamtu ngandhani sepira percaya lan mode kegagalan apa sing kudu diwaspadai.

Ing skala perusahaan lan pamarentah, masalah kualitas data nambah amarga jarak antarane asal data lan panggunaan pungkasan ing dashboard tuwuh liwat pirang-pirang sistem, integrasi, lan transformasi. Kolom sing tegese siji perkara ing sistem sumber bisa tegese perkara sing rada beda nalika tekan lapisan pelaporan, lan ora ana sing weruh ing hilir amarga angka isih katon masuk akal. Nggawe instrumentasi bener kurang nyenengake tinimbang nggawe kerangka bener, nanging iku dhasar sing dadi panggonan kabeh liyane ing buku iki.

## Prinsip utama

- **Pilih instrumentasi tinimbang laporan dhewe ing ngendi wae sistem bisa ngamati kedadeyan langsung.** Cap wektu deploy saka pipeline luwih bisa dipercaya tinimbang etungan deploy sing dilaporake dhewe dening tim.
- **Gunakake laporan dhewe mung kanggo apa sing ora bisa diamati langsung.** Kepuasan, gesekan sing dirasakake, lan kesejahteraan ora duwe pengganti sistem-cathetan; takon langsung lan rancang survei kanthi apik (topik 3.7). Sisihake laporan dhewe khusus kanggo kategori kuwi.
- **Data saben metrik duwe sistem sumber, cara pengumpulan, lan mode kegagalan sing dikenal.** Dokumentasikake telune, dudu mung definisi.
- **Kualitas data bosok meneng-meneng.** Pipeline sing bener setaun kepungkur bisa rusak meneng-meneng saiki, lan dashboard bakal terus nampilake angka salah tanpa sambat.
- **Instrumentasi ing titik kasunyatan, dudu ing hilir terjemahan.** Saben hop antarane kedadeyan lan dashboard iku kesempatan kanggo makna geser.

## Rekomendasi

### Peta saben metrik menyang sistem sumber sing nyata sadurunge dipercaya

Kanggo saben metrik ing dashboard, jenengi sistem khusus sing ngasilake kedadeyan ndasari: pipeline CI/CD kanggo kedadeyan deploy, host kontrol versi kanggo kedadeyan commit lan merge, pelacak insiden kanggo cathetan pati, platform survei kanggo kepuasan sing dilaporake dhewe. Yen sampeyan ora bisa njenengi sistem sing pas, sampeyan ora bener-bener ngerti saka ngendi angka teka, lan ora bisa ngevaluasi keandalane. Pemetaan iki prasyarat kanggo piagam tata kelola ing topik 1.4, dudu latihan sing kapisah.

### Instrumentasi ing kedadeyan, dudu ing laporan

Data sing paling dipercaya nangkep kedadeyan kanthi otomatis ing wayahe kedadeyan: pipeline nyathet deploy ing wayahe rampung, sistem kontrol versi nyathet merge ing wayahe mlebu. Data sing gumantung marang manungsa sing kelingan nganyari kolom status sawise iku, nandhani tiket "rampung," nyathet deploy kanthi manual ing spreadsheet, kurang akurat saya adoh saka kedadeyan sing nyata lan saya sibuk wong sing tanggung jawab. Ing ngendi wae ana kedadeyan otomatis, pilih tinimbang proksi laporan manungsa kanggo kasunyatan sing padha.

### Sisihake survei kanggo apa sing mung bisa dicritakake wong

Sawetara perkara bener-bener ora bisa diamati saka telemetri sistem: apa insinyur rumangsa karyane bermakna, apa proses rumangsa ngganggu, apa risiko burnout saya munggah. Iki mbutuhake takon langsung, lan survei sing dirancang apik (topik 3.7 nutupi mekanikane) iku piranti sing bener. Kesalahane yaiku nggunakake laporan dhewe kanggo perkara sing sistem bisa ngamati langsung, njaluk insinyur ngira frekuensi deployment dhewe tinimbang narik saka pipeline, sing ngenalake gangguan lan bias sing ora perlu menyang data sing bisa dadi objektif.

### Bangun pemeriksaan kualitas data menyang pipeline dhewe

Anggep pipeline metrik kanthi ketat sing padha karo kode produksi: tambahake pemeriksaan otomatis sing menehi tandha nalika sumber mandheg ngirim data, nalika distribusi kolom geser ora disangka, utawa nalika etungan mudhun dadi nol ora disangka. Dashboard sing meneng-meneng nampilake data basi utawa rusak kaya wis saiki luwih elek tinimbang dashboard sing katon nuduhake "data ora kasedhiya," amarga sing pertama ngikis kapercayan ora katon nalika sing nomer loro paling ora ngandhani bebener babagan watese dhewe.

### Dokumentasikake cara pengumpulan bareng definisi

Definisi metrik ("lead time kanggo owah-owahan") durung lengkap tanpa cara pengumpulane (diukur saka cap wektu commit pisanan ing kontrol versi nganti cap wektu deploy produksi ing pipeline, ngecualekake cabang hotfix). Rong tim kanthi definisi padha nanging cara pengumpulan beda isih bakal ngasilake angka sing ora bisa dibandhingake. Cathet loro-lorone ing piagam metrik saka topik 1.4, lan anggep owah-owahan salah siji minangka owah-owahan sing mbutuhake review kadokumentasi sing padha.

## Kompromi: kaluwihan lan kekurangan

| Jinis sumber | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Instrumentasi pipeline otomatis (CI/CD, kontrol versi) | Objektif, nganggo cap wektu, angel dipalsu, upaya terus-terusan murah | Mbutuhake investasi rekayasa ing ngarep kanggo mbangun lan njaga |
| Data pelacak masalah lan manajemen proyek | Akeh kasedhiya, akrab karo tim | Gumantung marang ketekunan manungsa; asring ora konsisten ing antarane tim |
| Survei lan laporan dhewe | Siji-sijine sumber kanggo pengalaman subjektif (kepuasan, kesejahteraan) | Bias elinga, bias keinginan sosial, kesel respon |
| Platform observabilitas lan telemetri | Sinyal tingkat sistem sing sugih, wektu nyata | Mung nutupi apa sing diinstrumentasi kanthi eksplisit; bisa larang ing skala |

Ketegangan utama yaiku **objektivitas versus jangkauan**. Instrumentasi otomatis iku sumber sing paling dipercaya nanging ora bisa ngamati pengalaman subjektif babar pisan, nalika survei bisa nggayuh persis apa sing ora bisa otomatisasi nanging nggawa risiko bias nyata. Atasi ketegangan kanthi nggunakake instrumentasi otomatis ing ngendi wae kedadeyan bisa diamati langsung, lan nyisihake laporan dhewe khusus lan mung kanggo apa sing bener-bener mbutuhake takon wong, ora tau minangka pengganti sing males kanggo data sing sistem bisa nyedhiyakake.

## Pitakon kanggo dirembug karo tim

1. **Kanggo limang metrik paling penting kita, apa kita bisa njenengi sistem sumber lan cara pengumpulan sing pas kanggo saben, utawa apa kita nganggep definisi tanpa ngerti saka ngendi data bener-bener teka?** Iki jurang sing nggumunake umum: metrik diadopsi saka kerangka utawa dashboard standar vendor, lan ora ana wong ing tim saiki sing bener-bener ngerti sistem endi sing ngasilake data ndasari utawa kepiye. Lacak saben bali menyang asale minangka latihan klompok.

2. **Metrik kita endi sing gumantung marang laporan dhewe kanggo apa sing sistem bisa ngamati langsung, lan apa sing dibutuhake kanggo ngganti laporan dhewe kuwi karo instrumentasi nyata?** Etungan deploy sing dilaporake dhewe, jam kerja sing dilaporake dhewe, lan cycle time sing dikira dhewe kabeh conto umum nggunakake sumber data sing salah kanggo perkara sing otomatisasi bisa nangkep luwih dipercaya. Identifikasi iki lan prioritasake ngganti sing taruhane paling dhuwur.

3. **Kepiye carane kita ngerti yen salah siji pipeline data kita rusak meneng-meneng?** Paling akeh organisasi mung nemokake pipeline metrik rusak nalika ana wong weruh angka katon ora masuk akal, sing bisa butuh pirang-pirang sasi. Rembugen apa pipeline sampeyan duwe pemeriksaan kesehatan otomatis saiki, lan yen ora, endi sing paling butuh dhisik.

4. **Ing ngendi terjemahan antarane sistem wis ngowahi makna metrik tanpa ana sing mutusake kanthi sengaja?** Kolom sing tegese siji perkara ing sistem sumber bisa tegese perkara sing rada beda sawise integrasi utawa migrasi, lan angka sing diasilake bisa katon masuk akal nalika salah. Telusuri jalur data lengkap metrik sampeyan sing paling akibat lan goleki titik terjemahan.

5. **Apa kita dokumentasikake cara pengumpulan, dudu mung definisi, kanggo piagam metrik kita?** Rong tim bisa nuduhake jeneng lan definisi metrik nalika ngitung saka cara pengumpulan beda, ngasilake angka sing ora bener-bener bisa dibandhingake. Audit sampel piagam sampeyan marang jurang khusus iki.

6. **Kepiye carane kita mbedakake antarane tren asli lan artefak kualitas data nalika angka obah ora disangka?** Pergeseran dadakan ing metrik asring dadi tandha pisanan salah siji owah-owahan nyata utawa pipeline rusak, lan mbedakake loro mbutuhake ngerti sumber data cukup apik kanggo nyelidiki kanthi cepet. Rembugen proses nyata tim sampeyan kanggo pergeseran metrik sing ora diterangake pungkasan sing sampeyan temoni.

## Pandhangan miturut sektor

**Startup.** Kanthi tumpukan cilik, paling akeh metrik sampeyan bisa teka langsung saka panyedhiya CI/CD, host kontrol versi, lan piranti survei entheng, tanpa mbangun pipeline khusus. Risikone yaiku nglewati pemeriksaan kesehatan dhasar amarga tim lagi obah cepet; pemeriksaan otomatis limang menit yen sumber data isih ngirim kedadeyan iku asuransi murah nglawan mabur wuta meneng-meneng.

**Usaha cilik.** Gumantunga marang pelaporan bawaan piranti sampeyan sing ana tinimbang mbangun pipeline data khusus sing sampeyan ora duwe kapasitas kanggo njaga. Dadi eksplisit babagan angka endi sing teka saka sistem otomatis lan endi sing estimasi sing diketik wong menyang spreadsheet, amarga loro kuwi nggawa keandalan sing beda banget, sanajan pungkasane ana ing kaca sing padha.

**Perusahaan gedhe.** Masalah kualitas data nambah ing integrasi, migrasi, lan wates unit bisnis. Investasi ing pipeline data terpusat sing dipantau kanthi apik kanggo metrik sampeyan sing paling akibat, bangun pemeriksaan kualitas data otomatis minangka praktik standar, lan audit cara pengumpulan, dudu mung definisi, nalika mbandhingake metrik ing unit bisnis.

**Pamarentah.** Provenance data bisa nggawa bobot hukum lan audit: angka kinerja sing diterbitake bisa kudu slamet saka audit eksternal dudu mung nilaine nanging kabeh rantai pengumpulane. Dokumentasikake garis keturunan data kanthi eksplisit, simpen cathetan cara pengumpulan historis sanajan sawise metodologi owah, lan siap nuduhake persis kepiye angka diasilake, dudu mung apa sing diwaca saiki.

## Conto

**Perusahaan gedhe.** Pimpinan rekayasa perusahaan layanan keuangan wis nglacak "lead time kanggo owah-owahan" suwene rong taun sadurunge nemokake yen migrasi pipeline data wolulas sasi sadurunge wis meneng-meneng ngganti sumber cap wektu saka commit pisanan dadi nggawe pull request, nyuda lead time sing katon rata-rata sawetara jam ing saben tim tanpa ana sing weruh utawa nyetujoni owah-owahan. Solusine ngenalake pemeriksaan kualitas data sing mbandhingake distribusi saben metrik saben minggu lan menehi tandha pergeseran statistik ora biasa kanggo review manungsa, nangkep rong masalah pipeline meneng-meneng liyane sajrone taun sabanjure.

**Pamarentah.** Dashboard keandalan layanan madhep umum agensi transportasi gumantung marang campuran telemetri sensor otomatis lan laporan insiden sing dientri manual saka kantor regional. Audit nemokake yen wilayah kanthi kapasitas staf luwih sithik sacara sistematis nglaporake kurang insiden cilik, ora amarga ora jujur nanging mung amarga entri manual saingan wektu karo karya sing luwih urgen, sing tegese angka keandalan sing diterbitake luwih apik tinimbang kasunyatan persis ing wilayah sing paling ora bisa nanggung pangopènan kurang sumber daya tetep ora dingerteni. Solusi agensi ngganti entri insiden manual karo pencatatan sing dipicu sensor otomatis ing ngendi wae bisa lan nambah estimasi sing didokumentasikake babagan jangkauan laporan manual bareng angka sing diterbitake.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali saka instrumentasi sing padhet yaiku kapercayan: tim pimpinan sing percaya datane bisa tumindak kanthi tegas, nalika tim sing wis kaleksanan pipeline rusak meneng-meneng wiwit mangu-mangu saben angka, sing nyuda saben keputusan sing gumantung marang metrik. Ilange kapercayan kuwi larang lan angel dibenerake, asring butuh luwih suwe kanggo mbangun maneh tinimbang biaya investasi instrumentasi asli.

Total biaya kepemilikan instrumentasi sing apik kalebu karya rekayasa ing ngarep kanggo mbangun pipeline sing dipercaya lan biaya terus-terusan pemantauan kualitas data, loro-lorone gampang kurang diinvestasi amarga ora ana sing ngasilake ubin dashboard sing katon dhewe. Kurang investasi kuwi ekonomi palsu: biaya nemokake pipeline rusak meneng-meneng sawise pirang-pirang sasi keputusan digawe ing data elek luwih dhuwur tinimbang biaya mbangun pemeriksaan kesehatan sing bakal nangkep ing dina pisanan.

## Anti-pola lan jebakan

- **Percaya angka tanpa ngerti sistem sumbere:** metrik sing diadopsi saka kerangka utawa standar vendor tanpa ana sing nglacak saka ngendi data bener-bener teka.
- **Nglaporake dhewe apa sing sistem bisa ngamati langsung:** ngenalake gangguan lan bias sing ora perlu menyang data sing bisa dadi objektif.
- **Ora ana pemeriksaan kualitas data otomatis ing pipeline metrik:** pipeline rusak meneng-meneng bisa nampilake angka salah pirang-pirang sasi tanpa dideteksi.
- **Ndokumentasikake mung definisi, dudu cara pengumpulan:** rong tim kanthi jeneng metrik padha isih bisa ngitung angka sing ora bisa dibandhingake.
- **Dashboard sing nampilake "0" utawa data basi kaya saiki, tanpa pratandha kegagalan sumber:** luwih elek tinimbang pesen "data ora kasedhiya" sing katon.
- **Wilayah utawa tim kurang sumber daya sacara sistematis nglaporake kurang amarga beban entri manual:** jurang kualitas data sing nyambung karo persis area sing paling butuh perhatian.

## Model kematangan

- **Tingkat 1, Miwiti:** Ora ana sing bisa nglacak metrik bali menyang sistem sumbere kanthi dipercaya; pipeline ora duwe pemeriksaan kesehatan lan kegagalan ora dingerteni.
- **Tingkat 2, Ngembangake:** Sawetara metrik duwe sumber sing didokumentasikake, nanging cara pengumpulan ora konsisten lan pemeriksaan kualitas data ad hoc paling apik.
- **Tingkat 3, Standarisasi:** Saben metrik sing diatur ndokumentasikake sistem sumber lan cara pengumpulane; pipeline otomatis dipilih tinimbang laporan dhewe ing ngendi wae kedadeyan bisa diamati langsung.
- **Tingkat 4, Ngatur:** Pemeriksaan kualitas data otomatis mantau saben pipeline sing akibat, menehi tandha anomali kanggo review, lan garis keturunan data didokumentasikake lan bisa diaudit.
- **Tingkat 5, Orkestrasi:** Organisasi nganggep kualitas data minangka disiplin rekayasa kelas siji kanthi pemantauan lan respon insiden dhewe, lan bisa nuduhake provenance lengkap kanggo metrik sing diterbitake apa wae nalika dijaluk.

## Gagasan kanggo dirembug

1. Apa kita bisa nglacak telung metrik paling dhuwur kita menyang sistem sumber sing pas saiki, langsung, ing rapat iki?
2. Metrik kita saiki endi sing gumantung marang laporan dhewe kanggo apa sing sistem bisa ngukur langsung?
3. Apa ana pipeline metrik kita sing duwe pemeriksaan kesehatan otomatis saiki?
4. Kapan pungkasan kita nemokake pipeline data rusak meneng-meneng, lan pira suwene wis salah?
5. Ing ngendi entri data manual nggawe jurang antarane kasunyatan sing dilaporake lan sing nyata?

## Poin utama

- Pilih **instrumentasi otomatis** tinimbang laporan dhewe ing ngendi wae sistem bisa ngamati kedadeyan langsung; sisihake laporan dhewe kanggo pengalaman subjektif sing asli.
- Saben metrik butuh **sistem sumber lan cara pengumpulan** sing didokumentasikake, dudu mung definisi.
- Kualitas data **bosok meneng-meneng**; bangun pemeriksaan otomatis menyang pipeline dhewe tinimbang nemokake kerusakan kanthi kebetulan.
- Instrumentasi **ing kedadeyan**, dudu ing hilir terjemahan, kanggo nyuda geseran antarane apa sing kedadeyan lan apa sing ditampilake dashboard.
- Biaya pipeline rusak meneng-meneng, pirang-pirang sasi keputusan digawe ing data elek, ngluwihi biaya pemeriksaan kesehatan sing bakal nangkep.

## Referensi lan bacaan luwih lengkap

- *Observability Engineering*, dening Charity Majors, Liz Fong-Jones, lan George Miranda (prinsip desain instrumentasi lan telemetri).
- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (pendekatan instrumentasi ing mburi metrik DORA).
- *Data Quality: The Accuracy Dimension*, dening Jack E. Olson (konsep kualitas data sing bisa ditrapake kanggo pipeline metrik).
- *How to Measure Anything*, dening Douglas W. Hubbard (cara pangukuran kanggo kuantitas sing katon angel diamati langsung).

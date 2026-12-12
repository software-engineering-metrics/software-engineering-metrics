# 4.1 Metrik kompleksitas kode

## Ringkesan lan motivasi

**[Cyclomatic complexity](https://en.wikipedia.org/wiki/Cyclomatic_complexity)**, dienalake dening Thomas J. McCabe taun 1976, ngitung cacah jalur mandhiri liwat aliran kontrol kode: saben `if`, loop, lan cabang nambah cacah. Isih dadi metrik kompleksitas kode sing paling akeh dienggo meh seket taun mengko, bareng sedulure kaya cognitive complexity (sing menehi bobot luwih abot marang aliran kontrol sing bersarang lan angel dituruti tinimbang cacah linier asli McCabe) lan nesting depth. Metrik-metrik iki nuduhake wawasan sejati lan wis divalidasi: kode kanthi luwih akeh jalur mandhiri ing njerone luwih angel diuji sakabehe, luwih angel dipikirake, lan, ing riset empiris pirang-pirang dasawarsa, kanthi kaukur luwih kemungkinan ngemot cacat.

Topik iki nganggep wawasan kuwi kanthi pakurmatan nyata nalika uga nganggep watesane kanthi keseriusan padha. Metrik kompleksitas ngukur siji sipat spesifik kode, lan basis kode bisa prasaja miturut saben metrik kompleksitas nalika isih dirancang ala, dijenengake ala, utawa ora koheren sacara konseptual kanthi cara sing ora bisa dideteksi algoritma ngitung-cabang apa wae. Kosok baline, sawetara masalah sing ora bisa disederhanakake tenan mbutuhake kode kompleks kanggo ngrampungake kanthi bener, lan tim sing ditekan nyuda skor kompleksitas bisa ngasilake kode sing skore apik nalika sejatine luwih angel dimangerteni, nyebar kompleksitas esensial ing luwih akeh file lan lapisan indireksi tinimbang nyuda.

Kanggo tim gedhe, metrik kompleksitas mbuktekake gunane minangka piranti triase: cara kanggo nemokake, ing antarane ewonan file, subset cilik sing paling kemungkinan mbayar delengan luwih cedhak, dudu minangka putusan mandhiri babagan kualitas kode. Organisasi enterprise lan pamarentah sing njaga basis kode sing kegedhen kanggo diwaca lengkap dening individu apa wae gumantung marang fungsi triase iki kanggo ngarahake upaya refactoring lan review sing langka menyang panggonan sing bakal nindakake paling akeh apik.

## Prinsip utama

- **Metrik kompleksitas ngramalake kesulitan pengujian lan cacat; ora ngukur kualitas langsung.** Anggepen minangka siji input, dudu putusan.
- **Skor kompleksitas kena pangakalan liwat obfuskasi, ora mung penyederhanaan sejati.** Mecah kompleksitas ing luwih akeh file bisa nurunake skor tanpa sejatine ndadekake kode luwih gampang dimangerteni.
- **Sawetara kompleksitas iku esensial, dudu kebetulan.** Masalah sing tenan angel bisa mbutuhake kode sing tenan kompleks; tujuane nyuda kompleksitas kebetulan, dudu ngilangi kabeh kompleksitas tanpa pilih-pilih.
- **Gunakna metrik kompleksitas kanggo triase, dudu minangka kartu skor individu utawa tim.** Nuduhake ing ngendi kudu nyawang, dudu sapa sing kudu disalahake.
- **Tren lan outlier luwih penting tinimbang ambang absolut apa wae.** Tren sing mundhak utawa outlier ekstrem luwih bisa ditindakake tinimbang rata-rata saindhenging tim tunggal.

## Rekomendasi

### Gunakna metrik kompleksitas kanggo triase upaya review lan refactoring

Lakokna analisis kompleksitas ing saindhenging basis kode lan gunakna asile kanggo prioritas ing ngendi review manungsa sing luwih cedhak utawa investasi refactoring bakal mbayar paling akeh: fungsi utawa file sing skore adoh ing ndhuwur kisaran khas basis kode dhewe iku panggonan paling berharga kanggo dideleng dhisik. Panggunaan triase iki, nemokake ing ngendi kudu nyawang, iku penerapan metrik kompleksitas sing paling bisa dipertahanake lan paling berharga, luwih akeh tinimbang nggunakake minangka gerbang lulus/gagal absolut.

### Tetepna ambang relatif marang basis kodemu dhewe, dudu angka universal

Ambang kompleksitas absolut sing dipinjam tanpa kritik saka konvensi industri (skor kompleksitas sepuluh iku aturan jempol sing umum dikutip) bisa kakehan longgar utawa kakehan ketat gumantung domainmu: parser utawa mesin aturan bisa duwe baseline kompleksitas sing sah luwih dhuwur tinimbang layanan CRUD khas. Setelen ambangmu dhewe marang distribusi nyata basis kodemu, lan anggepen nglanggar ambang minangka dorongan kanggo nyawang luwih cedhak, dudu kegagalan build otomatis, kajaba timmu kanthi sengaja milih kebijakan sing luwih ketat kuwi kanthi pangerten lengkap babagan kompromine.

### Waspadai pangakalan liwat dekomposisi tanpa penyederhanaan sejati

Cara paling umum skor kompleksitas diakali yaiku pola substitusi topik 1.2 sing ditrapake ing metrik spesifik iki: mecah siji fungsi sing tenan kompleks dadi pirang-pirang fungsi sing luwih cilik sing dhewe-dhewe skore apik, nalika sistem sakabehe tetep padha angel dimangerteni, utawa kadhang dadi luwih angel, amarga logika saiki kasebar ing luwih akeh file kanthi luwih akeh indireksi ing antarane. Pasangna metrik kompleksitas karo review kualitatif apa dekomposisi sejatine njlentrehake kode, utawa mung mindhah kompleksitas menyang panggonan sing metrik ora bisa ndeleng maneh.

### Bedakna kompleksitas esensial saka kompleksitas kebetulan sadurunge nanggapi

Sadurunge nganggep skor kompleksitas dhuwur minangka masalah sing kudu didandani, takon apa masalah ing ngisor sejatine mbutuhake jalur mandhiri sakmono akehe, logika itungan pajak sah duwe akeh cabang, umpamane, utawa apa kompleksitas teka saka sebab sing bisa dihindari: kondisional bersarang jero sing bisa diratakan, logika duplikat sing bisa digabung, utawa wates tanggung jawab sing ora cetha sing bisa digambar maneh. Mung kategori kapindho iku masalah kualitas sejati sing kudu didorong metrik iki kanggo didandani.

### Lacaken tren lan outlier, ora mung rata-rata potret

Skor kompleksitas rata-rata saindhenging basis kode sing obah sithik arang bisa ditindakake piyambak; kompleksitas file tartamtu sing munggah tajem sajrone pirang-pirang owah-owahan, utawa sawetara outlier ekstrem ing basis kode sing liyane apik, iku sinyal sing luwih migunani. Lacaken tren ing wektu lan buntut outlier, lan gunakna kanggo micu panyelidikan spesifik lan ditargetake tinimbang inisiatif pangurangan kompleksitas sing amba lan ora fokus.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Ambang universal absolut | Prasaja, konsisten, gampang diotomatisasi | Ora nggatekake bedane domain sing sah; bisa diakali dening dekomposisi |
| Ambang relatif marang basis kode | Luwih disetel marang konteks nyata | Mbutuhake persiapan luwih akeh lan kalibrasi maneh périodik |
| Kompleksitas minangka gerbang build otomatis | Nggeguyu konsistensi tanpa beban review manungsa | Bisa mblokir kode kompleks nanging dirancang apik, utawa ngganjar dekomposisi sing diobfuskasi |
| Kompleksitas minangka sinyal triase kanggo review manungsa | Nyekel masalah kualitas sejati sing bakal kelewatan dening dekomposisi piyambak | Mbutuhake wektu review manungsa luwih akeh tinimbang gerbang otomatis lengkap |

Ketegangan utama yaiku **otomatisasi versus pertimbangan**. Gerbang kompleksitas otomatis lengkap murah ditegakake lan konsisten, nanging bisa mblokir kode kompleks nanging dirancang apik lan ngganjar dekomposisi superfisial sing ngakali skor tanpa sejatine nyederhanakake apa-apa. Selesekna ketegangan kuwi kanthi nggunakake analisis kompleksitas otomatis kanggo mbukak calon review, lan nyisihake pertimbangan sejatine, apa kompleksitas iki esensial utawa kebetulan, apa refactor iki sejatine njlentrehake utawa mung mindhah kompleksitas, kanggo reviewer manungsa tinimbang gerbang otomatis piyambak.

## Pitakon kanggo dirembug karo tim

1. **Apa ambang kompleksitas kita disetel marang distribusi nyata basis kode kita dhewe, utawa dipinjam tanpa kritik saka konvensi industri umum?** Tarik distribusi kompleksitas nyata basis kodemu lan priksa apa ambangmu saiki masuk akal marang kuwi, tinimbang nganggep angka sing umum dikutip berlaku universal kanggo domainmu.

2. **Apa kita tau weruh fungsi dipecah dadi pirang-pirang sing luwih cilik tanpa kode sing diasilake sejatine dadi luwih gampang dimangerteni?** Iki tandha paling cetha saka pola pangakalan dekomposisi sing diperingatake topik iki. Delengen refactor anyar sing dimotivasi utamane dening skor kompleksitas lan nilai kanthi jujur apa nambah kamangertenan sejati.

3. **Ing ngendi ing basis kode kita kompleksitas iku esensial kanggo masalah, lan ing ngendi kebetulan lan bisa didandani?** Telusuri outlier kompleksitas paling dhuwurmu lan pilahen dadi rong kategori iki kanthi eksplisit, amarga mung kategori kapindho makili masalah kualitas sejati lan bisa ditindakake.

4. **Apa kita nggunakake metrik kompleksitas kanggo triase upaya review, utawa minangka gerbang otomatis keras tanpa pertimbangan manungsa?** Rembugen apa pendekatan penegakan saiki ninggalake ruang kanggo pembedaan esensial-versus-kebetulan sing disaranake topik iki, utawa nganggep saben pelanggaran padha ora preduli konteks.

5. **Apa skor kompleksitas tau dienggo, sanajan ora resmi, kanggo ngadili kualitas karya insinyur individu?** Iki ngrisiko jebakan evaluasi-individu padha sing diperingatake topik 3.4 kanggo metrik aktivitas, ditrapake ing kene marang metrik kode, lan ngundang tanggapan pangakalan sing padha.

6. **Kaya apa tren kompleksitas kita sajrone taun kepungkur kanggo file paling kritis lan paling kerep diowahi?** Gabungna iki karo analisis churn lan hotspot saka topik 4.3, amarga file sing tenan kompleks lan kerep diowahi pantes diwenehi perhatian luwih dhisik tinimbang sing kompleks nanging arang disentuh.

## Pandhangan miturut sektor

**Startup.** Metrik kompleksitas biasane kurang urgen ing skala iki; ukuran basis kode cukup cilik nganti kenalan ora resmi asring gawe pengganti pangukuran resmi. Kebiasaan sing pantes diadopsi awal mung nglakokake pemindaian kompleksitas sesekali kanggo nyekel file tartamtu sing meneng-meneng dadi ora bisa diatur sadurunge tim tuwuh kegedhen kanggo weruh sacara ora resmi.

**Usaha cilik.** Umume piranti analisis statis modern nglaporake metrik kompleksitas minangka bagean saka setelan linting sing luwih amba, gratis utawa murah; gunakna asile minangka sinyal triase périodik tinimbang nandur modal ing piranti khusus. Fokusna perhatian marang file sing paling kerep diowahi dhisik.

**Perusahaan gedhe.** Metrik kompleksitas ing skala paling berharga yen digabung karo data churn (topik 4.3) kanggo prioritas investasi refactoring ing basis kode sing kegedhen kanggo disurvei manual dening individu apa wae. Setelen ambang per layanan utawa domain tinimbang nerapake siji angka saindhenging organisasi, amarga kompleksitas sing sah beda banget ing ngendi jinis sistem beda.

**Pamarentah.** Sistem pamarentah sing urip suwe asring nglumpukake kompleksitas alon-alon sajrone taun utawa dasawarsa owah-owahan syarat incremental, lan audit kompleksitas bisa dadi piranti sing mbujuk lan konkret kanggo mbenerake investasi modernisasi utawa refactoring marang pemangku kepentingan sing yen ora bakal ndeleng sistem mung "mlaku" lan mula ora pantes diinvestasi.

## Conto

**Perusahaan gedhe.** Perusahaan pamrosesan pembayaran nglakokake audit kompleksitas saindhenging basis kode kanggo pisanan lan nemokake siji fungsi validasi transaksi kanthi skor cyclomatic complexity luwih saka sepuluh kali median basis kode. Panyelidikan nemokake kompleksitas meh sakabehe kebetulan: pirang-pirang taun penanganan kasus khusus sing ditambahake sithik-sithik kanggo panyedhiya pembayaran tartamtu wis nglumpuk dadi kondisional bersarang jero sing bisa distruktur ulang dadi pola strategi sing luwih resik sing misahake logika khusus panyedhiya. Refactor, sing diprioritasake langsung amarga audit kompleksitas ngidentifikasi minangka target paling berharga ing basis kode, nyuda skor kompleksitas fungsi luwih saka 80% lan, sing luwih penting, nyuda laju cacat ing jalur kode spesifik kuwi kanthi kaukur sajrone rong kuartal sabanjure.

**Pamarentah.** Mesin itungan tunjangan sawijining otoritas pajak sing wis dasawarsa nuduhake skor sing dhuwur banget ing metrik kompleksitas ing meh saben fungsi, nuntun anggepan wiwitan yen kabeh sistem butuh nulis ulang saka dhasar. Review fungsi-demi-fungsi sing luwih cedhak sing mbedakake kompleksitas esensial saka kebetulan nemokake yen umume kompleksitas tenan nggambarake aturan hukum ing ngisor, sing sejatine duwe akeh cabang lan kasus khusus sing sah sing diwajibake undang-undang, nalika subset sing luwih cilik teka saka duplikasi sing bisa dihindari ing jalur itungan sing padha. Tim mung nargetake subset kompleksitas-kebetulan kanggo refactoring, ngindhari nulis ulang lengkap sing larang lan beresiko nalika tetep nambah area sistem sing paling tenan bermasalah kanthi bermakna.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka nggunakake metrik kompleksitas kanthi apik yaiku investasi refactoring sing ditargetake lan nilai dhuwur: conto perusahaan pembayaran ing ndhuwur nuduhake siji perbaikan sing ditargetake kanthi apik, diidentifikasi liwat analisis kompleksitas, sing nyuda cacat kanthi kaukur persis ing jalur kode sing paling beresiko, kanthi bagean cilik saka biaya sing dibutuhake inisiatif refactoring amba lan ora ditargetake.

Total biaya kepemilikan kurang: umume toolchain pangembangan modern ngitung metrik kompleksitas kanthi otomatis minangka bagean analisis statis (topik 4.4), lan investasi sejati yaiku wektu pertimbangan manungsa kanggo nafsirake asil kanthi bener, mbedakake kompleksitas esensial saka kebetulan lan nyekel pangakalan dekomposisi, tinimbang biaya piranti anyar sing signifikan.

## Anti-pola lan jebakan

- **Nganggep skor kompleksitas minangka putusan kualitas langsung:** ngukur siji sipat spesifik, dudu kualitas kode sakabehe.
- **Mecah fungsi kanggo ngakali skor tanpa penyederhanaan sejati:** pola pangakalan dekomposisi sing dijenengake topik iki khusus.
- **Nerapake ambang universal tanpa nyetel marang basis kodemu dhewe:** ngasilake penegakan kakehan longgar utawa kakehan ketat gumantung domain.
- **Nggunakake metrik kompleksitas kanggo ngevaluasi insinyur individu:** ngundang pangakalan lan salah nerapake metrik sing dimaksudake kanggo triase, dudu pertimbangan.
- **Nganggep kabeh kompleksitas padha bisa didandani:** kompleksitas esensial saka masalah sing tenan angel dudu cacat sing kudu dieliminasi.
- **Ora nggatekake tren lan outlier kanggo rata-rata saindhenging basis kode sing rata:** kelewatan sinyal paling bisa ditindakake sing diwenehake kulawarga metrik iki.

## Model kematangan

- **Tingkat 1, Miwiti:** Kompleksitas ora diukur, utawa diukur nganggo ambang universal umum lan ora ditliti sing ditrapake tanpa kritik.
- **Tingkat 2, Ngembangake:** Metrik kompleksitas dikumpulake nanging arang ditindakake, lan ora ana pembedaan antarane kompleksitas esensial lan kebetulan.
- **Tingkat 3, Standarisasi:** Ambang disetel marang distribusi basis kode dhewe, lan metrik kompleksitas konsisten ngarahake triase review lan refactoring saindhenging organisasi.
- **Tingkat 4, Ngatur:** Tren kompleksitas lan outlier dipantau kanthi aktif lan digabung karo data churn (topik 4.3) kanggo prioritas investasi refactoring; pangakalan dekomposisi diwaspadai kanthi aktif.
- **Tingkat 5, Orkestrasi:** Organisasi bisa nuduhake perbaikan laju cacat sing kaukur lan spesifik sing dilacak langsung menyang investasi refactoring sing diinformasikake kompleksitas, lan data kompleksitas iku input rutin lan dipercaya kanggo keputusan investasi rekayasa.

## Gagasan kanggo dirembug

1. Apa fungsi utawa file paling kompleks kita, lan apa kompleksitase esensial utawa kebetulan?
2. Apa kita tau ngakali skor kompleksitas liwat dekomposisi tanpa penyederhanaan nyata?
3. Apa ambang kita disetel marang basis kode kita dhewe, utawa dipinjam tanpa kritik?
4. Ing ngendi kompleksitas dhuwur tumpang tindih karo churn dhuwur ing basis kode kita saiki?
5. Apa data kompleksitas tau menehi informasi marang keputusan investasi refactoring, utawa nganggur ora dienggo?

## Poin utama

- Metrik kompleksitas kaya **cyclomatic complexity** ngramalake kesulitan pengujian lan cacat; ora ngukur kualitas kode sakabehe langsung.
- Bedakna **kompleksitas esensial** (saka masalah sing tenan angel) saka **kompleksitas kebetulan** (bisa dihindari liwat desain luwih apik) sadurunge nanggapi skor dhuwur.
- Waspadai **pangakalan dekomposisi**: mecah kode kanggo nurunake skor tanpa sejatine nyederhanakake apa-apa.
- Gunakna metrik kompleksitas kanggo **triase**, ngarahake upaya review manungsa lan refactoring, dudu minangka kartu skor individu utawa gerbang otomatis kaku.
- Setelen ambang marang **distribusi basis kodemu dhewe**, lan lacaken **tren lan outlier**, ora mung rata-rata rata.

## Referensi lan bacaan luwih lengkap

- McCabe, Thomas J., "A Complexity Measure," *IEEE Transactions on Software Engineering* (1976): makalah cyclomatic complexity asli.
- *Code Complete*, dening Steve McConnell (pituduh praktis babagan ngatur kompleksitas ing konstruksi piranti lunak).
- *Working Effectively with Legacy Code*, dening Michael Feathers (teknik kanggo nyuda kompleksitas kanthi aman ing kode sing wis ana lan angel diowahi).
- Campbell, G. Ann, "Cognitive Complexity: A New Way of Measuring Understandability" (SonarSource, 2018): metrik cognitive complexity lan pembedaane saka cyclomatic complexity.

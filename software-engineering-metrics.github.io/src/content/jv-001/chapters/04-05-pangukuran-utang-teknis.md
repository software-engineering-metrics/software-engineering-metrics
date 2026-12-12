# 4.5 Pangukuran utang teknis

## Ringkesan lan motivasi

**[Utang teknis](https://en.wikipedia.org/wiki/Technical_debt)**, metafora sing digawe Ward Cunningham, nggambarake biaya sing nglumpuk saka dalan cendhak ing jaman biyen, keputusan praktis sing ngirim sawijining perkara luwih awal nanging ninggalake basis kode luwih angel diowahi mengko, kaya utang finansial ngidini sampeyan mbuwang saiki kanthi biaya bunga mengko. Saben basis kode nggawa sawetara utang teknis, lan kuwi ora otomatis kegagalan; nilai sejati metafora yaiku mbingkai utang minangka kompromi sing bisa diatur tinimbang rahasia sing nggawe isin utawa beban permanen sing ora bisa dihindari. Topik iki babagan ndadekake kompromi kuwi katon lan bisa diatur liwat pangukuran, tinimbang ninggalake minangka kuwatir samar sing terus-terusan diturunake prioritase sing dirasakake saben insinyur nanging ora ana sing bisa tumindak nganggo bukti.

Topik sadurunge iki, kompleksitas (4.1), cakupan (4.2), churn lan hotspot (4.3), lan analisis statis (4.4), saben mbukak siji segi utang teknis. Tugas topik iki yaiku sintesis: ngowahi sinyal-sinyal kapisah kuwi, ditambah item sing ora tau muncul ing pemindaian otomatis apa wae (dalan cendhak arsitektur sing ora didokumentasi, migrasi sing sengaja ditundha), dadi siji backlog sing diprioritasake lan katon sing saingan kanthi adil kanggo investasi nglawan karya fitur, tinimbang kalah ing saingan kuwi kanthi standar mung amarga ora duwe metrik lan ora duwe juru wicara ing rapat perencanaan.

Kanggo tim gedhe, utang teknis sing ora diatur nambah kanthi cara sing tenan mbebayani lan gampang disepelekake: saben dalan cendhak anyar ndadekake owah-owahan sabanjure rada luwih angel, sing nggawe tekanan kanggo dalan cendhak luwih akeh, sing nambah luwih lanjut. Organisasi enterprise lan pamarentah sing njaga sistem sajrone pirang-pirang taun utamane kena efek nambah iki, lan rekomendasi utama topik iki, backlog utang sing katon, kaukur, lan diprioritasake, iku mekanisme sing ngidini organisasi sejatine ngatur kompromi kanthi sengaja tinimbang hanyut menyang krisis.

## Prinsip utama

- **Utang teknis iku metafora sing disengaja kanggo kompromi sing bisa diatur, dudu rahasia sing nggawe isin.** Sawetara utang, dijupuk kanthi sengaja, iku keputusan bisnis sing wajar.
- **Utang sing ora diukur kalah ing saingan prioritas nglawan karya fitur kanthi standar,** dudu amarga kurang penting, nanging amarga ora duwe juru wicara sing katon.
- **Kuantifikasi utang nganggo istilah sing bisa ditimbang pengambil keputusan: biaya kanggo ndandani versus biaya nggawa.** Klaim samar "kodene rusuh" arang saingan kanthi apik nglawan panjaluk fitur sing konkret.
- **Utang nambah.** Saben dalan cendhak anyar ndadekake owah-owahan ing mbesuk rada luwih angel, lan efek kuwi nggancang yen ora diatur.
- **Ora kabeh utang kudu dibayar.** Sawetara pantes digawa tanpa wates yen biaya ndandani ngluwihi biaya urip karo.

## Rekomendasi

### Bangun siji backlog utang teknis sing katon

Konsolidasikna sinyal saka topik sadurunge bagian iki, outlier kompleksitas, area laju mateni mutasi kurang, hotspot, temuan analisis statis sing durung rampung, bareng item utang sing mung bisa diidentifikasi manungsa (dalan cendhak arsitektur, upgrade dependensi sing ditundha, workaround sing ora didokumentasi), dadi siji backlog sing katon, dilacak kanthi ketatan lan visibilitas padha karo backlog fiturmu. Utang sing mung manggon ing memori insinyur individu utawa ing komentar kode sing kasebar kanthi efektif ora ana kanggo tujuan prioritas.

### Kuantifikasi saben item utang lan biaya nggawane

Kanggo saben item, prakirakna rong angka: biaya kanggo ndandani (wektu rekayasa, risiko perbaikan dhewe) lan biaya nggawa ora didandani (sepira alon karya sing gegandhengan, pira risiko cacat tambahan sing dibawa, pira mblokir karya liyane). Pambingkaian iki, dipinjam langsung saka logika metafora utang finansial dhewe, menehi pengambil keputusan dhasar nyata kanggo mbandhingake karo biaya lan nilai sing diarepake karya fitur, tinimbang keluhan abstrak lan ora kaukur.

### Prioritasake nganggo dampak, dudu umur utawa juru wicara paling banter

Ringkaten item utang miturut kombinasi biaya nggawa lan sepira kerep kode sing kena disentuh (data churn topik 4.3 langsung migunani ing kene): item ing pojok basis kode sing arang diowahi, sepira ora nyenengake, penting luwih kurang banget tinimbang sing manggon langsung ing dalan pangembangan paling aktifmu. Tolak prioritas miturut item endi sing wis paling suwe ing backlog utawa insinyur endi sing paling ngotot mbela, loro-lorone ora gegandhengan kanthi andal karo dampak bisnis sejati.

### Alokasikna kapasitas khusus lan dilindhungi kanggo remediasi utang

Backlog utang sing kudu saingan item demi item nglawan saben panjaluk fitur mlebu ing saben siklus perencanaan cenderung kalah terus-terusan, amarga karya fitur biasane duwe juara bisnis sing luwih cetha lan luwih langsung. Alokasikna persentase kapasitas rekayasa sing dilindhungi, pola umum yaiku antarane 10% lan 20%, khusus kanggo remediasi utang, diputusake sadurunge tinimbang dirundingake anyar saben sprint, supaya pambayaran utang kedadeyan kanthi lumrah tinimbang mung sawise krisis.

### Tampa sawetara utang minangka permanen, lan kandhakna kanthi eksplisit

Ora saben item kalebu ing rencana remediasi aktif. Ing ngendi biaya ndandani tenan ngluwihi biaya nggawa item tanpa wates, utamane kanggo kode ing sistem sing stabil, arang disentuh, lan bakal pensiun, dokumentasikna keputusan kuwi kanthi eksplisit lan pindhahna item menyang kategori sing sengaja diturunake prioritase tinimbang ngidini ana tanpa wates ing backlog aktif ing ngendi anane sing terus-terusan meneng-meneng nuduhake karya sing ora bakal sejatine kedadeyan.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Ora ana pelacakan utang resmi | Ora ana beban | Utang kalah ing saingan prioritas kanthi standar; nambah kanthi ora katon |
| Kesadaran utang ora resmi lan ad hoc | Beban kurang, sawetara visibilitas | Ora konsisten; gumantung marang memori lan advokasi individu |
| Backlog utang resmi lan kaukur | Saingan kanthi adil kanggo investasi; ngidini kompromi sing diinformasikake | Mbutuhake pangreksan terus-terusan lan disiplin kuantifikasi |
| Kapasitas remediasi khusus lan dilindhungi | Njamin pambayaran kedadeyan kanthi konsisten, ora mung reaktif | Nyuda kapasitas sing kasedhiya kanggo karya fitur ing jangka cendhak |

Ketegangan utama yaiku **tekanan pangiriman langsung versus kemampuan dijaga jangka dawa**. Karya fitur meh tansah duwe juara bisnis sing luwih cetha lan luwih langsung tinimbang remediasi utang, sing nggawe tekanan struktural supaya utang kalah ing saben keputusan prioritas individu sanajan biaya kumulatife dhuwur. Selesekna ketegangan kuwi kanthi nyingkirake remediasi utang saka saingan item-demi-item babar pisan liwat kapasitas sing dilindhungi lan wis dialokasikake, supaya kompromi diputusake kanthi sengaja lan sadurunge tinimbang dirembug maneh, lan biasane kalah, ing saben siklus perencanaan.

## Pitakon kanggo dirembug karo tim

1. **Apa kita duwe siji backlog utang teknis sing katon, utawa kesadaran utang umume manggon ing sirahe insinyur individu?** Yen jawaban jujure sing terakhir, iku celah paling gedhe sing disaranake topik iki kanggo ditutup dhisik.

2. **Kanggo item utang paling dhuwur kita, apa kita bisa nyatakake biaya kanggo ndandani lan biaya kanggo nggawane kanthi cukup spesifik kanggo dibandhingake kanthi adil karo panjaluk fitur?** Yen ora, latihan kuantifikasi iki bareng-bareng minangka latihan klompok nganggo item nyata lan saiki.

3. **Pira persentase kapasitas rekayasa kita sing sejatine menyang remediasi utang, lan apa persentase kuwi diputusake kanthi sengaja utawa mung kebeneran apa wae sing isih ana sawise karya fitur dialokasikake?** Delengen sprint anyar sejatimu lan itungen angka nyata tinimbang ngandelake kesan.

4. **Apa backlog utang kita diprioritasake miturut dampak bisnis sejati, utawa miturut item endi sing wis diangkat paling ngotot utawa wis paling suwe ana?** Cek silang prioritas saiki marang data churn (topik 4.3) lan deleng apa loro-lorone cocog.

5. **Item utang endi sing kudu kita tampa kanthi eksplisit minangka permanen, tinimbang ngidini ana tanpa wates ing backlog aktif?** Identifikasi paling ora siji item nyata ing ngendi biaya ndandani tenan ngluwihi biaya nggawa, lan rembugen mindhah menyang status sing sengaja diturunake prioritase.

6. **Kepriye backlog utang kita owah sajrone setaun kepungkur, tuwuh, nyusut, utawa tetep rata, lan apa tren kuwi cocog karo intuisi kita?** Lacaken iki ing wektu tinimbang mung ndeleng siji potret; tren asring luwih informatif tinimbang ukuran absolut ing wektu apa wae.

## Pandhangan miturut sektor

**Startup.** Utang sing sengaja lan diinformasikake asring dadi strategi sing wajar ing tahap iki: ngirim cepet kanggo nvalidasi hipotesis, kanthi rencana sing cetha kanggo nyawang maneh dalan cendhak tartamtu yen produk mbuktekake, iku kompromi sing sah, dudu kegagalan. Risikone yaiku ilang jejak dalan cendhak endi sing sengaja lan bisa dibalekake versus endi sing meneng-meneng dadi tanggungan permanen lan ora ditliti nalika basis kode tuwuh.

**Usaha cilik.** Dhaptar prasaja lan bareng, sanajan ora resmi, sing nyebut dalan cendhak sing dingerteni lan biaya kasar kanggo ndandani biasane cukup ing skala iki. Disiplin utama sing pantes diadopsi yaiku périodik nyawang maneh dhaptar kuwi tinimbang ngidini nglumpuk meneng-meneng lan dadi ora katon amarga wis akrab.

**Perusahaan gedhe.** Kapasitas remediasi sing dilindhungi lan wis dialokasikake paling penting ing kene, amarga saingan prioritas individu antarane utang lan karya fitur kanthi andal milih fitur ing puluhan tim bebarengan tanpa penyeimbang struktural. Standarisasikna praktik kuantifikasi utang saindhenging organisasi supaya item utang bisa dibandhingake kanthi adil ing antarane tim kanggo keputusan investasi tingkat portofolio.

**Pamarentah.** Sistem urip suwe nglumpukake utang sajrone taun utawa dasawarsa owah-owahan syarat incremental sing dhewe-dhewe wajar, asring tanpa pelacakan utang resmi babar pisan nganti krisis meksa masalah. Backlog utang sing kaukur lan katon iku piranti sing tenan mbujuk kanggo mbenerake anggaran modernisasi marang badan pengawas, amarga ngowahi klaim samar "sistem wis tuwa" dadi kasus investasi sing spesifik lan ana biayane.

## Conto

**Perusahaan gedhe.** Platform billing sawijining perusahaan telekomunikasi wis nglumpukake luwih saka sedasawarsa utang teknis sing diakoni sacara ora resmi nanging ora tau dilacak resmi, kanthi insinyur rutin nyebut "mesin billing iku rusuh" ing retrospektif tanpa tindak lanjut. Direktur rekayasa anyar mbutuhake saben tim mbangun backlog utang sing kaukur, ngira biaya ndandani lan biaya nggawa kanggo saben item, lan ngalokasekake 15% tetep saka kapasitas rekayasa kanggo remediasi utang ing mbesuk. Sajrone setaun, lima item biaya-nggawa paling dhuwur, makili bagean cilik saka total backlog miturut cacah, wis rampung, lan change failure rate (topik 2.10) kanggo deploy sing gegandhengan karo billing apik kanthi kaukur, nuduhake dampak ora proporsional saka nargetake item biaya-nggawa paling dhuwur dhisik tinimbang nggarap backlog kanthi urutan sembarangan.

**Pamarentah.** Sistem pamrosesan data inti sawijining lembaga statistik nasional, asline dibangun luwih saka rong puluh taun sadurunge, durung tau duwe penilaian utang resmi sanajan staf akeh sing ngakoni sacara ora resmi yen bagean signifikan rapuh lan kurang dimangerteni. Penilaian utang terstruktur, nggabung temuan analisis statis, data hotspot, lan wawancara karo insinyur sing isih ana sing ngerti komponen paling lawas, ngasilake backlog sing kaukur lan diprioritasake sing langsung ndhukung panjaluk anggaran modernisasi pirang-pirang taun. Kritis, penilaian uga kanthi eksplisit ngidentifikasi sawetara komponen warisan sing stabil lan arang disentuh minangka wajar ditinggalake ora owah, ngindhari nulis ulang sistem lengkap sing kakehan amba lan larang lan milih investasi sing ditargetake ing area spesifik sing ditunjukake data nggawa biaya terus-terusan paling dhuwur.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka ngatur utang teknis kanthi sengaja yaiku biaya nambah sing dihindari: saben dalan cendhak sing ora ditangani ndadekake owah-owahan ing mbesuk rada luwih angel, lan efek kuwi nggancang tanpa intervensi, pungkasane ngasilake basis kode sing rapuh nganti sanajan owah-owahan prasaja dadi alon lan beresiko. Conto telekomunikasi ing ndhuwur nuduhake bali kanthi konkret: nargetake sawetara item biaya-nggawa paling dhuwur ngasilake perbaikan pangiriman lan kualitas sing kaukur, ora proporsional karo bagean moderat saka total backlog sing diwakili item kuwi.

Total biaya kepemilikan yaiku kapasitas sing dilindhungi sing dialokasikake kanggo remediasi, biasane 10% nganti 20% wektu rekayasa, biaya nyata lan katon sing saingan karo kacepetan fitur ing jangka cendhak. Biaya kuwi sepadan dibayar amarga alternatife, utang sing ora diatur lan nambah, pungkasane regane luwih akeh banget ing pangiriman sing alon lan laju cacat sing dhuwur ing saindhenging basis kode, dudu mung item spesifik sing ditinggalake ora ditangani.

## Anti-pola lan jebakan

- **Ora ana backlog utang sing katon lan dilacak:** utang kalah ing saingan prioritas kanthi standar lan nambah kanthi ora katon.
- **Klaim utang sing samar lan ora kaukur:** arang saingan kanthi apik nglawan panjaluk fitur sing konkret lan kaukur ing perencanaan.
- **Ngprioritasake utang miturut umur utawa volume advokasi tinimbang dampak:** nyasarake kapasitas remediasi sing winates.
- **Ora ana kapasitas sing dilindhungi kanggo remediasi:** pambayaran utang mung kedadeyan kanthi reaktif, sawise krisis, tinimbang minangka praktik rutin lan sengaja.
- **Nganggep kabeh utang padha pantes didandani:** mbuwang upaya ing item dampak kurang nalika item biaya-nggawa dhuwur tetep ora ditangani.
- **Ngidini utang ana tanpa wates ing backlog aktif tanpa tau mutusake yen permanen:** nuduhake karya ing mbesuk sing ora bakal sejatine kedadeyan lan ngrusuhi prioritas sejati.

## Model kematangan

- **Tingkat 1, Miwiti:** Utang teknis dirembug sacara ora resmi, tanpa backlog sing dilacak lan tanpa kuantifikasi; terus-terusan kalah karo karya fitur.
- **Tingkat 2, Ngembangake:** Sawetara tim nglacak utang sacara ora resmi, nanging ora ana kuantifikasi konsisten, visibilitas antar tim, utawa kapasitas remediasi sing dilindhungi.
- **Tingkat 3, Standarisasi:** Backlog utang sing katon lan kaukur ana saindhenging organisasi, kanthi kapasitas remediasi sing dilindhungi dialokasikake kanthi konsisten.
- **Tingkat 4, Ngatur:** Item utang diprioritasake miturut dampak sing kaukur (biaya nggawa digabung karo churn), lan utang sing ditampa permanen didokumentasi kanthi eksplisit tinimbang ditinggalake ambigu.
- **Tingkat 5, Orkestrasi:** Organisasi bisa nuduhake perbaikan pangiriman utawa kualitas sing spesifik lan kaukur sing dilacak menyang remediasi utang sing ditargetake, lan manajemen utang iku input rutin lan dipercaya kanggo keputusan investasi rekayasa bareng karya fitur.

## Gagasan kanggo dirembug

1. Apa item utang biaya-nggawa paling dhuwur kita saiki, lan apa kita bisa ngukur?
2. Pira persentase kapasitas kita sing sejatine menyang remediasi utang dina iki?
3. Item utang endi sing kudu kita tampa kanthi eksplisit minangka permanen tinimbang ninggalake ambigu ing backlog kita?
4. Apa backlog utang kita wis tuwuh, nyusut, utawa tetep rata sajrone setaun kepungkur?
5. Apa sing bakal dibukak penilaian utang sing kaukur sing kelewatan kesadaran ora resmi kita saiki?

## Poin utama

- Utang teknis iku **kompromi sing bisa diatur, dudu rahasia sing nggawe isin**; kuantifikasikna tinimbang ninggalake minangka kuwatir samar sing terus-terusan diturunake prioritase.
- **Kuantifikasikna biaya kanggo ndandani versus biaya kanggo nggawa** kanggo saben item supaya saingan kanthi adil nglawan karya fitur.
- **Prioritasake miturut dampak** (biaya nggawa digabung karo churn), dudu umur utawa volume advokasi.
- Alokasikna **kapasitas remediasi khusus lan dilindhungi**, diputusake sadurunge, amarga utang kanthi andal kalah ing saingan item-demi-item nglawan karya fitur yen ora.
- **Tampa sawetara utang kanthi eksplisit minangka permanen** ing ngendi biaya ndandani ngluwihi biaya nggawa, tinimbang ninggalake ambigu ing backlog aktif.

## Referensi lan bacaan luwih lengkap

- Cunningham, Ward, "The WyCash Portfolio Management System" (laporan pengalaman OOPSLA, 1992): asal-usul metafora utang teknis.
- *Managing Technical Debt: Reducing Friction in Software Development*, dening Philippe Kruchten, Robert Nord, lan Ipek Ozkaya (perlakuan komprehensif babagan pangukuran lan manajemen utang teknis).
- *Refactoring: Improving the Design of Existing Code*, dening Martin Fowler (teknik remediasi sing pungkasane dijupuk backlog utang).
- *Your Code as a Crime Scene*, dening Adam Tornhill (analisis hotspot minangka input kanggo prioritas utang, topik 4.3).

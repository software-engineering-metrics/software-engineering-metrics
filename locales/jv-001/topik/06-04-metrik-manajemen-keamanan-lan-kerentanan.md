# 6.4 Metrik manajemen keamanan lan kerentanan

## Ringkesan lan motivasi

Topik iki nutup Bagian 6 kanthi nggedhekake disiplin keandalan sing wis dibangun bagian iki, penetapan target, pasangan pager pengaman, pelaporan insiden jujur, menyang risiko sing beda nanging gegandhengan rapet: dudu apa sistem gagal dhewe, nanging apa ana wong sing nggawe gagal, utawa ngeksploitasi, kanthi sengaja. Metrik **manajemen kerentanan** ngukur sepira apik organisasi nemokake lan ndandani kelemahan keamanan sadurunge dieksploitasi: pira kerentanan ana, sepira abot, lan kritis, sepira cepet diremediasi sawise ditemokake, amarga kerentanan sing dikenal nanging ora ditambal iku risiko tetep lan bisa diukur sing organisasi wis milih nggawa, salah siji kanthi sengaja utawa liwat kelalaian.

Kuwatir utama topik iki padha karo perlakuan topik 4.4 babagan temuan analisis statis langsung: cacah kerentanan mentah iku metrik sing ora apik, nyampur masalah sepele lan kritis, lan kena persis risiko gaming sing padha, penyempitan definisi, suppression, lan gaming ambang, sing diterangake topik 1.2 kanthi umum. Tambahan spesifik sing dibutuhake metrik keamanan yaiku wektu-kanggo-remediasi sing dilacak marang keparahan, amarga kerentanan kritis sing ora ditambal pirang-pirang sasi makili risiko sing beda banget saka kerentanan sing padha sing kecekel lan didandani ing sadina, informasi sing ora bisa digawa cacah prasaja piyambak.

Kanggo tim gedhe, metrik keamanan nggawa akibat ngluwihi risiko teknis langsung: organisasi enterprise ngadhepi paparan kontraktual lan reputasi saka pelanggaran, lan organisasi pamarentah ngadhepi akibat keamanan nasional, hukum, lan kapercayan publik sing ndadekake metrik keamanan dadi perkara kepentingan publik sejati, dudu mung kuwatir rekayasa internal. Topik iki nganggep manajemen kerentanan kanthi ketatan lan disiplin pasangan-pager-pengaman padha sing ditrapake buku iki sajrone, amarga metrik keamanan kena saben risiko gaming sing diterangake buku iki, kanthi taruhan sing luwih dhuwur yen gaming kasil.

## Prinsip utama

- **Wektu-kanggo-remediasi miturut keparahan luwih penting tinimbang cacah kerentanan mentah.** Masalah kritis sing ora ditambal pirang-pirang sasi iku risiko sing beda banget saka masalah sing padha sing kecekel lan didandani cepet.
- **Metrik keamanan kena risiko gaming padha karo temuan analisis statis** (topik 4.4), kanthi taruhan luwih dhuwur yen gaming kasil.
- **Klasifikasi keparahan butuh kriteria njaba lan standar** ing ngendi bisa, dudu pertimbangan internal murni sing bisa ngambang menyang kelonggaran.
- **Kerentanan sing diungkap lan didandani cepet iku tandha proses sehat, dudu kegagalan sing kudu didhelikake.** Ngukum pengungkapan nyegah pelaporan sing dadi gumantungan kabeh sistem iki.
- **Utang keamanan iku kategori utang teknis** (topik 4.5) lan kudu saingan kanggo kapasitas remediasi sing diprioritasake kanthi dhasar eksplisit lan kaukur sing padha.

## Rekomendasi

### Lacaken wektu-kanggo-remediasi miturut keparahan minangka metrik utama

Kanggo saben kerentanan sing ditemokake, cathet keparahane (nggunakake skala standar kayata [Common Vulnerability Scoring System](https://en.wikipedia.org/wiki/Common_Vulnerability_Scoring_System), CVSS, ing ngendi ditrapake) lan lacaken wektu saka panemuan nganti remediasi sejati, dudu nganti tiket ditutup utawa perbaikan digabung nanging durung dideploy. Setel target wektu-remediasi eksplisit miturut keparahan, umume diukur ing dina kanggo masalah kritis lan minggu kanggo keparahan luwih kurang, lan lacaken kepatuhan marang target kuwi minangka metrik kesehatan keamanan utama, tinimbang cacah kerentanan mentah lan ora dibobot.

### Gunakna penilaian keparahan standar, dudu pertimbangan internal murni

Ing ngendi sistem penilaian njaba standar kaya CVSS kasedhiya, gunakna minangka dhasar utama kanggo klasifikasi keparahan tinimbang ngandelake pertimbangan internal sing bisa ora konsisten kanthi lengkap. Iki niru disiplin klasifikasi cacat lolos topik 5.1 lan disiplin klasifikasi insiden topik 6.2, ditrapake ing kene marang keamanan khusus, lan nolak risiko drift longgar padha sing diperingatake topik kuwi, amarga skor sing dilabuhake ing njaba luwih angel meneng-meneng didefinisi maneh mudhun tinimbang sing internal murni.

### Bangun budaya pengungkapan kerentanan lan pelaporan internal sing tenan non-hukuman

Trapna prinsip postmortem tanpa nyalahake topik 6.2 langsung marang keamanan: insinyur sing nemokake lan nglaporake kerentanan sing dienalake dheweke, utawa peneliti sing ngungkapake kanthi tanggung jawab sing ditemokake saka njaba, kudu dianggep nyedhiyakake layanan berharga, dudu ngakoni kegagalan. Ngukum pengungkapan, internal utawa saka peneliti njaba, kanthi andal nyegah persis pelaporan sing dadi gumantungan kabeh sistem manajemen kerentanan, ndorong risiko nyata menyang jero lemah tinimbang menyang proses remediasi sing diatur.

### Perlakokna utang keamanan minangka kategori ing njero backlog utang teknismu

Lebokna kerentanan sing dikenal lan risiko ditampa, sing sengaja durung diremediasi amarga prioritas saingan, menyang backlog utang teknis sing katon lan kaukur padha sing diterangake ing topik 4.5, kanthi pambingkaian biaya-kanggo-ndandani versus biaya-kanggo-nggawa sing padha. Iki nyegah risiko keamanan salah siji ilang menyang status "kita ngerti babagan iki" sing ora katon lan ora didokumentasi utawa saingan ora adil marang karya fitur tanpa kasus prioritas sing eksplisit lan kaukur.

### Gabungna metrik kerentanan karo konteks paparan lan kemampuan dieksploitasi

Ora saben kerentanan kanthi skor keparahan nominal padha nggawa risiko sejati padha: kerentanan kritis ing piranti internal tanpa paparan jaringan njaba iku risiko sing beda saka keparahan nominal padha ing layanan sing madhep internet sing nangani data pelanggan. Ing ngendi bisa, bobotana prioritas miturut paparan sejati lan konteks kemampuan dieksploitasi, ora mung skor keparahan, supaya kapasitas remediasi konsentrasi ing item risiko paling dhuwur sejati dhisik.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Cacah kerentanan mentah | Prasaja dilaporake | Nyampur masalah sepele lan kritis; gampang diakali liwat suppression |
| Pelacakan kabobot keparahan, wektu-kanggo-remediasi | Nggambarake paparan risiko sejati ing wektu | Mbutuhake klasifikasi lan pelacakan sing disiplin lan konsisten |
| Pertimbangan keparahan internal murni | Luwes, cocog karo konteks | Cenderung drift longgar lan ora konsisten ing antarane tim |
| Penilaian njaba standar (umpamane CVSS) ditambah pembobotan konteks | Konsisten, dilabuhake ing njaba, nolak gaming | Mbutuhake analisis konteks tambahan kanggo prioritas sing tenan akurat |

Ketegangan utama yaiku **konsistensi versus konteks**. Pendekatan penilaian standar murni iku konsisten lan tahan gaming nanging bisa kelewatan konteks sejati, paparan lan kemampuan dieksploitasi, sing nemtokake risiko sejati; pendekatan kontekstual lan dipertimbangake internal murni nangkep nuansa nanging cenderung risiko drift longgar padha sing diperingatake buku iki kanggo saben metrik liyane sing gumantung klasifikasi. Selesekna ketegangan kuwi kanthi nglabuhake ing penilaian standar minangka dhasar konsisten, banjur nrapake pembobotan konteks sing didokumentasi lan bisa diaudit ing ndhuwure, tinimbang salah siji ekstrem piyambak.

## Pitakon kanggo dirembug karo tim

1. **Apa kita nglacak wektu-kanggo-remediasi miturut keparahan, utawa mung cacah kerentanan mentah?** Tarik metrik saiki sejatimu lan priksa apa mbedakake masalah kritis sing ora ditambal pirang-pirang sasi saka sing didandani ing sadina, amarga cacah mentah nganggep kahanan beresiko beda banget iki padha.

2. **Apa kita nggunakake sistem penilaian keparahan njaba standar, utawa klasifikasi gumantung marang pertimbangan internal murni sing bisa ora konsisten?** Yen internal murni, rembugen apa sing bakal diowahi ngadopsi standar kaya CVSS babagan praktik klasifikasi saiki.

3. **Apa insinyur sing ngenalake lan banjur nglaporake kerentanan bakal rumangsa aman nglakoni, utawa wedi dihukum?** Iki versi spesifik-keamanan langsung saka pitakon budaya-tanpa-nyalahake topik 6.2, lan jawaban jujur ing kene penting banget kanggo apa data kerentananmu bisa dipercaya babar pisan.

4. **Apa kita duwe backlog kerentanan kanthi risiko ditampa sing katon lan kaukur, utawa status "kita ngerti babagan iki" meneng-meneng dadi ora katon lan ora ditangani ing wektu?** Priksa apa utang keamananmu dilacak kanthi ketatan padha karo backlog utang teknis umum (topik 4.5).

5. **Apa prioritas remediasi kita ngetung paparan sejati lan kemampuan dieksploitasi, utawa mung ngandelake skor keparahan nominal ora preduli konteks?** Pilih conto nyata ing ngendi rong kerentanan kanthi keparahan nominal padha nggawa risiko sejati beda banget, lan rembugen apa proses saiki bakal prioritasake kanthi bener.

6. **Apa klasifikasi keparahan kerentanan tau ngambang mudhun ing wektu tanpa pembenaran cetha?** Iki niru pola definition-gaming sing diperingatake topik 1.2 lan topik 6.2; audit conto klasifikasi anyarmu kanggo risiko spesifik iki.

## Pandhangan miturut sektor

**Startup.** Proses manajemen kerentanan resmi asring ora perlu banget awal, nanging ngadopsi pemindaian dependensi otomatis dhasar lan norma pelaporan internal sing prasaja lan jujur saka wiwitan regane sithik lan nyegah utang keamanan nglumpuk kanthi ora katon sadurunge tim duwe kapasitas ngatasi kanthi sistematis.

**Usaha cilik.** Umume platform pangembangan modern kalebu pemindaian kerentanan otomatis gratis utawa murah kanggo dependensi; aktifna iki awal lan lacaken wektu-kanggo-remediasi kanggo apa wae sing ditandhani kritis, sanajan tanpa fungsi keamanan khusus utawa piranti canggih.

**Perusahaan gedhe.** Penilaian keparahan standar lan konsisten lan budaya pengungkapan sing tenan non-hukuman loro-lorone penting lan loro-lorone luwih angel dijaga ing skala, ing ngendi ora konsisten ing puluhan tim lan drift budaya menyang nggoleki salah sawise insiden serius iku risiko konstan. Investasia ing fungsi tata kelola keamanan khusus kanggo njaga konsistensi klasifikasi lan kanthi aktif nglindhungi budaya pengungkapan.

**Pamarentah.** Metrik keamanan ing kene asring langsung nyilang karo keamanan nasional, kepatuhan regulasi, lan kapercayan publik, lan kerentanan serius sing ditangani salah bisa nggawa akibat ngluwihi pelanggaran sektor swasta khas. Jagaen klasifikasi keparahan sing ketat lan dilabuhake ing njaba, lindhungi budaya pengungkapan internal lan njaba kanthi aktif, lan perlakokna utang keamanan kanthi transparansi lan ketatan prioritas sing disaranake topik iki, amarga kerentanan kritis sing ora didokumentasi lan meneng-meneng ditampa ing infrastruktur publik iku risiko sing tenan serius lan bisa diaudit.

## Conto

**Perusahaan gedhe.** Tim keamanan perusahaan piranti lunak, pirang-pirang taun, nglaporake mung cacah kerentanan mentah marang pimpinan, angka sing wis tren rata, menehi rasa stabilitas palsu. Analisis kabobot-keparahan lan wektu-kanggo-remediasi sing direvisi mbukak yen nalika total cacah rata, kerentanan kritis butuh rata-rata luwih saka sangang puluh dina kanggo diremediasi, adoh ngluwihi target wajar apa wae, amarga saingan ora kasil marang karya fitur ing saben siklus perencanaan tanpa kapasitas khusus lan dilindhungi. Netepake target remediasi 7 dina sing kaku kanggo kerentanan kritis, didhukung kapasitas remediasi utang-keamanan sing dilindhungi niru model alokasi utang teknis topik 4.5, nurunake wektu remediasi kritis rata-rata dadi kurang saka limang dina sajrone rong kuartal.

**Pamarentah.** Lembaga infrastruktur nasional nemokake, sawise audit keamanan njaba, yen insinyur internal wis sacara ora resmi ngindhari nglaporake kerentanan sing ditemokake ing kode dhewe, wedi bakal katon ala ing review kinerja, paralel sing cetha karo pola pelaporan insiden kurang sing didorong nyalahake topik 6.2. Lembaga netepake kebijakan eksplisit lan dikomunikasekake kanthi umum sing nglindhungi pelapor kerentanan internal saka akibat kinerja apa wae, dimodelake langsung ing praktik tanggapan-insiden tanpa nyalahake, lan laporan kerentanan internal mundhak kanthi substansial sajrone taun sabanjure, asil sing pimpinan lembaga kanthi bener nafsirake minangka bukti deteksi sing luwih apik lan pelaporan jujur, dudu bukti kualitas kode sing mudhun, ngindhari kesimpulan alami nanging salah yen angka sing mundhak mesthi tegese kahanan saya ala.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka manajemen kerentanan sing ketat, diklasifikasi kanthi apik, lan dilaporake kanthi jujur yaiku biaya pelanggaran sing dihindari, sing kanggo insiden keamanan serius asring ngluwihi biaya remediasi proaktif pirang-pirang kali, bareng karo karusakan regulasi, kontraktual, lan reputasi sing dihindari. Conto perusahaan piranti lunak ing ndhuwur nuduhake mekanisme spesifik: utang keamanan wis meneng-meneng kalah ing saingan prioritas marang karya fitur pirang-pirang taun, persis pola sing diperingatake topik 4.5 kanggo utang teknis umume, nganti kapasitas remediasi sing dilindhungi ndandani langsung.

Total biaya kepemilikan kalebu piranti pemindaian otomatis, kapasitas remediasi sing dilindhungi sing disaranake topik iki kanggo dialokasekake, lan investasi budaya lestari ing praktik pengungkapan non-hukuman. Biaya kuwi moderat dibandhingake biaya kerentanan serius sing kasil dieksploitasi sing remediasi proaktif lan diprioritasake kanthi apik bakal nangkep lan ndandani adoh sadurunge bisa dieksploitasi.

## Anti-pola lan jebakan

- **Nglacak mung cacah kerentanan mentah:** nyampur masalah sepele lan kritis lan menehi rasa stabilitas utawa krisis palsu ora preduli risiko sejati.
- **Klasifikasi keparahan internal murni lan ora standar:** cenderung drift longgar lan ora konsisten ing antarane tim.
- **Ngukum pengungkapan kerentanan, internal utawa njaba:** ndorong risiko nyata menyang jero lemah tinimbang menyang proses remediasi sing diatur.
- **Utang keamanan tanpa backlog sing katon lan kaukur:** kalah ing saingan prioritas marang karya fitur kanthi standar.
- **Ngprioritasake miturut skor keparahan nominal piyambak, ora nggatekake konteks paparan lan kemampuan dieksploitasi:** nyasarake kapasitas remediasi winates.
- **Nafsirake cacah laporan kerentanan sing mundhak minangka bukti kualitas mudhun tanpa mriksa apa pelaporan dhewe saya apik:** conto spesifik jebakan variabel-confounding topik 1.6.

## Model kematangan

- **Tingkat 1, Miwiti:** Kerentanan dilacak, yen ana, minangka cacah mentah tanpa pembobotan keparahan, tanpa pelacakan wektu-remediasi, lan budaya pengungkapan sing ngukum.
- **Tingkat 2, Ngembangake:** Sawetara klasifikasi keparahan ana, nanging standar ora konsisten lan wektu remediasi ora dilacak marang target eksplisit.
- **Tingkat 3, Standarisasi:** Penilaian keparahan standar lan dilabuhake ing njaba lan target wektu-remediasi eksplisit miturut keparahan ditrapake kanthi konsisten, kanthi budaya pengungkapan sing tenan non-hukuman.
- **Tingkat 4, Ngatur:** Utang keamanan dilacak ing backlog sing katon lan kaukur kanthi kapasitas remediasi sing dilindhungi; prioritas ngetung konteks paparan lan kemampuan dieksploitasi, ora mung keparahan.
- **Tingkat 5, Orkestrasi:** Organisasi bisa nuduhake pangurangan spesifik lan kaukur ing wektu remediasi kritis lan bisa nuduhake budaya pengungkapan lestari lan dipercaya sing ngasilake data kerentanan sing jujur lan lengkap.

## Gagasan kanggo dirembug

1. Pira rata-rata wektu-kanggo-remediasi kita saiki kanggo kerentanan kritis, lan apa nyukupi target eksplisit?
2. Apa insinyur sing ngenalake kerentanan bakal rumangsa aman nglaporake dhewe?
3. Apa kita duwe backlog utang keamanan sing katon lan kaukur kanggo risiko ditampa sing dikenal?
4. Apa prioritas remediasi kita ngetung paparan sejati, utawa mung keparahan nominal?
5. Apa klasifikasi keparahan tau ngambang mudhun ing wektu tanpa pembenaran cetha?

## Poin utama

- Lacaken **wektu-kanggo-remediasi miturut keparahan**, dudu cacah kerentanan mentah, minangka metrik kesehatan keamanan utama.
- Gunakna **penilaian keparahan njaba lan standar** (kayata CVSS) minangka dhasar konsisten sing tahan risiko drift longgar sing diundang pertimbangan internal murni.
- Bangun budaya pengungkapan sing tenan **non-hukuman**; ngukum pelaporan ndorong risiko nyata menyang jero lemah.
- Perlakokna **utang keamanan minangka kategori utang teknis** (topik 4.5), saingan kanthi adil kanggo kapasitas remediasi sing dilindhungi.
- Bobotana prioritas miturut **paparan lan kemampuan dieksploitasi sejati**, ora mung skor keparahan.

## Referensi lan bacaan luwih lengkap

- Spesifikasi Common Vulnerability Scoring System (CVSS) saka FIRST.org: kerangka penilaian keparahan standar sing dirujuk sajrone topik iki.
- Sumber daya OWASP Foundation babagan manajemen kerentanan lan praktik siklus urip pangembangan piranti lunak aman.
- *Site Reliability Engineering: How Google Runs Production Systems*, dening Betsy Beyer, Chris Jones, Jennifer Petoff, lan Niall Richard Murphy, eds. (prinsip budaya tanpa nyalahake sing ditrapake topik iki marang pengungkapan keamanan).
- NIST Special Publication 800-40, *Guide to Enterprise Patch Management Planning*: pituduh otoritatif babagan praktik remediasi kerentanan.

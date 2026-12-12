# 7.3 Risiko inflasi metrik lan pengenceran kualitas

## Ringkesan lan motivasi

Topik iki nyebut, kanthi langsung lan spesifik, rong mode gagal sing diperingatake topik 7.1 kudu dijaga kabeh kerangka buku iki nalika pangembangan sing dibantu AI dadi praktik standar: **inflasi metrik**, angka sing mundhak tanpa nilai nyata sing cocog, lan **pengenceran kualitas**, erosi bertahap ing kualitas kode sing luwih cepet tinimbang kemampuan industri saiki kanggo ndeteksi liwat praktik review lan tes sing wis ana. Iki dudu kategori risiko anyar sing durung dijenengake buku iki, inflasi metrik iku hukum Goodhart topik 1.2 lan gaming substitusi topik 1.2 sing ditrapake ing skala, lan pengenceran kualitas iku celah cakupan-efektivitas topik 4.2 lan kuwatir cacat sing lolos topik 5.1, loro-lorone dikuwatake. Sing anyar yaiku kacepetan lan skala ing ngendi AI generatif bisa ngasilake loro mode gagal bebarengan, luwih cepet tinimbang pager pengaman umume organisasi sing wis ana dirancang kanggo nangkep.

Mekanisme spesifik sing dipeduleni topik iki alus: kode sing diasilake AI kerep banget katon bener. Ngetutake idiom sing akrab, nggunakake jeneng variabel sing masuk akal, lan lolos pembacaan dhangkal kanthi luwih andal tinimbang kode sing ditulis manungsa sing sembrono sejatine, persis amarga dilatih ing korpus kode sing amba sing katon bener. Iki ndadekake cacat sing diasilake AI luwih angel dicekel reviewer manungsa liwat jinis review pencocokan-pola, apa-iki-katon-bener sing nangkep akeh bug sing dienalake manungsa, amarga versi sing diasilake AI dioptimalake khusus, ing pangerten statistik, kanggo katon bener apa nyatane bener utawa ora.

Kanggo tim gedhe, risiko topik iki nambah karo skala kanthi cara sing kudu ngganggu organisasi enterprise lan pamarentah khusus: inflasi metrik ing puluhan tim bebarengan bisa ngasilake sinyal palsu saindhenging organisasi babagan produktivitas sing saya apik sing butuh wektu lan analisis signifikan kanggo diurai, persis kaya conto teknologi finansial topik 7.1. Pengenceran kualitas sing ngluwihi kemampuan deteksi malah luwih serius ing konteks sing diatur, kritis keselamatan, utawa kapercayan publik, ing ngendi biaya cacat sing ora kedeteksi tekan produksi nggawa akibat ngluwihi kuwatir rekayasa langsung.

## Prinsip utama

- **Inflasi metrik lan pengenceran kualitas iku versi sing dikuwatake saka risiko sing wis dijenengake buku iki**, dudu kategori anyar kabeh; pager pengaman sing wis ana isih ditrapake, nanging kudu kerja luwih abot.
- **Kualitas "katon bener" saka kode sing diasilake AI ndadekake luwih angel khusus kanggo review pencocokan-pola manungsa nangkep cacat alus.** Iki risiko sing beda saka kesalahan manungsa biasa.
- **Kacepetan pergeseran iki bisa ngluwihi kemampuan organisasi nyesuekake pager pengamane**, nggawe jendela paparan sejati lan winates wektu.
- **Metrik kualitas sing wis ana (Bagian 4) isih berharga nanging bisa butuh kalibrasi ulang**, dudu panggantos, ing cahya profil risiko anyar iki.
- **Kemampuan deteksi dhewe butuh investasi sing sengaja**, amarga praktik review lan tes sing dibahas buku iki dirancang sadurunge risiko spesifik iki ana ing skala iki.

## Rekomendasi

### Kalibrasi ulang ambang change failure rate lan cacat sing lolos kanggo karya abot-AI

Ing ngendi tim utawa area kode wis ngadopsi bantuan AI kanthi abot, trapna pelacakan kabobot-keparahan topik 2.10 lan topik 5.1 kanthi sensitivitas sing ditingkatake, paling ora nganti organisasimu wis mbangun bukti cukup (topik 7.2) kanggo ngerti apa hubungan historis antarane metrik iki lan risiko sejati isih tetep ora owah khusus kanggo karya sing dibantu AI. Perlakokna kalibrasi ulang iki minangka postur sauntara lan ngumpulake-bukti, dudu asumsi permanen lan ora ditliti ing arah apa wae.

### Investasia khusus ing kemampuan deteksi sing nolak masalah "katon bener"

Code review tradisional, sing gumantung abot marang pengenalan pola reviewer kanggo apa sing katon bener, khusus dilemahake marang kode sing diasilake AI sing katon masuk akal nanging salah kanthi alus. Nandur modal luwih akeh sing cocog ing metode deteksi sing ora gumantung marang pencocokan-pola visual: [tes mutasi](https://en.wikipedia.org/wiki/Mutation_testing) (topik 4.2), sing nguji prilaku sejati tinimbang tampilan, lan tes adhedhasar-properti utawa adhedhasar-invarian, sing verifikasi kebeneran logis tinimbang kemasukakalan permukaan, loro-lorone dadi luwih berharga sacara ora proporsional khusus amarga pergeseran iki.

### Waspadai inflasi metrik ing saindhenging pipeline pangiriman, ora mung ing titik generasi kode

Inflasi metrik saka pangembangan sing dibantu AI ora diwatesi ing tahap coding; bisa nyebar liwat kabeh rantai cycle-time (topik 2.6): volume pull request sing diasilake AI sing luwih gedhe bisa nggedhekake metrik throughput pull request (topik 2.9) sanajan sinyal migunani sing metrik kuwi asline dirancang kanggo nangkep, throughput tim sejati, tetep rata utawa malah mudhun sawise beban review lan biaya koreksi diitung kanthi bener. Audit set metrikmu kabeh kanggo pola panyebaran iki, ora mung metrik sing paling cetha lan langsung gegandhengan karo AI.

### Bangun rencana kalibrasi ulang sing eksplisit lan winates wektu tinimbang postur curiga permanen

Pengawasan sing ditingkatake sing disaranake topik iki cocog sajrone periode adopsi lan ketidakpastian aktif, nanging ora kudu dadi pajak permanen lan ora ditliti marang karya sing dibantu AI tanpa wates. Nalika organisasimu mbangun bukti nyata liwat disiplin pangukuran topik 7.2, revisi ambang lan pager pengaman adhedhasar apa sing sejatine ditunjukake bukti kuwi, ngencengi luwih lanjut ing ngendi risiko dikonfirmasi, nglonggarake ing ngendi ora, tinimbang salah siji ora nggatekake risiko babar pisan utawa nganggep saben potongan kode sing dibantu AI kanthi curiga permanen lan ora dibedakake ora preduli bukti sing nglumpuk.

### Komunikasekna risiko iki kanthi transparan tinimbang nganggep minangka alesan kanggo nolak adopsi AI

Bingkaikna pituduh topik iki minangka manajemen risiko kanggo kapabilitas anyar sing tenan berharga, dudu minangka argumen nglawan pangembangan sing dibantu AI umume. Organisasi sing ngomongake risiko spesifik lan dijenengake iki kanthi cetha lan mbangun pager pengaman proporsional marang, persis kaya sing disaranake buku iki kanggo saben metrik lan teknik liyane sing dibahas, ngadopsi bantuan AI kanthi luwih aman lan luwih lestari tinimbang sing salah siji ora nggatekake risiko utawa nganggepe minangka alesan kanggo nolak kabeh piranti sing tenan migunani.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Ora ana kalibrasi ulang, nganggep karya sing dibantu AI padha karo kode sing ditulis manungsa | Prasaja, ora ana owah-owahan proses | Kelewatan profil risiko sing luwih dhuwur sing disaranake bukti |
| Pengawasan ditingkatake blanket lan permanen kanggo kabeh kode sing dibantu AI | Nggedhekake pangurangan risiko jangka cendhak | Pajak ora lestari marang kapabilitas sing tenan berharga; ora nggatekake bukti sing nglumpuk |
| Kalibrasi ulang winates wektu lan didorong bukti | Nyeimbangake manajemen risiko karo adopsi lestari | Mbutuhake disiplin pangukuran terus-terusan (topik 7.2) kanggo ngerti kapan nglonggarake pengawasan |
| Investasi ing metode deteksi sing nolak cacat "katon bener" | Ngatasi risiko anyar spesifik kanthi langsung lan langgeng | Mbutuhake investasi ngarep ing infrastruktur tes mutasi lan adhedhasar-properti |

Ketegangan utama yaiku **ati-ati versus kacepetan adopsi**. Ati-ati sing kakehan lan permanen mbuwang akeh nilai sejati pangembangan sing dibantu AI; ati-ati sing ora cukup ngrisiko inflasi metrik lan pengenceran kualitas sing dijenengake topik iki, bisa uga ing skala signifikan sadurunge deteksi. Selesekna ketegangan kuwi liwat pendekatan winates wektu lan didorong bukti sing disaranake topik iki: pengawasan sing ditingkatake saiki, dikalibrasi mudhun utawa munggah nalika bukti nyata saka disiplin pangukuran topik 7.2 nglumpuk, tinimbang salah siji kebijakan blanket permanen utawa asumsi sing ora ditliti yen ora ana sing owah.

## Pitakon kanggo dirembug karo tim

1. **Apa kita wis ngalibrasi ulang ambang change failure rate utawa cacat sing lolos kanggo karya abot-AI, utawa kita nrapake ambang jaman-sadurunge-AI tanpa owah?** Yen ora owah, rembugen apa iki nggambarake keputusan sing sengaja lan adhedhasar bukti utawa mung ora ana perhatian marang pitakon kuwi.

2. **Apa kita duwe metode deteksi, kaya tes mutasi, sing ora gumantung marang pencocokan-pola visual reviewer, utawa proses review kita gumantung kabeh marang mripat manungsa sing ngira apa kode "katon bener"?** Iki kerentanan spesifik sing diidentifikasi topik iki; nilai kapabilitas deteksi saiki marang iki kanthi jujur.

3. **Apa inflasi metrik wis nyebar ngluwihi tahap coding menyang metrik pull request utawa deployment kita, lan apa kita saiki bakal weruh yen wis?** Telusuri rantai cycle-time lengkapmu goleki pola panyebaran iki, ora mung titik asal sing paling cetha.

4. **Apa pengawasan sing ditingkatake saiki marang kode sing dibantu AI, yen ana, adhedhasar bukti sing nglumpuk, utawa standar sing ora ditliti lan tanpa wates sing ora tau dipikirake maneh?** Rembugen bukti apa sing kudu nglumpuk sadurunge sampeyan bakal nimbang nglonggarake utawa ngencengi luwih lanjut pager pengaman saiki.

5. **Kepriye kita ngomongake risiko topik iki kanthi internal: minangka alesan kanggo ati-ati lan pager pengaman proporsional, utawa minangka argumen implisit nglawan adopsi AI umume?** Jujura babagan kepriye rembugan iki sejatine ditampa tim, amarga pesen sing ditampa minangka penolakan blanket arang ngasilake tanggapan proporsional lan adhedhasar bukti sing disaranake topik iki.

6. **Kaya apa yen organisasi kita nemokake, mung sawise skala signifikan, yen inflasi metrik lan pengenceran kualitas wis kedadeyan bebarengan lan ora kedeteksi?** Skenario konkret lan rada ora kepenak iki pantes dijenengake kanthi eksplisit minangka kegagalan spesifik sing dibangun pager pengaman topik iki kanggo nyegah.

## Pandhangan miturut sektor

**Startup.** Adopsi cepet kanthi kapasitas review winates ndadekake risiko topik iki utamane akut kanggo tim cilik; masalah deteksi "katon bener" luwih angel dicekel karo reviewer sing luwih sithik lan kurang khusus. Investasia awal ing paling ora tes mutasi entheng ing jalur kode sampeyan sing paling kritis, sanajan cakupan komprehensif durung bisa.

**Usaha cilik.** Proses kalibrasi ulang resmi mbokmenawa ora perlu ing skala iki, nanging kesadaran prasaja lan eksplisit yen kode sing diasilake AI pantes pembacaan sing rada luwih skeptis tinimbang biasane, khusus amarga cenderung katon bener kanthi luwih yakin tinimbang sejatine, ora regane apa-apa lan langsung ngatasi kuwatir inti topik iki.

**Perusahaan gedhe.** Inflasi metrik lan pengenceran kualitas loro-lorone nambah kanthi signifikan ing skala, amarga sinyal palsu utawa masalah kualitas sing ora kedeteksi ing puluhan tim bebarengan luwih gedhe akibate lan luwih angel diurai tinimbang masalah sing padha ing siji tim. Investasia kanthi sengaja ing upgrade kapabilitas deteksi saindhenging organisasi (infrastruktur tes mutasi, adopsi tes adhedhasar-properti) lan ing disiplin kalibrasi ulang winates wektu sing disaranake topik iki, dilacak kanthi pusat.

**Pamarentah.** Akibat pengenceran kualitas sing ora kedeteksi utamane serius ing konteks sing diatur, kritis keselamatan, utawa kapercayan publik sing umum ing sistem pamarentah. Trapna pengawasan sing ditingkatake lan didorong bukti khusus marang owah-owahan sing dibantu AI ing jalur kode akibat dhuwur (logika pembobotan paparan-lan-kemampuan-dieksploitasi topik 6.4 ditrapake padha ing kene), lan siyap nuduhake, marang auditor utawa badan pengawas, persis kapabilitas deteksi apa sing ana marang risiko spesifik iki.

## Conto

**Perusahaan gedhe.** Tim rekayasa pangolahan klaim perusahaan asuransi ngadopsi bantuan coding AI kanthi amba lan, nem sasi sabanjure, weruh kenaikan bertahap nanging kaukur ing cacat sing lolos khusus ing logika kondisional kompleks, jinis kode ing ngendi panangan kasus pinggir sing salah kanthi alus iku paling gampang diasilake piranti AI kanthi masuk akal lan paling angel dicekel reviewer liwat inspeksi piyambak. Investigasi ngonfirmasi pola "katon bener" sing diterangake topik iki: kode cacat tansah nggunakake pola idiomatik lan katon akrab sing lolos review tanpa micu pengawasan sing bisa ditampa potongan kode sing jelas ora biasa utawa kikuk sing ditulis manungsa. Tanggapan tim nargetake tes mutasi khusus ing logika kondisional kompleks saindhenging perusahaan, metode deteksi sing nolak masalah kemasukakalan-permukaan, lan ngukur pangurangan signifikan ing kategori cacat spesifik iki sajrone rong kuartal.

**Pamarentah.** Otoritas pajak sing nyoba pangembangan sing dibantu AI kanggo subset karya pangreksan mesin itungane mbangun disiplin kalibrasi ulang winates wektu sing disaranake topik iki saka wiwitan, netepake periode ngumpulake-bukti eksplisit nem sasi kanthi syarat review sing ditingkatake kanggo owah-owahan sing dibantu AI marang logika itungan khusus. Bukti sing dikumpulake nuduhake ora ana bedane sing bermakna sacara statistik ing laju cacat kanggo owah-owahan sempit lan cakupan apik, nanging ngonfirmasi risiko sing luwih dhuwur kanggo owah-owahan sing luwih amba lan luwih signifikan sacara arsitektur sing dibantu AI. Kebijakan lembaga sing diasilake nglonggarake pengawasan sing ditingkatake kanggo kategori owah-owahan sempit nalika njaga lan malah nguwatake kanggo owah-owahan sing signifikan sacara arsitektur, asil proporsional lan adhedhasar bukti sing ora bakal diasilake ekstrem "ora ana kalibrasi ulang" utawa "pengawasan permanen blanket."

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka njaga inflasi metrik lan pengenceran kualitas kanthi sengaja yaiku ngindhari persis skenario sing dituduhake conto perusahaan asuransi ing ndhuwur: masalah kualitas sing ora kedeteksi lan nambah bertahap sing regane luwih akeh banget kanggo ditemokake lan diremediasi sawise kedadeyan tinimbang investasi deteksi, infrastruktur tes mutasi sing ditargetake khusus marang kode paling beresiko, bakal regane kanthi proaktif.

Total biaya kepemilikan kalebu investasi kapabilitas-deteksi sing disaranake topik iki lan disiplin terus-terusan kalibrasi ulang adhedhasar bukti tinimbang salah siji ekstrem, curiga permanen utawa ora ana perhatian permanen. Biaya kuwi moderat lan winates wektu relatif marang risiko masalah kualitas sing signifikan lan diskala ora kedeteksi khusus amarga direkayasa, miturut sifat kepriye piranti iki ngasilake kode, kanggo katon bener marang proses review sing wis ana ing organisasi.

## Anti-pola lan jebakan

- **Nrapake ambang lan metode deteksi jaman-sadurunge-AI tanpa owah:** kelewatan profil risiko sing luwih dhuwur lan disaranake bukti.
- **Ngandelake kanthi lengkap marang review pencocokan-pola manungsa kanggo kode sing diasilake AI:** khusus rentan marang masalah "katon bener" sing diidentifikasi topik iki.
- **Kelewatan panyebaran inflasi metrik ngluwihi titik generasi kode:** sinyal palsu bisa nyebar liwat kabeh pipeline pangiriman tanpa kedeteksi.
- **Pengawasan blanket permanen lan ora ditliti tanpa kalibrasi ulang adhedhasar bukti:** mbuwang akeh nilai sejati pangembangan sing dibantu AI kanthi ora lestari.
- **Ngomongake risiko topik iki minangka penolakan blanket marang adopsi AI tinimbang manajemen risiko proporsional:** ngrusak keamanan lan adopsi.
- **Ora ana investasi kapabilitas-deteksi sing ditargetake khusus marang profil risiko anyar iki:** ninggalake organisasi gumantung marang metode review sing wis dituduhake topik iki dilemahake khusus marang.

## Model kematangan

- **Tingkat 1, Miwiti:** Ora ana kesadaran babagan risiko inflasi metrik utawa pengenceran kualitas khusus kanggo pangembangan sing dibantu AI; pager pengaman lan metode deteksi sing wis ana ditrapake tanpa owah.
- **Tingkat 2, Ngembangake:** Sawetara kesadaran ana, nanging kalibrasi ulang iku ad hoc lan investasi kapabilitas-deteksi khusus kanggo risiko iki durung digawe.
- **Tingkat 3, Standarisasi:** Ambang sing dikalibrasi ulang lan metode deteksi sing nolak masalah "katon bener" (tes mutasi lan adhedhasar-properti) ditrapake kanthi konsisten marang karya sing dibantu AI.
- **Tingkat 4, Ngatur:** Disiplin kalibrasi ulang winates wektu lan didorong bukti kanthi aktif nyetel pengawasan adhedhasar data sing nglumpuk, lan panyebaran inflasi metrik dipantau kanthi aktif ing saindhenging pipeline.
- **Tingkat 5, Orkestrasi:** Organisasi duwe postur manajemen risiko sing dewasa, proporsional, lan terus berkembang marang pangembangan sing dibantu AI, dikomunikasekake kanthi transparan, sing ora mbuwang nilaine liwat ati-ati sing kakehan lan ora mbukak organisasi marang pengenceran kualitas sing ora kedeteksi.

## Gagasan kanggo dirembug

1. Apa kita wis weruh bukti awal pola cacat "katon bener" ing kode sing dibantu AI dhewe?
2. Metode deteksi apa sing paling langsung ngatasi risiko spesifik topik iki kanggo kita?
3. Apa inflasi metrik saka bantuan AI wis nyebar menyang metrik pipeline hilir kita?
4. Apa pengawasan kita saiki marang kode sing dibantu AI adhedhasar bukti utawa standar sing ora ditliti?
5. Kepriye pituduh topik iki sejatine ditampa tim kita: minangka manajemen risiko utawa minangka penolakan marang adopsi AI?

## Poin utama

- Inflasi metrik lan pengenceran kualitas iku **versi sing dikuwatake saka risiko sing wis dijenengake buku iki**, mbutuhake pager pengaman sing wis ana kerja luwih abot, dudu kerangka anyar kabeh.
- Kecenderungan kode sing diasilake AI **"katon bener"** khusus nglemahake review manungsa tradisional adhedhasar pencocokan-pola.
- Investasia ing **metode deteksi sing nolak kemasukakalan permukaan**, utamane tes mutasi lan adhedhasar-properti.
- Trapna postur **kalibrasi ulang winates wektu lan didorong bukti**, dudu curiga blanket permanen utawa kapercayan permanen sing ora ditliti.
- **Komunikasekna risiko iki minangka manajemen risiko proporsional**, dudu minangka argumen nglawan adopsi AI, kanggo ndhukung keamanan lan panggunaan lestari.

## Referensi lan bacaan luwih lengkap

- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (disiplin kacepetan-lan-stabilitas sing dipasangake sing ditrapake topik iki marang kategori risiko anyar).
- Jia, Yue, lan Mark Harman, "An Analysis and Survey of the Development of Mutation Testing," *IEEE Transactions on Software Engineering* (2011): metode deteksi sing dipratelakake topik iki dadi luwih berharga sacara ora proporsional.
- Riset GitHub babagan AI pair programming lan produktivitas pangembang (data industri babagan asil lan risiko pangembangan sing dibantu AI).
- *The Tyranny of Metrics*, dening Jerry Z. Muller (fiksasi metrik lan risiko gaming, langsung relevan kanggo kuwatir inflasi metrik sing dijenengake topik iki).

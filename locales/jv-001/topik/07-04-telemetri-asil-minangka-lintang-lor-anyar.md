# 7.4 Telemetri asil minangka lintang lor anyar

## Ringkesan lan motivasi

Topik iki nutup Bagian 7, lan kanthi nyata nutup argumen sing dibangun kabeh buku iki wiwit topik 1.3, kanthi siji klaim langsung: nalika AI generatif ndadekake output mentah murah, **[telemetri](https://en.wikipedia.org/wiki/Telemetry) asil**, pangukuran asil nyata sing terus-terusan lan diinstrumentasi tinimbang aktivitas utawa output, mandheg dadi siji praktik apik ing antarane pirang-pirang lan dadi prinsip pangatur sing kudu dadi dhasar program metrik. Iki dudu gagasan anyar sing dienalake kanggo pisanan ing kene. Iku gagasan sing dienalake topik 1.3 ing bagian pambuka buku iki, saiki dipresentasekake minangka tanggapan sing perlu, tinimbang mung luwih disenengi, marang pergeseran teknologi sing ndadekake saben alternatif luwih mbebayani tinimbang sadurunge.

Logikane langsung. Sadurunge AI generatif, volume output iku proksi sing ora sampurna nanging ora tanpa nilai kanggo upaya lan, longgar, kanggo nilai; tim sing ngirim luwih akeh fitur paling ora wis nindakake luwih akeh karya, sanajan karya kuwi ora tansah bener. AI generatif megat sanajan sambungan longgar kuwi: volume output ora maneh kanthi andal nuduhake upaya, amarga piranti bisa ngasilake ing sawetara detik, lan mesthi ora nuduhake nilai, amarga topik 7.3 nuduhake yen output sing digedhekake bisa ana bareng kualitas sing mudhun. Metrik sing slamet saka pergeseran iki kanthi utuh iku persis sing ditekanake buku iki kanggo dibangun saka topik pambuka: laju cacat sing lolos (topik 5.1), adopsi fitur (topik 5.2), asil pelanggan lan bisnis (topik 5.3), keandalan (Bagian 6), lan kesejahteraan pangembang (Bagian 3). Ora ana siji-sijine sing gumantung marang kepriye kode ing ngisor diprodhuksi; kabeh ngukur apa sing sejatine kedadeyan minangka asil.

Kanggo tim gedhe, argumen topik iki duwe akibat langsung lan praktis kanggo kepriye program metrik kudu dibangun lan dibangun maneh ing mbesuk. Organisasi enterprise sing ngrancang ulang dashboard rekayasa ing cahya adopsi AI kudu mbobot investasi khusus menyang infrastruktur telemetri asil sing diterangake topik iki; organisasi pamarentah, sing ngevaluasi loro-lorone piranti AI lan program teknologi sing luwih amba sing ditanemi, kudu njaga loro-lorone ing standar telemetri-asil padha sing disaranake topik iki minangka dhasar kanggo evaluasi apa wae sing kredibel lan tahan masa depan.

## Prinsip utama

- **Telemetri asil dadi perlu, dudu mung luwih disenengi, sawise output dadi murah.** Iki prinsip pendiri topik 1.3, saiki urgen tinimbang aspirasional.
- **Metrik sing slamet saka pergeseran iki iku sing dibangun buku iki sajrone**: cacat sing lolos, adopsi, asil bisnis, keandalan, lan kesejahteraan.
- **Program metrik sing utamane dibangun ing sakubenge metrik output saiki dadi tanggungan, dudu mung pilihan kurang optimal.** Metrik output bisa digedhekake kanthi murah lan cepet ing skala.
- **Telemetri asil mbutuhake investasi nyata**, instrumentasi, sabar kanggo sinyal sing luwih alon, lan disiplin organisasi kanggo nolak tarikan menyang metrik output sing luwih cepet, luwih murah, nanging saiki ora bisa diandelake.
- **Prinsip iki urip luwih suwe tinimbang piranti AI utawa vendor spesifik apa wae.** Iku tanggapan awet marang pergeseran awet ing apa tegese output, dudu panyesuaian sauntara marang tren sing liwat.

## Rekomendasi

### Audit rasio investasi metrikmu: telemetri asil versus pelacakan output

Itungen kira-kira pira bagean infrastruktur metrikmu saiki, upaya instrumentasi, ruang dashboard, wektu rapat review, sing menyang metrik asil (Bagian 5, Bagian 6, kesejahteraan pangembang saka Bagian 3) versus metrik output lan aktivitas (cacah deployment, volume commit, throughput pull request). Yen pelacakan output ndominasi, rasio kuwi dhewe saiki dadi tanggungan ing cahya argumen topik iki, lan nyeimbangake maneh iku owah-owahan daya ungkit paling dhuwur sing disaranake topik iki.

### Investasia ing infrastruktur telemetri asil kanthi sengaja, minangka investasi rekayasa kelas siji

Pangukuran asil, pelacakan adopsi fitur, korelasi asil bisnis (topik 5.3), instrumentasi keandalan (Bagian 6), mbutuhake investasi rekayasa sing nyata lan terus-terusan sing asring kurang diwenehi sumber daya sacara historis dibandhingake metrik output sing relatif murah lan gampang sing ndominasi akeh dashboard saiki. Perlakokna investasi infrastruktur iki kanthi keseriusan padha sing ditrapake buku iki marang kapabilitas rekayasa signifikan liyane, dudu kuwatir sekunder ing mburi investasi piranti AI dhewe.

### Tampa lan komunikasekna yen telemetri asil luwih alon, lan bangun sabar kanggo iku menyang pangarep-arep organisasimu

Metrik asil iku, meh miturut sifate, luwih telat lan luwih rame tinimbang metrik output (pembedaan leading-versus-lagging topik 1.3, ati-ati statistik topik 1.6). Organisasi sing wis biasa karo umpan balik cepet lan nyenengake saka ndeleng angka output mundhak kudu mbangun sabar sejati kanggo sinyal sing luwih alon lan luwih jujur sing diwenehake telemetri asil, lan pimpinan kudu aktif ngomongake lan nuduhake sabar kuwi tinimbang kanthi refleks ngrangkul alternatif sing luwih cepet, saiki ora bisa diandelake, ing sangisore tekanan kanggo nuduhake asil cepet.

### Gunakna pergeseran iki minangka kesempatan kanggo mensiunake metrik output sing tenan kadaluwarsa, dudu mung nambah metrik asil ing sisih

Ngetutake disiplin topik 1.1 babagan mensiunake metrik sing ora maneh pantes panggonane, gunakna wektu iki minangka kesempatan sengaja kanggo nyingkirake metrik output lan aktivitas sing khusus didevaluasi pergeseran iki, tinimbang mung nambah metrik asil ing ndhuwur dashboard sing wis ana lan ora owah. Dashboard sing njaga saben metrik output lawas nalika nambahake metrik asil anyar dadi kembung tinimbang tenan apik.

### Perlakokna investasi telemetri asil minangka awet, ora gumantung marang piranti AI utawa hubungan vendor spesifik

Bangun infrastruktur telemetri-asil minangka kapabilitas organisasi permanen, dudu minangka reaksi spesifik marang piranti AI apa wae sing kebeneran digunakake organisasimu taun iki. Prinsip iki, lan infrastruktur sing dijaluk, bakal urip luwih suwe tinimbang hubungan vendor utawa generasi piranti spesifik apa wae, lan mbangun minangka kapabilitas awet nglindhungi program metrikmu marang pergeseran teknologi sabanjure padha karo sing saiki.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Dashboard sing didominasi metrik output | Umpan balik cepet lan murah; akrab kanggo umume organisasi | Saiki aktif ora bisa diandelake amarga efek AI generatif marang biaya output |
| Dashboard sing didominasi telemetri asil | Tahan marang pergeseran iki; ngukur apa sing tenan penting | Sinyal luwih alon lan luwih rame; mbutuhake investasi instrumentasi nyata |
| Nambah metrik asil ing sisih metrik output sing ora owah | Incremental, kurang ngganggu | Ngasilake dashboard kembung tinimbang perbaikan sejati |
| Nyeimbangake maneh kanthi lengkap lan sengaja menyang telemetri asil | Ngatasi pergeseran kanthi langsung lan lengkap | Mbutuhake owah-owahan organisasi lan investasi paling signifikan |

Ketegangan utama, kanthi nyata, padha karo sing dibukak buku iki ing topik 1.3, saiki dipertajam dadi wujud paling urgen: **umpan balik cepet lan akrab versus sinyal luwih alon lan jujur**. Metrik output tansah luwih gampang lan luwih cepet diprodhuksi; argumen topik iki yaiku AI generatif wis mindhah kompromi kuwi saka mung kurang optimal dadi aktif mbebayani. Selesekna ketegangan kuwi kanthi cara sing disaranake buku iki saka topik pambuka: bobotana kanthi tegas menyang asil, tampa umpan balik sing luwih alon sing teka karo pangukuran nilai sejati, lan perlakokna rasa ora kepenak umpan balik sing luwih alon kuwi minangka biaya jujur saka ngukur perkara nyata tinimbang mung sing nyenengake.

## Pitakon kanggo dirembug karo tim

1. **Pira bagean infrastruktur metrik lan perhatian dashboard kita saiki sing menyang metrik asil versus metrik output lan aktivitas?** Itungen rasio iki kanthi jujur; umume organisasi, ditaksir kanggo pisanan, nemokake luwih abot-output tinimbang sing bakal ditebak.

2. **Investasi infrastruktur telemetri-asil spesifik apa sing wis kita tundha ing sih pelacakan output sing luwih cepet lan luwih murah?** Jenengana conto konkret, instrumentasi adopsi fitur, piranti korelasi asil bisnis, lan rembugen apa sing dibutuhake kanggo sejatine mbangun.

3. **Apa organisasi kita wis mbangun sabar sejati kanggo umpan balik telemetri asil sing luwih alon, utawa tekanan kanggo asil cepet terus narik kita bali menyang metrik output sing luwih cepet nanging saiki ora bisa diandelake?** Jujura babagan pola iki ing pelaporan lan rapat review anyarmu dhewe.

4. **Metrik output utawa aktivitas endi ing dashboard saiki kita sing calon sejati kanggo pensiun, saiki yen argumen topik iki ditrapake marang khusus?** Identifikasi paling ora siji, lan rembugen apa sing kudu ngganti tinimbang mung ninggalake celah.

5. **Yen vendor piranti AI kita utawa generasi asisten coding AI saiki owah kanthi dramatis taun ngarep, apa program metrik kita isih bakal tahan?** Iki nguji apa investasi telemetri-asilmu tenan awet, dibangun minangka kapabilitas permanen, utawa mung reaksi spesifik marang kahanan piranti saiki.

6. **Kaya apa yen organisasi kita kanthi lengkap komitmen marang argumen topik iki, nyeimbangake maneh investasi metrik kanthi tegas menyang asil tinimbang kanthi incremental?** Sketsakna iki kanthi konkret tinimbang ninggalake abstrak; celah antarane kahanan saiki lan visi iki yaiku peta dalan sejati organisasimu kanggo nanggapi pergeseran iki.

## Pandhangan miturut sektor

**Startup.** Mbangun telemetri asil awal, sadurunge metrik output duwe kesempatan dadi kebiasaan organisasi sing mapan jero, tenan luwih gampang tinimbang masang maneh mengko. Perusahaan enom sing ngadopsi bantuan coding AI saka wiwitan duwe kesempatan nyata kanggo mbangun program metrik kanthi asil dhisik tinimbang kudu mbongkar budaya sing didominasi metrik output.

**Usaha cilik.** Fokusna investasi telemetri-asil ing siji metrik asil sing paling langsung nggambarake kaslametan lan pertumbuhan (topik 5.3), tinimbang nyoba instrumentasi komprehensif ing saben kategori asil sing dibahas buku iki. Investasi telemetri-asil moderat lan fokus ngalahake dashboard metrik-output komprehensif sing argumen topik iki saiki khusus nyuda regane.

**Perusahaan gedhe.** Penyeimbangan maneh sing disaranake topik iki iku owah-owahan organisasi sing tenan signifikan ing skala iki, mbokmenawa mbutuhake sponsor eksekutif lan rencana investasi pirang-pirang kuartal. Perlakokna kanthi keseriusan padha karo investasi infrastruktur utama liyane sing dibahas buku iki, lan gunakna conto spesifik lan konkret saka topik 7.1 lan topik 7.3, inflasi metrik lan pengenceran kualitas sing bakal dicekel dashboard sing diseimbangake maneh luwih awal, kanggo mbangun kasus internal kanggo investasi.

**Pamarentah.** Program teknologi pamarentah sing dievaluasi utamane miturut metrik pangiriman lan output (fitur dikirim, tepat wektu) saya akeh rentan marang persis skeptisisme sing diterangake topik 5.3, lan argumen topik iki nggawe kerentanan kuwi luwih landhep nalika adopsi piranti AI nyebar ing industri sing luwih amba sing direkrut lan dibandhingake lembaga pamarentah. Bangun telemetri asil minangka dhasar utama kanggo pelaporan umum lan pembenaran anggaran, nempatake organisasimu ing ngarep, dudu ing mburi, pergeseran iki.

## Conto

**Perusahaan gedhe.** Pimpinan rekayasa perusahaan piranti lunak, dipicu langsung dening kedadeyan meh-nglaporake-metrik-palsu sing diterangake ing conto teknologi finansial topik 7.1, nglakokake audit lengkap rasio investasi metrike lan nemokake meh 70% ruang dashboard lan upaya instrumentasi dikhususake kanggo metrik output lan aktivitas, kanthi investasi moderat lan ora konsisten ing telemetri asil. Sajrone taun sabanjure, perusahaan kanthi sengaja nyeimbangake maneh rasio iki, mensiunake sawetara metrik output sing ditandhai audit topik 7.1 minangka paling kena lan nandur modal kapasitas sing dibebasake ing instrumentasi adopsi fitur lan asil bisnis (topik 5.2, 5.3). Dashboard sing diasilake, dipresentasekake ing rapat dewan taun sabanjure, kanthi eksplisit diakoni dening anggota dewan skeptis sing padha sadurunge minangka dhasar sing luwih bisa dipercaya kanthi bermakna kanggo ngevaluasi investasi rekayasa tinimbang versi abot-output sing diganti.

**Pamarentah.** Lembaga layanan digital nasional, mbangun program metrik rekayasa anyar saka wiwitan khusus amarga dashboard sadurunge sing didominasi metrik output wis narik skeptisisme legislatif sing terus-terusan, kanthi eksplisit ngadopsi prinsip topik iki minangka keputusan desain pendiri: telemetri asil, wektu antri warga, laju penyelesaian layanan, laju cacat sing lolos, bakal dadi dhasar utama kanggo kabeh pelaporan umum, kanthi metrik output lan pangiriman dijaga mung minangka piranti diagnostik internal, ora tau minangka bukti judhul sing dipresentasekake njaba. Desain asil-dhisik iki, dibangun kanthi sengaja ing cahya pergeseran AI generatif sing diterangake bagian iki, menehi pelaporan lembaga daya tahan lan kredibilitas karo panitia pengawase sing ora tau dicapai program sadurunge, sing dibangun ing sakubenge asumsi metrik-output generasi sadurunge.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka komitmen kanthi tegas marang telemetri asil yaiku program metrik sing tetep dipercaya lan kredibel liwat pergeseran teknologi saiki lan apa wae sing teka sawise, tinimbang sing mbutuhake overhaul signifikan liyane nalika output dadi murah liwat owah-owahan teknologi ing mbesuk. Conto perusahaan piranti lunak ing ndhuwur nuduhake iki kanthi konkret: dashboard sing diseimbangake maneh langsung mulihake kredibilitas sing versi abot-output sadurunge wis ditaruh ing risiko nyata.

Total biaya kepemilikan yaiku investasi infrastruktur telemetri-asil sing disaranake topik iki, karya pirang-pirang kuartal sing tenan signifikan kanggo organisasi gedhe, ditimbang marang risiko jangka dawa lan awet saka program metrik sing dadi saya kurang dipercaya nalika output terus dadi luwih murah. Iki dudu biaya sing dijaluk buku iki supaya sampeyan tampa kanthi entheng; iku akibat langsung lan perlu saka njupuk argumen pendiri topik 1.3 kanthi serius kaya sing dijaluk bagian pungkasan buku iki.

## Anti-pola lan jebakan

- **Nganggep pergeseran iki mung mbutuhake panyesuaian incremental tinimbang penyeimbangan maneh sejati:** nyuda skala owah-owahan sing dienalake AI generatif marang apa tegese metrik output.
- **Nambah metrik asil ing sisih set metrik output sing ora owah lan isih dominan:** ngasilake dashboard kembung tinimbang penyeimbangan maneh sejati sing dipratelakake topik iki.
- **Mbangun investasi telemetri-asil minangka reaksi marang piranti AI spesifik saiki tinimbang minangka kapabilitas awet:** ninggalake organisasi kapapar pergeseran teknologi sabanjure kanthi cara sing padha.
- **Gagal mbangun sabar organisasi kanggo umpan balik telemetri asil sing luwih alon:** ngrisiko bali menyang metrik output sing luwih cepet, nanging saiki ora bisa diandelake, ing sangisore tekanan kanggo asil cepet.
- **Mensiunake metrik output tanpa panggantos telemetri-asil sejati:** ninggalake celah pangukuran tinimbang perbaikan sejati.
- **Nampilake pergeseran iki marang pemangku kepentingan minangka mung tanggapan marang piranti AI tinimbang minangka pemenuhan prinsip pendiri buku iki:** nyuda awet lan umume argumen.

## Model kematangan

- **Tingkat 1, Miwiti:** Dashboard tetep didominasi metrik-output, tanpa tanggapan sengaja marang pergeseran sing diterangake bagian iki.
- **Tingkat 2, Ngembangake:** Sawetara metrik asil wis ditambah, nanging rasio investasi sakabehe tetep abot-output lan ora ana metrik sing sengaja dipensiunake.
- **Tingkat 3, Standarisasi:** Audit lan penyeimbangan maneh sing sengaja menyang telemetri asil wis dilakokake, kanthi metrik output sing tenan kadaluwarsa dipensiunake, saindhenging organisasi.
- **Tingkat 4, Ngatur:** Infrastruktur telemetri-asil dianggep minangka investasi rekayasa kelas siji lan terus-terusan, lan sabar organisasi kanggo umpan balik sing luwih alon dibudidayakake lan dilindhungi kanthi aktif.
- **Tingkat 5, Orkestrasi:** Program metrik organisasi dipimpin telemetri-asil minangka prinsip desain awet lan permanen, kabukten tahan liwat pergeseran teknologi saiki lan kanthi eksplisit dibangun kanggo tetep tahan liwat apa wae sing teka sabanjure.

## Gagasan kanggo dirembug

1. Pira rasio saiki sejatine antarane investasi metrik-asil lan metrik-output kita?
2. Metrik output siji endi sing kudu kita pensiunake kuartal iki, lan metrik asil apa sing kudu ngganti?
3. Ing ngendi ora sabar organisasi bubar narik kita bali menyang metrik output sing luwih cepet nanging kurang dipercaya?
4. Apa investasi telemetri-asil kita awet, utawa ditalekake khusus karo kahanan piranti AI saiki?
5. Apa sing dibutuhake kanggo kanthi lengkap komitmen marang argumen topik iki, tinimbang nyesuekake kanthi incremental?

## Poin utama

- Telemetri asil dadi **perlu, dudu mung luwih disenengi**, sawise AI generatif ndadekake output murah; iki prinsip pendiri topik 1.3, saiki urgen.
- Metrik sing **slamet saka pergeseran iki** iku sing dibangun buku iki sajrone: cacat sing lolos, adopsi, asil bisnis, keandalan, lan kesejahteraan.
- **Audit lan seimbangna maneh rasio investasi metrikmu** kanthi sengaja, mensiunake metrik output sing tenan kadaluwarsa tinimbang mung nambah metrik asil ing sisih.
- Bangun **sabar organisasi kanggo umpan balik telemetri asil sing luwih alon**, lan tolak tarikan bali menyang metrik output sing luwih cepet nanging saiki ora bisa diandelake ing sangisore tekanan.
- Bangun investasi iki minangka **kapabilitas awet**, ora gumantung marang piranti AI utawa vendor spesifik, nglindhungi program metrikmu marang pergeseran teknologi ing mbesuk uga saiki.

## Referensi lan bacaan luwih lengkap

- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (dhasar pangukuran adhedhasar asil sing dibangun kabeh buku iki, lan topik panutup Bagian 7 iki).
- *Lean Analytics*, dening Alistair Croll lan Benjamin Yoskovitz (pembedaan metrik bisa-ditindakake-versus-vanity sing nyebar argumen topik iki menyang jaman AI).
- *The Innovator's Dilemma*, dening Clayton M. Christensen (pola umum metrik lan praktik sing wis mapan dadi tanggungan ing sangisore pergeseran teknologi disruptif).
- *Measure What Matters*, dening John Doerr (penetapan tujuan berorientasi asil minangka prinsip pangatur kanggo program metrik, model sing argumen topik iki nyatakake saiki kudu dadi standar, dudu pengecualian).

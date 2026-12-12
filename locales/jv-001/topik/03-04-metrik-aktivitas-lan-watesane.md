# 3.4 Metrik aktivitas lan watesane

## Ringkesan lan motivasi

**Aktivitas**, huruf A ing SPACE (topik 3.1), ngitung volume karya rekayasa sing bisa diamati saka telemetri sistem: commit, pull request sing dibukak, baris kode sing diowahi, komentar code review sing ditinggalake. Iki dimensi SPACE sing paling gampang diukur, amarga saben acara iki wis dicathet kanthi otomatis dening piranti sing dienggo tim rekayasa saben dina, lan gampange pangukuran kuwi persis sing ndadekake dimensi iki paling mbebayani yen diwenehi bobot kakehan. Aktivitas iku sinyal nyata lan sah yen dienggo kanthi ati-ati. Dienggo minangka proksi produktivitas mandhiri, iku kulawarga metrik sing paling akeh diakali lan paling nyasarake ing sak sejarah pangukuran [rekayasa piranti lunak](https://en.wikipedia.org/wiki/Software_engineering).

Masalah inti yaiku aktivitas ngukur obahan, dudu nilai. Cacah commit ora mbedakake antarane commit sing ngrampungake masalah angel kanthi elegan lan commit sing mecah siji owah-owahan bermakna dadi lima supaya katon luwih produktif (pangakalan substitusi topik 1.2, ditrapake langsung ing kulawarga metrik iki). Baris kode sing diowahi ngganjar kepanjangan tinimbang katrampilan sing luwih berharga yaiku mbusak kode sing ora perlu. Insinyur sing nglampahi sedina muput mikir jero tanpa gangguan sadurunge nulis sepuluh baris sing elegan lan diuji apik katon kurang "aktif" miturut metrik iki tinimbang sing commit owah-owahan cethek tanpa review saben rong puluh menit, sanajan sing pisanan asring banget ngasilake nilai nyata luwih akeh.

Kanggo tim gedhe, godaan nggunakake metrik aktivitas kanggo evaluasi individu iku terus-terusan lan didokumentasi apik, amarga aktivitas gampang diatribusikake marang wong tartamtu lan gampang diitung kanthi otomatis, beda karo sinyal sing luwih angel lan luwih jujur ing dimensi SPACE liyane. Topik iki ana khusus kanggo ngarani godaan kuwi lan menehi tim basa lan bukti kanggo nolak, amarga sanalika organisasi miwiti meringkat insinyur individu miturut cacah commit utawa baris kode, karusakan marang kolaborasi, kualitas kode, lan semangat wis didokumentasi apik lan angel dibalekake.

## Prinsip utama

- **Aktivitas ngukur obahan, dudu nilai.** Iku sinyal kontekstual sing sah, ora tau proksi produktivitas mandhiri.
- **Iki kulawarga metrik sing paling akeh disalahgunakake sacara historis ing pangukuran rekayasa piranti lunak.** Anggepen sejarah kuwi minangka peringatan, dudu kebetulan.
- **Peringkat aktivitas individu meh tansah ngrusak.** Ngrusak kolaborasi, ngganjar kesibukan sing katon, lan ngundang pangakalan meh langsung.
- **Data aktivitas paling migunani kanthi agregat, minangka konteks kanggo dimensi liyane,** dudu minangka sinyal mandhiri babagan siji wong utawa tim.
- **Karya jero lan berharga asring katon sepi ing dashboard aktivitas.** Kulawarga metrik iki bias sacara struktural marang persis jinis pamikiran sing ngasilake asil rekayasa paling apik.

## Rekomendasi

### Aja tau meringkat utawa ngevaluasi individu miturut cacah aktivitas mentah

Iki aturan paling angel lan paling penting ing topik iki. Cacah commit, baris kode, lan cacah pull request ora kena katon ing review kinerja individu, peringkat komparatif, utawa konteks apa wae ing ngendi kompensasi, kedudukan, utawa reputasi insinyur gumantung marang angka kuwi. Iki langsung nuruti prinsip paparan-insentif topik 1.2: sanalika aktivitas dadi metrik individu sing diinsentifake, pangakalan teka meh langsung, lan prilaku sing diasilake, ngisi commit, mecah owah-owahan sepele, ngindhari karya jero lan ora glamor sing ngasilake sithik acara sing katon, aktif ngrusak organisasi.

### Gunakna data aktivitas kanthi agregat, minangka konteks, dudu putusan

Data aktivitas dadi tenan migunani yen diagregasi ing tingkat tim lan diwaca bareng dimensi SPACE liyane: penurunan tajem ing aktivitas commit tingkat tim sing ketepakan karo kenaikan kepuasan bisa nuduhake tim pungkasane duwe ruang napas kanggo mikir jero lan nyicil utang teknis, pola positif, dudu negatif. Dibaca piyambak, penurunan sing padha katon nggegirisi. Konteks saka dimensi liyane iku sing ndadekake data aktivitas bisa ditafsirake tinimbang nyasarake.

### Pilihen sinyal aktivitas sing cedhak kualitas tinimbang volume mentah

Ing ngendi data aktivitas migunani babar pisan, pilihen sinyal sing disetel kanggo kualitas tinimbang cacah mentah: ukuran pull request relatif marang ambane review (topik 2.9), utawa rasio kode anyar marang kode sing dibuwang, sing bisa mbukak apa tim nglumpukake kompleksitas utawa aktif nyederhanakake. Sinyal sing disetel iki isih data dimensi aktivitas nanging tahan marang pangakalan paling kasar sing diundang cacah mentah.

### Waspadai khusus pola pangakalan substitusi ing data aktivitas

Cara paling umum metrik aktivitas diakali yaiku persis pola substitusi topik 1.2: mecah karya sing tenan bermakna dadi akeh acara cilik lan sepele kanggo nggelembungake cacah. Yen frekuensi commit utawa pull request munggah dene kompleksitas utawa ukuran owah-owahan mudhun tajem, selidikana sadurunge ngredit perbaikan produktivitas nyata, nggunakake disiplin diagnostik padha sing disaranake topik 2.10 kanggo frekuensi deployment.

### Jenengana kanthi eksplisit lan dhorong supaya ora ana activity theater

**Activity theater** iku karya sing dilakoni, sadar utawa ora, utamane amarga katon lan bisa diitung tinimbang amarga berharga: commit cilik sing kerep, kegiyatan wengi sing mencolok, utawa kesibukan sing katon ing saluran bareng. Nyebutake pola iki kanthi eksplisit marang timmu, lan transparan yen pimpinan ora nggunakake aktivitas mentah kanggo ngadili kontribusi, ngilangake akeh insentif supaya iki ora kedadeyan ing wiwitan.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Peringkat aktivitas individu | Prasaja, gampang diitung, krasa bisa ditindakake langsung | Diakali meh langsung; ngrusak kolaborasi lan semangat; ngukur perkara sing salah |
| Ora ana pangukuran aktivitas babar pisan | Ngindhari risiko penyalahgunaan sakabehe | Ilang sinyal kontekstual sing tenan migunani kanggo nemokake pola tingkat tim |
| Aktivitas agregat tingkat tim, diwaca ing konteks | Menehi konteks migunani tanpa risiko individu | Mbutuhake disiplin kanggo nafsirake bareng dimensi liyane, dudu piyambak |
| Sinyal aktivitas sing disetel kualitas | Tahan pangakalan cacah mentah sing paling kasar | Luwih rumit diitung lan diterangake tinimbang cacah prasaja |

Ketegangan utama yaiku **kegunaan versus risiko penyalahgunaan**. Data aktivitas, diwaca kanthi ati-ati ing agregat lan ing konteks, tenan migunani kanggo nemokake pola kaya kacepetan sing ora lestari utawa tim sing meneng-meneng nemokake ruang kanggo ngatasi utang teknis. Data sing padha, dienggo minangka kartu skor individu, meh seragam ngrusak. Selesekna ketegangan kuwi ora kanthi ngindhari data aktivitas babar pisan nanging kanthi mbangun aturan organisasi sing atos marang panggunaan individu, nalika ngidini lan malah nyengkuyung panggunaan tingkat tim sing mikir lan kontekstual.

## Pitakon kanggo dirembug karo tim

1. **Apa ana wong ing organisasi kita sing tau dievaluasi, resmi utawa ora resmi, nggunakake cacah aktivitas mentah kaya commit utawa baris kode?** Takon iki langsung lan siap marang jawaban sing ora kepenak nanging perlu; penyalahgunaan iki asring kedadeyan meneng-meneng, liwat komentar sambil lalu saka manajer, tanpa tau dadi kebijakan resmi.

2. **Kaya apa activity theater ing tim kita khususe, lan apa kita tau weruh tandhane?** Nyebutake wujud spesifik lan masuk akal sing bisa dijupuk pola iki ing timmu dhewe ndadekake luwih gampang dikenali yen wiwit kedadeyan.

3. **Nalika data aktivitas tingkat tim kita obah, apa kita nafsirake bareng dimensi SPACE liyane, utawa piyambak?** Penurunan aktivitas sing diwaca piyambak katon nggegirisi; penurunan sing padha sing diwaca bareng perbaikan kepuasan utawa kinerja bisa katon kaya pola sing tenan positif. Priksa praktik review sejatimu marang pembedaan iki.

4. **Apa kita tau weruh kenaikan frekuensi commit utawa pull request bareng rata-rata ukuran owah-owahan sing nyusut, sing nuduhake pamecahan sepele tinimbang kauntungan produktivitas sejati?** Tarik data nyata lan priksa pola pangakalan substitusi khusus iki.

5. **Kepriye saiki kita ngomong babagan "sapa sing paling akeh nyumbang" ing tim kita, lan apa obrolan kuwi implisit ngandelake data aktivitas sanajan tanpa metrik resmi?** Bias ora resmi lan ora diukur marang kesibukan sing katon bisa mbentuk persepsi lan ganjaran sanajan tanpa kebijakan adhedhasar aktivitas eksplisit; munculna iki kanthi jujur.

6. **Kaya apa karya sing tenan berharga nanging sepi, mikir jero, desain sing teliti, mentoring, ing tim kita, lan kepriye kita mesthekake diakoni sanajan ngasilake sithik data aktivitas sing katon?** Pitakon iki pelengkap positif saka sing sadurunge: menehi jeneng karya apik lan sepi mbantu nglindhungi saka kelewatan kanggo karya sing luwih rame lan bisa diitung.

## Pandhangan miturut sektor

**Startup.** Kanthi tim cilik sing kolaborasi raket, data aktivitas biasane katon tanpa butuh dashboard babar pisan, lan risiko peringkat-individu sing diperingatake topik iki kurang kemungkinan mung amarga saben wong wis ngerti apa sing dikerjakake wong liya. Risikone yaiku pendiri tanpa sadar milih prilaku "sibuk" sing katon nalika nggawe keputusan nyewa utawa ekuitas awal.

**Usaha cilik.** Data aktivitas saka piranti sing wis ana ora apa-apa dideleng sepisan kanggo rasa umum babagan throughput tim, nanging tolak nggunakake kanggo mbandhingake kontributor individu langsung; nilai nyata tim cilik asring kakumpul ing sawetara wong sing nindakake karya sepi lan daya ungkit dhuwur sing bakal disepelekake sacara sistematis dening tampilan cacah-commit.

**Perusahaan gedhe.** Iki panggonan godaan peringkat-individu paling kuwat lan paling ngrusak, amarga data aktivitas iku sinyal paling gampang ditarik kanggo proses review kinerja sing ngliputi ewonan insinyur, lan tekanan kanggo nemokake *sawetara* input sing bisa diitung iku nyata. Bangun kebijakan eksplisit, dikomunikasikake, lan ditegakake marang peringkat aktivitas individu, lan audit praktik review kinerja périodik kanggo ngonfirmasi kebijakan sejatine dituruti ing praktik, ora mung dinyatakake.

**Pamarentah.** Metrik aktivitas bisa nggodha kanggo dikutip ing laporan umum minangka bukti produktivitas ("sepuluh ewu commit taun iki"), nanging judhul jinis iki meh ora ana maknane lan bisa ngundang pengawasan sing persis salah sanalika pengulas sing paham teknis nuduhake yen aktivitas mentah ora ngandhani apa-apa babagan asil. Laporna data asil lan kinerja (topik 3.3) tinimbang, lan ngindhari cacah aktivitas ing komunikasi sing madhep njaba.

## Conto

**Perusahaan gedhe.** Pimpinan rekayasa sawijining perusahaan piranti lunak, tanpa kebijakan resmi, wis miwiti nyebutake data frekuensi commit individu ing rembugan promosi kanthi ora resmi. Review internal, didorong dening proyek analisis attrition sing ora gegandhengan, nemokake yen insinyur sing nggarap sistem paling kompleks lan paling berharga ing perusahaan, mbutuhake wektu dawa karya desain teliti sadurunge kode ditulis, duwe cacah commit sing sacara sistematis luwih kurang tinimbang insinyur ing sistem sing luwih prasaja lan dikembangake luwih incremental, lan kanthi alus dirugikan ing rembugan promosi minangka akibate. Pimpinan ngetokake kebijakan eksplisit lan dikomunikasikake sing nglarang referensi cacah-aktivitas ing rembugan kinerja lan promosi, lan ngalihake bukti promosi menyang pendekatan kinerja multi-sinyal saka topik 3.3.

**Pamarentah.** Lembaga layanan digital, ing sangisore tekanan kanggo nuduhake produktivitas marang komite pengawas legislatif, wiwitane ngusulake nglaporake total commit lan baris kode sing ditulis ing program rekayasane minangka bukti nilai sing dikirim. Penasehat teknis internal nolak, kanthi bener nyathet yen pambingkaian iki ngundang pengawasan sing persis salah, amarga anggota komite sing paham teknis gampang bisa nuduhake yen volume kode mentah ora ngandhani apa-apa babagan apa kode mlaku utawa penting. Laporan lembaga sing wis direvisi nggunakake metrik asil (topik 5.3): pangurangan kesalahan sing dilaporake warga lan kenaikan rampung layanan-mandhiri sing sukses, sing luwih tahan banget ing pitakon komite tinimbang angka aktivitas.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka ngatur metrik aktivitas kanthi bener, nggunakake kontekstual tinimbang minangka kartu skor individu, yaiku karusakan sing dihindari: organisasi sing meringkat insinyur individu miturut aktivitas kanthi andal ndeleng prilaku pangakalan, kolaborasi sing suda (insinyur nglindhungi output katon dhewe tinimbang mbantu kanca tim), lan bias sistematis marang karya jero lan daya ungkit dhuwur sing asring ngasilake nilai paling akeh nalika ngasilake aktivitas katon paling sithik. Mbalikake karusakan kuwi, sawise tertanam ing budaya review kinerja, tenan angel lan alon.

Total biaya ngindhari jebakan iki umume disiplin organisasi: kebijakan eksplisit, ditegakake kanthi konsisten, marang peringkat aktivitas individu, lan komitmen kanggo nandur modal ing pangukuran kinerja sing luwih angel lan luwih jujur sing diterangake ing topik 3.3 tinimbang. Disiplin kuwi luwih murah tinimbang keputusan promosi sing salah arah, kolaborasi sing rusak, lan prilaku pangakalan sing diasilake metrik aktivitas individu kanthi andal saka wektu menyang wektu.

## Anti-pola lan jebakan

- **Peringkat individu miturut cacah commit utawa baris kode:** penyalahgunaan paling ngrusak lan paling umum sacara historis ing kabeh buku iki.
- **Activity theater:** karya sing dilakoni utamane kanggo visibilitas tinimbang nilai, tanggapan sing bisa diramal banget marang evaluasi adhedhasar aktivitas.
- **Nafsirake penurunan aktivitas tingkat tim kanthi kapisah, tanpa mriksa dimensi SPACE liyane:** bisa salah nganggep pola sing tenan positif minangka sing nggegirisi.
- **Nyebutake cacah aktivitas mentah ing komunikasi njaba utawa madhep pimpinan:** ngundang pengawasan sing persis salah lan ngandhani sithik babagan nilai nyata.
- **Nyepelekake sacara sistematis karya jero lan teliti sing ngasilake sithik acara sing katon:** bias struktural sing dipanggang ing kabeh kulawarga metrik iki.
- **Bias aktivitas ora resmi lan tanpa kebijakan nyelinep menyang rembugan promosi utawa review:** ngrusak sanajan tanpa metrik resmi ing mburine.

## Model kematangan

- **Tingkat 1, Miwiti:** Metrik aktivitas dienggo, resmi utawa ora resmi, kanggo ngevaluasi utawa meringkat individu, tanpa kesadaran babagan risiko.
- **Tingkat 2, Ngembangake:** Sawetara kesadaran babagan risiko ana, nanging ora ana kebijakan eksplisit sing nyegah data aktivitas saka sacara ora resmi mengaruhi review utawa rembugan promosi.
- **Tingkat 3, Standarisasi:** Kebijakan saindhenging organisasi sing eksplisit lan dikomunikasikake nglarang peringkat aktivitas individu, lan data aktivitas dienggo mung ing konteks agregat tingkat tim.
- **Tingkat 4, Ngatur:** Praktik review kinerja lan promosi diaudit périodik kanggo ngonfirmasi kebijakan dituruti ing praktik, lan sinyal aktivitas sing disetel kualitas ngganti cacah mentah ing ngendi data aktivitas dienggo babar pisan.
- **Tingkat 5, Orkestrasi:** Organisasi wis kanthi bukti ngalihake budaya evaluasi saka metrik aktivitas menyang pendekatan kinerja multi-sinyal topik 3.3, kanthi perbaikan katon ing kolaborasi lan prilaku pangakalan sing suda minangka bukti owah-owahan kasil.

## Gagasan kanggo dirembug

1. Apa ana wong ing kene sing tau krasa dievaluasi, sanajan ora resmi, saka sepira "sibuk" aktivitase katon?
2. Kaya apa activity theater khusus ing tim kita?
3. Apa kita duwe kebijakan tinulis lan eksplisit marang peringkat aktivitas individu, lan apa sejatine dituruti?
4. Karya sepi lan berharga apa ing tim kita sing saiki ngasilake data aktivitas katon paling sithik?
5. Kepriye kita bakal ngrancang maneh bukti review kinerja kanggo ngilangi cacah aktivitas babar pisan?

## Poin utama

- Aktivitas ngukur **obahan, dudu nilai**; iku kulawarga metrik sing paling akeh disalahgunakake sacara historis ing rekayasa piranti lunak.
- **Aja tau meringkat utawa ngevaluasi individu** miturut cacah aktivitas mentah; iki aturan paling angel lan paling penting ing topik iki.
- Gunakna data aktivitas **kanthi agregat, minangka konteks** kanggo dimensi SPACE liyane, ora tau minangka putusan mandhiri.
- Waspadai **activity theater** lan **pola pangakalan substitusi** (topik 1.2) khusus ing kulawarga metrik iki.
- Karya jero lan nilai dhuwur asring ngasilake **data aktivitas katon paling sithik**; lindhungi saka disepelekake sacara sistematis.

## Referensi lan bacaan luwih lengkap

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, lan Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021).
- *Peopleware: Productive Projects and Teams*, dening Tom DeMarco lan Timothy Lister (kasus marang ngukur insinyur miturut kesibukan sing katon).
- *Deep Work: Rules for Focused Success in a Distracted World*, dening Cal Newport (nilai karya sepi lan tanpa gangguan sing diitung kurang dening metrik aktivitas).
- *The Tyranny of Metrics*, dening Jerry Z. Muller (fiksasi metrik lan biayane, langsung ditrapake ing evaluasi adhedhasar aktivitas).

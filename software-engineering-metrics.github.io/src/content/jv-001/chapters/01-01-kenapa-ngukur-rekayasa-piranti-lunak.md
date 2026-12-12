# 1.1 Kenapa ngukur rekayasa piranti lunak

## Ringkesan lan motivasi

Rekayasa piranti lunak nolak pangukuran kanthi cara sing ora ditindakake manufaktur. Jalur pabrik ngasilake unit sing padha, mula ngetung unit kuwi menehi kabar sing nyata. Karya piranti lunak ngasilake artefak siji-sijine ing sangisoring syarat sing terus ganti, mula etungan naif, saka commit, saka baris, saka tiket sing ditutup, meh ora menehi kabar babagan nilai sing diwenehake. Jurang antarane angele ngukur karya piranti lunak lan kabutuhan nyata kanggo ngerti yen karya kuwi lagi lancar yaiku papan sing dadi omah kanggo buku iki kabeh. Topik iki bab nutup jurang kuwi kanthi jujur: ora kanthi pura-pura karya piranti lunak bisa diitung kaya widget, nanging kanthi tepat babagan apa sing bisa lan ora bisa ditindakake pangukuran kanggo organisasi rekayasa.

Pangukuran ana kanggo mangsuli pitakon sing organisasi ora bisa jawab kanthi yakin: apa pangiriman kita saya cepet utawa saya alon, apa kualitas saya apik utawa saya elek, apa insinyur lagi kesel banget, apa investasi iki mbayar. Tanpa metrik, pitakon kuwi dijawab dening sapa wae sing paling yakin ngomong ing ruangan, biasane wong sing paling senior utawa paling bisa mbujuk, lan jawabane asring salah. Tim [rekayasa piranti lunak](https://en.wikipedia.org/wiki/Software_engineering) sing nglewati pangukuran ora ngindhari nggawe pertimbangan babagan kinerja dhewe. Dheweke mung nggawe pertimbangan kuwi adhedhasar rasa, anekdot, lan bias kebaruan tinimbang bukti.

Kanggo tim gedhe, iki ora maneh nyenengake nanging dadi struktural. Tim enem wong bisa nuduhake model mental babagan carane kahanan lumaku liwat obrolan saben dina. Departemen enem atus, sing nyebar ing zona wektu lan unit bisnis, ora bisa. Ing skala kuwi, set angka sing dienggo bareng lan dipercaya yaiku siji-sijine pengganti praktis kanggo kesadaran informal sing digawe tim cilik gratis. Pimpinan perusahaan butuh metrik kanggo ngalokasikake investasi ing puluhan tim sing rebutan anggaran sing padha. Organisasi rekayasa pamarentah butuh metrik kanggo nuduhake marang legislatif lan umum yen dana sing dialokasikake ngasilake kemampuan nyata, dudu mung aktivitas. Ing loro setelan kuwi, "kita wis kerja keras" dudu bukti; angka sing bisa dibela iku bukti.

## Prinsip utama

- **Ngukur kanggo sinau, ora kanggo ngadili.** Tujuan utama metrik rekayasa yaiku menehi informasi marang keputusan, dudu menehi skor marang wong utawa tim.
- **Angka tanpa keputusan sing dilampirake iku pajangan.** Yen ora ana pambacan metrik sing bakal ngowahi apa sing sampeyan lakoni sabanjure, ora pantes ana ing dashboard.
- **Pangukuran iku sarana, dudu tujuan.** Tujuane yaiku piranti lunak sing luwih apik, dikirim luwih dipercaya, dening tim sing lestari. Metrik ana mung kanggo ngladeni tujuan kuwi.
- **Saben metrik duwe biaya.** Instrumentasi, wektu review, lan risiko distorsi prilaku sing dibahas ing topik 1.2 kabeh ana regane. Metrik kudu mbalekake biaya kuwi.
- **Meneng uga keputusan.** Milih ora ngukur sawijining perkara iku pilihan kanthi akibat, dudu standar netral.

## Rekomendasi

### Miwiti saka keputusan, dudu dashboard

Sadurunge nginstrumentasi apa wae, jenengi keputusan sing bakal diwenehi informasi dening metrik. "Kita pengin ngerti apa pipeline deployment anyar kita nyuda tingkat insiden" iku pitakon sing mbentuk keputusan; "ayo lacak kabeh sing bisa diekspor piranti" ora. Makarya mundur saka keputusan njaga set metrik tetep cilik lan njaga saben ubin bisa dibela nalika ana sing takon kenapa ana. Yen sampeyan ora bisa nyebutake keputusan sing bakal diwenehi informasi dening metrik, aja digawe dhisik. Topik 1.3 luwih jero babagan versi asil-ngungkuli-output saka disiplin iki.

### Misahake panggunaan diagnostik saka panggunaan evaluatif

Metrik sing digunakake kanggo ndiagnosis masalah sistem (kenapa lead time kita saya mundhak) tumindak beda banget saka metrik sing padha digunakake kanggo ngevaluasi wong utawa tim (lead time sapa sing paling elek). Sing sepisanan ngundang panyelidikan lan paningkatan. Sing nomer loro ngundang nyidra lan ngakali, amarga saiki angka duwe akibat reputasi utawa finansial. Putusake kanthi jelas, kanthi tulisan, panggunaan endi sing dituju metrik, lan aja ngidini metrik diagnostik mlebu panggunaan evaluatif tanpa mikir ulang risikone kanthi sengaja. Bedane iki bola-bali ing sepanjang buku iki lan diformalake ing bagian non-tujuan piagam metrik sing diterangake ing topik 1.4.

### Nganggep pangukuran minangka hipotesis, dudu kasunyatan

Metrik iku proksi kanggo apa sing bener-bener sampeyan pedulikake, dudu perkara kuwi dhewe. Frekuensi deployment iku proksi kanggo kemampuan pangiriman, dudu kemampuan pangiriman dhewe. Anggep saben metrik minangka hipotesis sing lagi dites terus-terusan: apa angka iki isih nglacak apa sing kita pedulikake, utawa donya wis pindhah lan ninggalake proksi? Tinjau pitakon kuwi kanthi irama tetep tinimbang nganggep metrik sing dipilih kanthi apik rong taun kepungkur isih dipilih kanthi apik saiki, utamane nalika piranti, struktur tim, utawa (deleng Bagian 7) sifat karya dhewe owah.

### Nggawe ora anane pangukuran katon

Ing organisasi gedhe, jurang paling beresiko dudu metrik elek, nanging area sing ora ana wong sing ngukur amarga angel diinstrumentasi: pengalaman pangembang, gesekan dependensi antar-tim, erosi kawruh institusional. Jenengi jurang kuwi kanthi jelas ing piagam metrik sampeyan tinimbang ngidini tetep ora katon kanthi standar. Organisasi sing ngerti apa sing ora diukur, lan kenapa, ana ing posisi sing luwih kuwat tinimbang sing wis lali area kuwi ana.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Instrumentasi abot, akeh metrik | Visibilitas jembar, luwih sithik titik buta | Kesel dashboard, permukaan ngakali luwih gedhe, biaya pangopènan luwih dhuwur |
| Metrik minimal, didorong keputusan | Fokus, overhead murah, saben metrik bisa dibela | Risiko kantun masalah sing muncul ing njaba set sing dipilih |
| Metrik kanggo diagnosis wae | Ngajak laporan jujur lan panyelidikan | Pimpinan isih bisa nggunakake kanthi informal kanggo evaluasi |
| Metrik sing disambungake menyang evaluasi individu | Rumangsa akuntabel, gampang diterangake marang eksekutif | Insentif ngakali kuwat; ngrusak kapercayan; biasane ngukur perkara sing salah |

Ketegangan utama yaiku **jangkauan versus fokus**, lan diwatesi luwih landhep dening **diagnosis versus pertimbangan**. Metrik kakehan sithik lan sampeyan nggawe titik buta sing muncul mung minangka krisis; kakehan lan ora ana sing bisa tumindak ing salah sijine, nalika saben sing sampeyan lampirake bobot evaluatif ngundang distorsi. Atasi kanthi miwiti minimal lan didorong keputusan, nambah metrik mung nalika keputusan tartamtu sing dijenengi mbutuhake, lan kanthi mbela wates diagnostik-wae kanthi jelas ing karya tata kelola topik 1.4 tinimbang ngidini erosi kanthi standar.

## Pitakon kanggo dirembug karo tim

1. **Kanggo saben metrik ing dashboard kita saiki, keputusan apa sing bakal dipicu dening pambacan sing apik lan sing elek?** Yen loro pambacan nyebabake tumindak sing padha, utawa ora ana tumindak, metrik kuwi pajangan. Telusuri dashboard ubin demi ubin lan paksa jawaban jujur kanggo saben. Latihan iki biasane nyuda dashboard sing abot dadi setengah ing sak sesi, amarga paling akeh kekacauan nglumpuk saka metrik sing ora tau dibusak tinimbang metrik sing ditambahake kanthi sengaja kanggo alasan sing isih bener.

2. **Metrik kita endi sing digunakake kanthi diagnostik, lan endi sing meneng-meneng dadi evaluatif?** Metrik sing digawe kanggo ngerti kendala sistem bisa geser dadi digunakake kanggo ngurutake tim utawa individu tanpa ana sing mutusake kanthi sengaja, asring liwat komentar sepisanan ing rapat review sing dadi pakulinan. Yen geseran kuwi kedadeyan, angka ora bisa dipercaya maneh, amarga saiki wong duwe alesan nggawe katon apik tinimbang nggawe akurat. Jenengi panggunaan sing dituju saben metrik kanthi tulisan lan priksa praktik saiki marang kuwi.

3. **Apa sing ora kita ukur amarga angel diinstrumentasi, lan apa biaya jurang kuwi kanggo kita?** Titik buta paling mbebayani yaiku sing ora tau tekan dashboard persis amarga nolak pangukuran gampang: gesekan dependensi antar-tim, erosi kawruh institusional, utawa nglumpuke solusi rapuh kanthi meneng-meneng. Gawa dhaptar perkara sing kabeh wong kuwatir kanthi pribadi nanging ora ana sing nglacak, lan jujur kenapa.

4. **Yen kita mbusak metrik iki sesuk, sapa sing bakal ngerti, lan apa sing bakal ilang?** Metrik sing ora bakal dilewatake wong iku metrik sing ora menehi informasi marang keputusan apa wae. Pitakon iki ngungkapake ubin vanity sing slamet mung amarga inersia. Kanggo organisasi gedhe kanthi puluhan dashboard tim, disiplin pangresikan iki penting kaya disiplin nambah metrik anyar.

5. **Pira biaya saben metrik ing dashboard kita kanggo diproduksi lan dijaga, kalebu wektu rekayasa ing mburi instrumentasi?** Metrik ora gratis. Pipeline, dashboard, lan wektu review sing digunakake ngrembug angka kabeh nggawa biaya bola-bali sing gampang kurang dikira amarga disebar ing akeh tugas cilik tinimbang siji item baris sing katon. Gawa upaya instrumentasi lan pangopènan nyata sampeyan lan timbang karo nilai keputusan saka pitakon 1.

6. **Ing ngendi pangukuran wis dadi pengganti pertimbangan, lan ing ngendi pertimbangan wis dadi pengganti pangukuran?** Loro mode kegagalan kuwi nyata. Tim sing nyerahake saben keputusan menyang dashboard kelangan pertimbangan kontekstual sing nangkep apa sing kantun saka angka; tim sing nglirwakake data sing kasedhiya kanggo swara paling banter ing ruangan baleni masalah sing dibukak topik iki. Tujuane yaiku metrik sing menehi informasi marang pertimbangan, dudu metrik sing ngganti.

## Pandhangan miturut sektor

**Startup.** Kanthi sawetara insinyur, paling akeh sing dielingake topik iki, geser menyang panggunaan evaluatif, titik buta, dashboard abot, gampang dihindari mung amarga kabeh wong ngobrol saben dina. Risikone kosok balene: nglewati pangukuran kabeh amarga rumangsa overhead sing ora bisa ditanggung tim. Pilih rong utawa telung pitakon sing mbentuk keputusan (apa kita ngirim cukup cepet, apa kualitas tetep) lan instrumentasi mung kuwi.

**Usaha cilik.** Tanpa platform utawa tim data khusus, gumantunga marang apa wae sing wis dilaporake piranti sampeyan sing ana tinimbang mbangun instrumentasi khusus. Dashboard prosesor pembayaran, metrik respon piranti dhukungan, lan riwayat build panyedhiya CI sampeyan biasane nutupi keputusan sing paling penting. Tahan godaan tuku platform analitik rekayasa khusus sadurunge sampeyan mbuktekake bakal tumindak adhedhasar apa sing dicritakake.

**Perusahaan gedhe.** Risiko inti yaiku metrik sing meneng-meneng geser saka diagnostik menyang evaluatif nalika munggah liwat lapisan manajemen, lan dashboard sing tuwuh kanthi akresi amarga ora ana sing duwe tugas ngresiki. Tata kelola (topik 1.4) ora opsional ing skala iki. Standarisasi definisi ing unit bisnis, lan gawe review pambuangan reguler menyang program metrik dhewe.

**Pamarentah.** Metrik ing kene asring nggawa bobot statutori utawa anggaran, sing ngundhakake nilai nggawe bener lan biaya nggawe salah. Angka sing dilaporake marang legislatif utawa badan pengawas butuh metodologi sing didokumentasikake, definisi stabil ing periode laporan, lan kejujuran babagan watese. Anggep "kita saiki ora ngukur iki" minangka jawaban sing bisa kudu sampeyan bela, dudu kegagalan pribadi sing kudu didhelikake.

## Conto

**Perusahaan gedhe.** Organisasi rekayasa perusahaan asuransi global wis tuwuh dadi luwih saka sewidak tim scrum, saben duwe dashboard informal dhewe, ora ana sing bisa dibandhingake karo liyane. Pimpinan ora bisa mangsuli pitakon dhasar: saka sepuluh investasi platform strategis kita endi sing bener-bener ngirim piranti lunak luwih cepet. Solusine dudu luwih akeh metrik, nanging luwih sithik, luwih apik: organisasi nemtokake inti bareng sing didorong keputusan saka metrik DORA (topik 2.10) sing diitung padha ing endi wae saka data pipeline sing padha, mensiunake patang puluh dashboard khusus tim, lan pungkasane bisa mbandhingake area investasi kanthi dhasar umum ing rong kuartal.

**Pamarentah.** Tim layanan digital agensi pajak nasional dijaluk dening komite pengawas kanggo nuduhake bali investasi program modernisasi pirang-pirang taun. Metrik tim sing ana kabeh internal lan adhedhasar aktivitas: story point sing rampung, sprint sing ditutup. Ora ana sing mangsuli pitakon nyata komite. Tim mbangun set cilik metrik asil tinimbang, wektu median kanggo ngrampungake masalah pengajuan warga, tingkat adopsi saluran digital, lan tingkat cacat sing bocor ing sistem anyar, lan nglaporake kuwi saben kuartal kanthi metodologi sing didokumentasikake. Pitakon komite geser saka "buktekake sampeyan kerja" dadi "kepiye carane kita niru iki ing agensi sabanjure," yaiku asil sing kudune diasilake set metrik sing dipilih kanthi apik.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali saka pangukuran sing disengaja yaiku kualitas keputusan. Organisasi sing bisa ngomong, kanthi bukti, "lead time kita apik 30% sawise investasi platform" bisa mbela investasi kuwi, baleni apa sing sukses, lan mungkasi apa sing ora. Organisasi sing gumantung marang anekdot ora bisa nindakake apa-apa saka kuwi kanthi yakin, lan pungkasane ngadili maneh argumen sing padha saben siklus anggaran amarga ora ana sing bisa nuding angka sing dipercaya loro-lorone pihak.

Biaya pangukuran dudu dashboard. Iku disiplin terus-terusan: instrumentasi, pangopènan definisi, lan pangresikan periodik sing disaranake topik iki. Total biaya kepemilikan kuwi nyata nanging cilik dibandhingake biaya alternatif, yaiku organisasi gedhe sing nggawe keputusan teknologi mayuta-yuta dolar adhedhasar sapa sing paling bisa mbujuk ing ruangan. Bali program metrik dudu metrik dhewe; iku keputusan sing digawe luwih apik amarga kuwi.

## Anti-pola lan jebakan

- **Ngukur kabeh sing diekspor piranti:** ngowahi dashboard dadi gangguan lan ngundang ngakali ing permukaan gedhe tanpa nilai keputusan sing cocog.
- **Metrik tanpa keputusan sing dijenengi:** pajangan sing mbutuhake upaya pangopènan lan ora menehi kabar sing bisa ditindakake.
- **Geseran meneng saka panggunaan diagnostik menyang evaluatif:** cara paling cepet kanggo ngrusak kapercayan ing angka.
- **Nganggep metrik minangka kasunyatan tinimbang hipotesis:** proksi sing bener rong taun kepungkur bisa salah saiki, lan ora ana sing mriksa.
- **Mbingungake ora anane angka elek karo anane angka apik:** metrik sing ora tau sampeyan deleng ora bisa ngandhani yen ana sing salah.
- **Mbangun kemampuan pangukuran sadurunge mutusake apa sing arep diputusake:** instrumentasi sing nggoleki pitakon mbuwang wektu rekayasa nyata.

## Model kematangan

- **Tingkat 1, Miwiti:** Metrik, yen ana, ad hoc, pribadi kanggo sapa wae sing nggawe, lan ora ana sing bisa ngomong keputusan apa sing dikabari metrik kuwi.
- **Tingkat 2, Ngembangake:** Set dhasar metrik ana kanggo sawetara tim, biasane disalin saka kerangka utawa standar piranti, tanpa sambungan jelas menyang keputusan.
- **Tingkat 3, Standarisasi:** Saben metrik sing dilacak duwe tujuan sing didokumentasikake lan klasifikasi diagnostik-versus-evaluatif sing eksplisit, ditrapake kanthi konsisten ing organisasi.
- **Tingkat 4, Ngatur:** Metrik ditinjau kanthi irama tetep marang keputusan sing dikabari; metrik sing ora mbalekake biayane dipensiunake, lan kabeh set diukur kanggo biaya uga nilai.
- **Tingkat 5, Orkestrasi:** Pangukuran minangka kemampuan urip: organisasi rutin ngenali titik buta dhewe, nguji apa proksine isih nglacak kasunyatan, lan nganggep program metrik dhewe minangka perkara sing kudu dipapanake, dudu mung dijaga.

## Gagasan kanggo dirembug

1. Metrik endi ing dashboard kita sing paling angel kita bela kanggo dijaga yen dijaluk saiki?
2. Keputusan apa sing wis kita gawe ing kuartal pungkasan nganggo metrik, tinimbang panemu?
3. Ing endi ing organisasi kita metrik diagnostik meneng-meneng dadi evaluatif?
4. Apa sing kita wedi ngukur, lan kenapa?
5. Yen program metrik kita ilang sesuk, keputusan apa sing bakal saya elek?

## Poin utama

- Pangukuran ana kanggo ngladeni **keputusan**, dudu ana kanggo awake dhewe; metrik tanpa keputusan sing dilampirake iku pajangan.
- Jaga panggunaan **diagnostik** misah saka panggunaan **evaluatif**, kanthi tulisan, lan waspada geseran meneng antarane kuwi.
- Anggep saben metrik minangka **hipotesis** babagan apa sing diwakili, dudu kasunyatan sing mapan, lan tinjau hipotesis kuwi kanthi irama.
- Meneng, milih ora ngukur sawijining perkara, iku dhewe keputusan kanthi akibat; gawe titik buta katon tinimbang ngidini tetep ora katon kanthi standar.
- Total biaya program metrik iku nyata; timbang kanthi eksplisit marang nilai keputusan sing diwenehake saben metrik.

## Referensi lan bacaan luwih lengkap

- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (dhasar riset kanggo pangukuran rekayasa adhedhasar asil).
- *How to Measure Anything*, dening Douglas W. Hubbard (kerangka umum kanggo ngitung perkara sing katon ora bisa diukur).
- *Measuring and Managing Performance in Organizations*, dening Robert D. Austin (analisis dhasar babagan disfungsi sing bisa dienalake pangukuran menyang organisasi).
- *Thinking, Fast and Slow*, dening Daniel Kahneman (bias kognitif sing nggawe pertimbangan tanpa bantuan dadi pengganti pangukuran sing ora dipercaya).
- Program DevOps Research and Assessment (DORA) saka Google, [dora.dev](https://dora.dev/) (riset State of DevOps terus-terusan sing digunakake buku iki ing sepanjang).

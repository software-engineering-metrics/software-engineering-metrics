# 2.6 Cycle time lan komponene

## Ringkesan lan motivasi

**Cycle time** iku rincian internal flow time (topik 2.4) saka sawijining owah-owahan dadi tahap-tahap rekayasa: wektu coding, wektu review, wektu testing, lan wektu deploy, kadang dipecah maneh dadi wektu pickup (sepira suwe owah-owahan nunggu sadurunge ana wong miwiti nggarap) lan wektu aktif (sepira suwe nalika ana wong wis miwiti). Yen flow time menehi sampeyan siji angka babagan sepira suwe owah-owahan lunga saka ujung menyang ujung ing sak aliran nilai, [cycle time](https://en.wikipedia.org/wiki/Cycle_time) ngandhani ing ngendi wektu kuwi sejatine lunga sawise tekan rekayasa, lapisan diagnostik sing dijanjekake topik 2.4 ana ing ngisor angka ringkesane dhewe.

Bedane iki penting amarga "lead time kedawan" ora bisa ditindakake dhewe. Tim sing lead time-e didominasi wektu coding butuh intervensi beda tinimbang tim sing lead time-e didominasi antrean review telung dina, sing butuh intervensi beda maneh tinimbang tim sing kélangan umume wektu amarga suite tes sing kerep gagal lan alon. Tanpa urai cycle-time, tim cenderung nebak bottleneck, lan tebakan kuwi salah cukup kerep nganti mbenerake tahap sing salah mbuwang upaya nyata dene kendala sejati ora kena.

Kanggo tim gedhe, urai cycle-time iku sing ngowahi regresi lead-time saindhenging organisasi saka misteri dadi masalah sing spesifik lan bisa ditangani. Nalika puluhan tim nuduhake infrastruktur umum, bottleneck review bareng utawa saluran CI bareng sing alon bisa narik lead time saben tim mudhun kanthi padha, lan mung perbandingan cycle-time antar tim sing mbukak sebab akar bareng kuwi, tinimbang saben tim nebak panjlentrehan lokal dhewe-dhewe.

## Prinsip utama

- **Cycle time njlentrehake lead time; ora ngganti.** Laporna loro-lorone bebarengan, kanthi cycle time minangka diagnostik lan lead time minangka ringkesan.
- **Wektu antre biasane ngungkuli wektu aktif.** Umume tundha ing pangiriman piranti lunak teka saka karya sing nganggur ing antrean, dudu saka upaya aktif (topik 2.5 mbahas iki langsung liwat flow efficiency).
- **Urai miturut tahap sadurunge ngusulake perbaikan.** Perbaikan sing diarahake ing tahap sing salah mbuwang upaya lan bisa ngrusak semangat tim sing dijaluk "kerja luwih cepet" nalika bottleneck sejatine ana ing panggonan liya.
- **Bottleneck bareng ing akeh tim iku kesempatan investasi platform,** dudu mung seri masalah tim individu.
- **Data cycle-time kena risiko pangakalan padha karo flow time** (topik 2.4): waspadai wates tahap sing meneng-meneng geser kanggo ngluhurake angka.

## Rekomendasi

### Instrumentasikna saben wates tahap kanthi eksplisit

Pecahen lakune owah-owahan dadi tahap sing dijenengi kanthi wates sing cetha lan bisa diinstrumentasi: coding (commit pisanan nganti pull request dibukak), pickup (pull request dibukak nganti review pisanan), review (review pisanan nganti persetujuan), lan deploy (persetujuan nganti produksi). Cathet timestamp saben transisi kanthi otomatis saka acara version control lan CI/CD, dudu saka pelacakan tahap sing dilaporake dhewe, nerapake prinsip instrumentasi-tinimbang-laporan-dhewe saka topik 1.5.

### Pisahna wektu antre saka wektu aktif ing njero saben tahap

Ing njero review, umpamane, bedakna wektu pull request nganggur ora disentuh nunggu reviewer miwiti (wektu antre) saka wektu sing dibutuhake rembugan review aktif sawise diwiwiti (wektu aktif). Pembedaan iki biasane mbukak yen biaya dominan yaiku antrean, dudu upaya, sing nuduhake perbaikan beda banget (kapasitas reviewer luwih akeh, notifikasi sing luwih apik, pull request sing luwih cilik kanggo ditinjau) tinimbang perbaikan sing tujuane ndadekake rembugan review dhewe luwih cepet.

### Goleki bottleneck bareng sadurunge ndiagnosis tim demi tim

Nalika pirang-pirang tim nuduhake tahap sing padha minangka tundha dominan, saluran CI bareng sing alon, kolam review bareng sing kakehan beban, release train bareng sing arang, sebab bareng kuwi iku kesempatan investasi tingkat platform, dudu seri masalah lokal sing ora gegandhengan. Agregasikna data cycle-time ing antarane tim khusus kanggo nggoleki pola iki sadurunge nganggep bottleneck saben tim unik kanggo tim kuwi.

### Gunakna cycle time kanggo netepake target perbaikan sing realistis lan spesifik tahap

Tinimbang target tunggal "nyuda lead time 20%," sing ora menehi tim pitunjuk ing ngendi kudu fokus, gunakna urai cycle-time kanggo netepake target spesifik tahap: "nyuda wektu antre review median saka rong dina dadi patang jam." Target sing spesifik lan ditujokake ing tahap luwih gampang ditindakake tim lan luwih gampang diverifikasi sejatine dicapai liwat owah-owahan proses nyata tinimbang owah-owahan ora gegandhengan ing panggonan liya.

### Waspadai pangakalan wates tahap

Kaya titik wiwitan lan pungkasan flow time bisa nyimpang (topik 2.4), wates tahap cycle-time individu bisa geser kanthi cara sing ngluhurake angka tahap tartamtu tanpa perbaikan nyata, umpamane, menehi tandha review "diwiwiti" nalika reviewer ditugasake tinimbang nalika sejatine miwiti maca owah-owahan. Périodik audit instrumentasi wates tahap marang definisi sing didokumentasi.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Cycle time kasar (rong utawa telung tahap) | Prasaja diinstrumentasi lan diterangake | Bisa ora nunjuk bottleneck sejati kanthi cukup persis kanggo ditindakake |
| Cycle time rinci (akeh tahap, pamisah antre vs. aktif) | Diagnosis persis, target spesifik tahap sing bisa ditindakake | Upaya instrumentasi luwih akeh; angka luwih akeh kanggo dijaga lan diterangake |
| Review cycle-time tim demi tim | Disesuaikan karo alur kerja nyata saben tim | Bisa kelewatan bottleneck bareng antar tim sing ndhelik ing mburine angka lokal sing meh padha |
| Review cycle-time agregat antar tim | Mbukak bottleneck bareng tingkat platform | Mbutuhake definisi tahap sing standar ing antarane tim supaya bermakna |

Ketegangan utama yaiku **presisi diagnostik versus biaya instrumentasi**. Pelacakan cycle-time sing luwih rinci menehi diagnosis sing luwih bisa ditindakake nanging luwih larang dibangun lan dijaga, lan nambah angka sing kudu dimangerteni lan dipercaya tim. Selesekna ketegangan kuwi kanthi miwiti kasar (coding, review, deploy) lan nambah pamisah sing luwih rinci, wektu antre versus aktif ing njero tahap tartamtu, mung yen tahap kuwi wis dikonfirmasi minangka bottleneck sing tenan lan bola-bali sing pantes investasi instrumentasi tambahan.

## Pitakon kanggo dirembug karo tim

1. **Yen lead time mundur dina iki, apa kita bisa nyebutake sajrone sak jam tahap spesifik endi sing tanggung jawab, nganggo data dudu tebakan?** Iki ujian inti apa instrumentasi cycle-time sampeyan sejatine nglayani tujuan diagnostike. Yen jawaban jujure ora, celah kuwi pantes ditutup sadurunge regresi sabanjure kedadeyan.

2. **Ing njero tahap bottleneck dominan kita, pira tundha sing wektu antre versus wektu aktif?** Umume tim nganggep upaya aktif iku kendala sadurunge mriksa, nalika antrean biasane biaya sing luwih gedhe. Tarik pamisah nyata kanggo tahap paling alon sampeyan lan deleng apa anggepan kuwi bener.

3. **Apa pirang-pirang tim nuduhake tahap bottleneck dominan sing padha, sing nuduhake perbaikan tingkat platform tinimbang tingkat tim?** Agregasikna data cycle-time ing antarane tim lan goleki pola iki kanthi eksplisit sadurunge nganggep kalambatan saben tim disebabake sacara lokal.

4. **Apa kita wis netepake target perbaikan spesifik tahap, utawa mung siji target lead-time sakabehe tanpa pitunjuk ing ngendi kudu fokus?** Target samar ndadekake tim nebak ing ngendi kudu nandur upaya; target spesifik tahap ora. Priksa tujuan sampeyan saiki marang pembedaan iki.

5. **Apa ana wates tahap cycle-time ing instrumentasi kita sing wis nyimpang saka definisi sing didokumentasi saka wektu menyang wektu?** Wates tahap kena drift definisi padha karo flow time dhewe (topik 2.4). Auditen conto acara transisi tahap anyar marang definisi tinulis.

6. **Kepriye budaya sing abot review versus budaya sing abot kapercayan katon beda ing data cycle-time kita?** Tim kanthi review sing banget teliti lan pirang-pirang puteran bakal nuduhake wektu tahap review luwih dawa tinimbang tim sing percaya merge persetujuan tunggal; rembugen apa keseimbangan saiki nggambarake pilihan sengaja utawa standar sing ora ditliti.

## Pandhangan miturut sektor

**Startup.** Cycle time biasane didominasi wektu coding tinimbang tahap review utawa deploy, mung amarga prosese minimal. Nalika tim tuwuh ngluwihi sawetara insinyur, wiwiti ngawasi wektu antre review khusus, amarga kuwi biasane tahap pisanan sing alon nalika karya luwih akeh wong kudu liwat reviewer sing luwih sithik.

**Usaha cilik.** Analitik platform version-control dhasar biasane mbukak cukup pewaktu tingkat tahap (wektu menyang review pisanan, wektu menyang merge) tanpa instrumentasi khusus. Fokusana tahap review dhisik, amarga iku bottleneck awal sing paling umum lan paling gampang didandani karo owah-owahan proses cilik kaya rotasi reviewer.

**Perusahaan gedhe.** Bottleneck bareng ing puluhan tim iku umum lan dhuwur daya ungkite kanggo ditemokake: siji antrean CI bareng sing kakehan beban utawa langkah review pusat sing wajib bisa meneng-meneng mbebani lead time saindhenging organisasi. Investasia khusus ing agregasi cycle-time antar tim kanggo mbukak kendala bareng iki tinimbang ninggalake saben tim ndiagnosis dhewe-dhewe.

**Pamarentah.** Data cycle-time iku piranti sing kuwat lan konkret kanggo mbenerake modernisasi proses marang pemangku kepentingan skeptis, amarga "wektu antre review rata-rata patang dina amarga siji peran persetujuan sing dadi bottleneck" iku kasus sing luwih mbujuk lan spesifik kanggo investasi tinimbang klaim abstrak "proses kita alon."

## Conto

**Perusahaan gedhe.** Pimpinan rekayasa sawijining perusahaan infrastruktur cloud weruh lead time mundhak ing meh saben tim bebarengan. Agregasi cycle-time antar tim mbukak yen wektu antre review, dudu wektu review aktif, iku sebab dominan lan bareng: tim review keamanan pusat sing cilik wis dadi bottleneck amarga jumlah tim sing mbutuhake persetujuane tuwuh luwih cepet tinimbang tim kuwi dhewe. Nggedhekake lan nglatih kolam reviewer bersertifikat keamanan sing luwih amba, tinimbang njaluk tim individu supaya kodhe utawa nguji luwih cepet, ngrampungake bottleneck bareng lan nurunake lead time bali ing sak panggonan sajrone siji kuartal.

**Pamarentah.** Tim layanan digital sawijining pamarentah negara bagian ditekan nyuda lead time, lan wiwitane nanggapi karo njaluk insinyur kerja luwih cepet, naluri sing alami nanging pungkasane ora mbantu. Urai cycle-time nuduhake wektu coding aktif meh ora owah taun-taun; meh kabeh regresi teka saka antrean sing saya gedhe ing tahap review arsitektur wajib sing dienalake wolulas sasi sadurunge minangka ukuran kepatuhan. Tim ngrancang maneh review kuwi dadi proses sing luwih entheng lan bertingkat risiko kanggo owah-owahan risiko kurang, nyuda wektu antre review kanthi akeh nalika njaga kekencengan review lengkap kanggo owah-owahan sing tenan risiko dhuwur.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka urai cycle-time yaiku investasi sing ditargetake lan efektif: organisasi sing ngerti persis tahap endi sing dadi bottleneck bisa ndandani tahap spesifik kuwi tinimbang nyebar upaya tipis ing sak proses kanthi pangarep-arep ana sing mbantu. Conto review keamanan ing ndhuwur iku khas: perbaikan sing ditargetake kanthi persis, nggedhekake siji sumber daya bottleneck tartamtu, ngrampungake masalah saindhenging organisasi luwih murah banget tinimbang inisiatif "nyepetake pangiriman" sing amba lan ora fokus.

Total biaya kepemilikan yaiku upaya instrumentasi kanggo nyathet timestamp tingkat tahap kanthi andal lan disiplin terus-terusan ngaudit wates tahap kanggo drift. Biaya kuwi sepadan amarga alternatife, nebak bottleneck lan mbenerake tahap sing salah, mbuwang upaya rekayasa luwih akeh banget sajrone wektu tinimbang biaya instrumentasi dhewe.

## Anti-pola lan jebakan

- **Nanggapi regresi lead-time tanpa diagnosis cycle-time:** kerep nuntun mbenerake tahap sing salah.
- **Nganggep upaya aktif, dudu wektu antre, iku biaya dominan:** biasane salah; antrean ngungkuli ing umume saluran pangiriman nyata (topik 2.5).
- **Kelewatan bottleneck bareng antar tim kanthi mung mriksa cycle time tim demi tim:** ninggalake perbaikan platform sing dhuwur daya ungkite ora ditemokake.
- **Netepake target lead-time sakabehe sing samar tanpa pitunjuk spesifik tahap:** ndadekake tim nebak ing ngendi kudu fokus.
- **Drift definisi wates tahap:** ngluhurake angka tahap tartamtu tanpa perbaikan nyata.
- **Ngistrumentasi saben tahap rinci sing bisa dibayangake sadurunge ngonfirmasi ana siji sing bottleneck sejati:** mbuwang upaya instrumentasi ing rincian sing durung menehi informasi marang keputusan.

## Model kematangan

- **Tingkat 1, Miwiti:** Cycle time ora diurai babar pisan; tim nebak bottleneck nalika lead time mundur.
- **Tingkat 2, Ngembangake:** Sawetara tim nglacak pewaktu tahap kasar sacara ora resmi, nanging ora ana instrumentasi konsisten utawa perbandingan antar tim.
- **Tingkat 3, Standarisasi:** Wates tahap diinstrumentasi kanthi konsisten saindhenging organisasi, kanthi wektu antre dipisahake saka wektu aktif ing tahap bottleneck dominan.
- **Tingkat 4, Ngatur:** Agregasi cycle-time antar tim aktif mbukak bottleneck bareng; target perbaikan spesifik tahap ngganti tujuan lead-time sakabehe sing samar.
- **Tingkat 5, Orkestrasi:** Data cycle-time langsung ngarahake prioritas investasi platform, lan organisasi bisa nuduhake perbaikan sing ditargetake lan spesifik, kolam review sing dibentangake, saluran bareng sing luwih cepet, sing kanthi kaukur nambah lead time ing akeh tim bebarengan.

## Gagasan kanggo dirembug

1. Apa tahap bottleneck dominan kita saiki, lan sepira yakin kita marang jawaban kuwi?
2. Pira wektu tahap bottleneck kuwi sing wektu antre versus wektu aktif?
3. Apa ana tim kita sing nuduhake bottleneck sing padha, sing nuduhake perbaikan tingkat platform?
4. Kapan pungkasan kita netepake target perbaikan pangiriman spesifik tahap, dudu sakabehe?
5. Apa definisi wates tahap ing piranti kita tau owah tanpa dokumentasi?

## Poin utama

- Cycle time **ngurai flow time** dadi tahap rekayasa, coding, review, testing, deploy, lan iku lapisan diagnostik ing ngisor angka ringkesan kuwi.
- Pisahna **wektu antre saka wektu aktif** ing njero saben tahap; antrean biasane ngungkuli upaya aktif (topik 2.5).
- Goleki **bottleneck bareng ing antarane tim** sadurunge nganggep kalambatan khusus tim; sebab bareng asring dadi kesempatan investasi platform.
- Tetepna **target perbaikan spesifik tahap**, dudu tujuan sakabehe sing samar, supaya tim ngerti persis ing ngendi kudu fokus.
- Wates tahap kena risiko **drift definisi** padha karo flow time dhewe; auditen périodik.
- Topik 2.7 menehi matematika dhasar, hukum Little, kenapa work in process lan cycle time obah bareng.

## Referensi lan bacaan luwih lengkap

- *The Principles of Product Development Flow*, dening Donald G. Reinertsen (teori antrean lan nalar ukuran batch ing ngisor analisis cycle-time).
- *Actionable Agile Metrics for Predictability*, dening Daniel S. Vacanti (pangukuran adhedhasar cycle-time lan alur kanggo pangiriman piranti lunak).
- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (lead time lan hubungane karo kinerja pangiriman).
- *The Goal*, dening Eliyahu M. Goldratt (teori kendala, lan prinsip nemokake lan mbenerake bottleneck sejati tinimbang ngoptimalake ing endi-endi).

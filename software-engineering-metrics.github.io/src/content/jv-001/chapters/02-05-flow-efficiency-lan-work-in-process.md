# 2.5 Flow efficiency lan work in process

## Ringkesan lan motivasi

**Flow efficiency** iku rasio wektu aktif marang total wektu kanggo sawijining karya: yen owah-owahan nggunakake sepuluh jam kanggo aktif dikode, ditinjau, lan diuji, nanging nganggur ing antrean sangang puluh jam total sajrone sak lakune, flow efficiency yaiku 10%. Umume saluran pangiriman piranti lunak, yen diukur kanthi jujur, ana ing antarane 10% lan 25% flow efficiency, sing ngagetake wong sing ngarepake upaya sing dominan. Biaya dominan ing umume sistem pangiriman dudu sepira suwe karya dilakoni, nanging sepira suwe karya nunggu supaya diwiwiti.

**[Work in process](https://en.wikipedia.org/wiki/Work_in_process)** (WIP) iku cacah item sing lagi aktif dikerjakake ing wektu apa wae, ing sak tim utawa sistem, kuantitas padha sing diarani topik 2.4 "flow load." Temuan sing kontra-intuitif ing mburine topik iki, didhukung riset pirang-pirang dekade ing manajemen operasi lan diformalkan kanggo pangiriman piranti lunak liwat kanban lan teori antrean, yaiku mbatesi WIP cenderung *nambah* throughput, ora nyuda, amarga karya sing luwih sithik ing proses bebarengan tegese luwih sithik pindah konteks, antrean luwih cendhak, lan rampung luwih cepet saben item, sanajan krasa kaya nglakoni karya luwih sithik bebarengan kudu ngasilake output luwih sithik sakabehe.

Kanggo tim gedhe, ngerti flow efficiency ngowahi cara mikir meh saben masalah pangiriman saka "wong kudu kerja luwih cepet" dadi "karya kudu nunggu luwih sithik." Pambingkai maneh kuwi penting amarga pambingkaian pisanan ngundang tekanan marang individu, persis jebakan sing diperingatake topik 2.6, dene sing kapindho ngundang panyelidikan menyang struktur antrean, kapasitas review, lan pira karya sing diwiwiti bebarengan, ing kono perbaikan nyata lan lestari biasane manggon. Organisasi enterprise sing ngatur akeh inisiatif bebarengan ing tim bareng utamane cenderung WIP dhuwur lan flow efficiency kurang, amarga miwiti karya anyar tansah krasa kaya kemajuan sanajan meneng-meneng nglambatake kabeh sing wis ana ing proses.

## Prinsip utama

- **Wektu antre, dudu upaya aktif, dominan ing umume saluran pangiriman.** Flow efficiency ing ngisor 25% iku umum, dudu tandha tim rusak.
- **Mbatesi work in process cenderung nambah throughput,** ora nyuda, kanthi nyuda pindah konteks lan nyendhekake antrean.
- **Miwiti karya anyar krasa kaya kemajuan; ngrampungake karya iku sing sejatine ngirim nilai.** Loro iki ora padha, lan organisasi rutin ngemu keliru.
- **WIP dhuwur asring ora katon nganti diukur.** Tim bisa ngatur karya bebarengan luwih akeh banget tinimbang sing disadari saben individu.
- **Iki metrik tingkat sistem, dudu individu.** Nerapake wates WIP kanggo ngukum individu salah maca kabeh inti teknik iki.

## Rekomendasi

### Ukuren flow efficiency sadurunge nganggep upaya iku bottleneck

Itungen rasio wektu aktif marang total wektu kepungkur kanggo conto owah-owahan anyar sing representatif, nggunakake data tahap cycle-time saka topik 2.6. Umume tim sing ngukur iki pisanan kaget karo sepira kurang angkane, lan kagetan kuwi dhewe migunani: ngalihake perhatian saka "kerja luwih atos" menyang "nyuda antrean," sing meh tansah dadi tuas sing luwih produktif.

### Tetepna wates work-in-process eksplisit lan tegakna kanthi katon

Watesi jumlah item sing bisa dikerjakake aktif bebarengan dening tim utawa individu, katon ing papan bareng (papan kanban fisik utawa digital iku implementasi klasik). Nalika wates tekan, tumindak sabanjure tim yaiku mbantu ngrampungake sing wis ana ing proses, dudu miwiti sing anyar. Praktik tunggal iki, dipinjam saka manufaktur lean lan diformalkan ing kanban, iku salah siji perbaikan alur sing paling konsisten efektif kanggo tim piranti lunak, lan biayane meh ora ana kanggo ditrapake.

### Perlakokna wates WIP minangka kendala sistem, dudu kuota individu

Wates WIP ngatur pira karya sing *sistem* (tim, antrean review bareng, lingkungan bareng) duwe ing proses bebarengan, dudu pira sing diidini disentuh siji wong. Nerapake wates minangka kuota kinerja individu, "sampeyan mung entuk duwe rong tiket mbukak," salah nerapake teknik lan ngrisiko persis jinis pangakalan tingkat individu sing diperingatake buku iki ing saindhenge. Wates ana kanggo nglindhungi alur ing sak sistem, lan penegakane kudu dadi norma tim, dudu plafon pribadi.

### Selidikana kenapa karya nganggur, ora mung sepira suwe

Nalika analisis flow efficiency mbukak wektu antre sing dawa, takon kanthi spesifik kenapa: apa karya nunggu amarga reviewer ora ana, amarga lingkungan uji bareng wis dipesen, amarga dependensi marang tim liya durung rampung. Saben kuwi duwe perbaikan beda. Arahan umum "nyuda wektu antre" tanpa panyelidikan spesifik iki cenderung ngasilake tanggapan umum lan ora efektif.

### Waspadai WIP mundhak maneh sawise perbaikan awal

Tim sing kasil ngadopsi wates WIP asring ndeleng ngrusak saka wektu menyang wektu nalika tekanan kanggo miwiti inisiatif anyar bali, "mung sepisan iki, kita kudu miwiti sing urgen iki uga." Anggepen saben pengecualian wates WIP minangka keputusan sengaja lan katon karo alesan sing dinyatakake, dudu penggantian meneng lan rutin, supaya disiplin wates ora meneng-meneng bosok bali menyang kahanan asline.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Ora ana wates WIP | Krasa luwes; ora ana gesekan nalika miwiti karya anyar | Pindah konteks lan antrean meneng-meneng nglambatake kabeh |
| Wates WIP tingkat tim | Nambah throughput lan flow efficiency kanthi kaukur | Mbutuhake disiplin kanggo negakake, utamane ing sangisore tekanan tenggat |
| Kuota WIP tingkat individu | Prasaja dinyatakake | Salah nerapake teknik; ngrisiko pangakalan individu |
| Wates WIP sing ketat lan ora fleksibel | Kauntungan flow-efficiency maksimal | Bisa krasa kaku ing kahanan sing tenan urgen lan luar biasa |

Ketegangan utama yaiku **keluwesan versus alur**. Miwiti karya anyar saben katon urgen krasa responsif, nanging riset flow-efficiency lan WIP konsisten nuduhake yen keluwesan kuwi regane ora bisa ngrampungake apa-apa kanthi cepet, amarga karya bebarengan luwih akeh tegese antrean luwih dawa lan pindah konteks luwih akeh kanggo kabeh sing wis ana ing proses. Selesekna ketegangan kuwi kanthi ngadopsi wates WIP tingkat tim minangka standar, karo proses pengecualian sing sengaja, katon, lan arang kanggo darurat sejati, tinimbang aturan kaku tanpa pengecualian utawa kabeh bebas tanpa wates.

## Pitakon kanggo dirembug karo tim

1. **Pira flow efficiency kita sejatine, diukur saka data cycle-time nyata, lan apa angka kuwi ngagetake kita?** Umume tim durung tau ngitung iki lan nganggep luwih dhuwur tinimbang kasunyatan. Tarik conto owah-owahan anyar lan itungen rasio kanthi jujur sadurunge ngrembug apa wae liyane ing topik iki.

2. **Pira work in process sing kita duwe saiki, ing sak tim, lan apa ana sing ngerti angka kuwi sadurunge diitung?** WIP dhuwur asring ora katon nganti diukur kanthi eksplisit, amarga saben individu mung ndeleng irisane dhewe. Itungen kabeh sing lagi diproses, kalebu karya sing ora ana wong sing nyentuh dina iki.

3. **Yen kita ngadopsi wates WIP, apa sing kudu owah babagan cara kita nanggapi panjalukan urgen anyar?** Pitakon iki mbukak kebiasaan organisasi nyata, miwiti karya anyar kanthi refleks, sing dirancang diselani wates WIP, lan pantes dirembug sadurunge, dudu sawise, nyoba negakake wates.

4. **Nalika karya nganggur ing saluran kita, apa alasan spesifike, lan apa tansah alasan sing padha?** Rasa umum yen "barang-barang nunggu" kurang migunani tinimbang sebab spesifik lan bola-bali: reviewer ora ana, lingkungan bareng wis dipesen, dependensi antar tim. Jenengana pola sejati saka conto anyar sing nyata.

5. **Apa kita tau ngadopsi wates WIP banjur ndeleng ngrusak meneng-meneng liwat pengecualian?** Iki umum banget lan pantes dirembug kanthi jujur: tekanan apa sing nyebabake pengecualian pisanan, lan apa pengecualian dadi normal anyar tanpa ana sing mutusake kanthi eksplisit.

6. **Apa wates WIP ing konteks kita kudu ditrapake ing tingkat individu, tim, utawa sumber daya bareng (kaya antrean review utawa lingkungan uji)?** Bottleneck beda mbutuhake wates ing tingkat beda, lan nerapake wates ing tingkat sing salah, kuota individu tinimbang plafon antrean bareng, bisa salah nerapake kabeh teknik.

## Pandhangan miturut sektor

**Startup.** Kanthi wong sithik, WIP asring kurang kanthi alami amarga ora ana insinyur cukup kanggo miwiti akeh karya bebarengan. Risikone kosok balene: pendiri utawa insinyur utama pribadi ngatur inisiatif bebarengan luwih akeh tinimbang sing disadari, sing pantes diukur sanajan tanpa piranti kanban resmi.

**Usaha cilik.** Papan prasaja sing katon, fisik utawa piranti digital dhasar, kanthi wates kolom eksplisit wis cukup kanggo entuk umume kauntungan tanpa investasi ing piranti metrik alur sing canggih. Miwiti kanthi wates sing longgar lan kencengana alon-alon nalika tim wis kulina karo disiplin kuwi.

**Perusahaan gedhe.** WIP dhuwur utamane umum lan utamane larang ing kene, amarga akeh inisiatif strategis bebarengan saingan kanggo kapasitas rekayasa bareng sing padha, lan miwiti sing anyar tansah katon kaya kemajuan marang sapa wae sing nyponsori. Ndadekake WIP katon ing tingkat portofolio, ora mung tingkat tim, supaya pimpinan bisa ndeleng regane miwiti inisiatif liyane sadurunge ngrampungake sing saiki.

**Pamarentah.** Program pirang-pirang taun asring nglumpukake WIP implisit gedhe banget ing akeh alur kerja, saben sing dibenerake dhewe-dhewe, tanpa visibilitas saindhenging organisasi marang totale. Ngenalake visibilitas WIP tingkat portofolio, sanajan ora resmi, asring dadi argumen paling mbujuk kanggo ngurutake karya tinimbang mbukak kabeh paralel, amarga biaya flow-efficiency saka WIP dhuwur nambah kanthi katon yen wis diukur.

## Conto

**Perusahaan gedhe.** Tim platform sawijining perusahaan layanan keuangan ngatur wolulas inisiatif bebarengan karo mung rolas insinyur, rasio WIP-marang-kapasitas sing ora ana sing sejatine ngitung nganti direktur rekayasa anyar nyuwun kanthi langsung. Flow efficiency ing saindhenging karya tim diukur kurang saka 12%. Tim ngadopsi wates WIP eksplisit siji inisiatif aktif saben rong insinyur, kanthi sengaja ngaso sawetara inisiatif prioritas luwih kurang tinimbang terus nyebar kapasitas tipis. Throughput, diukur minangka inisiatif sing tenan rampung saben kuartal, luwih saka dikali loro sajrone rong kuartal, sanajan tim katon "nglakoni luwih sithik" ing wektu apa wae.

**Pamarentah.** Program transformasi digital sawijining lembaga infrastruktur nasional wis nglumpukake luwih saka patang puluh alur kerja bebarengan ing portofolio, saben duwe sponsor lan pembenaran dhewe, tanpa tampilan tunggal marang total work in process. Review flow-efficiency tingkat program nemokake yen alur kerja median nglampahi kurang saka 15% wektu kepungkure ing pangembangan aktif, sisane nunggu sumber daya bareng: tim review arsitektur pusat sing cilik, lingkungan uji bareng, lan persetujuan antar lembaga. Program ngenalake wates WIP tingkat portofolio eksplisit, ngurutake alur kerja tinimbang mbukak kabeh patang puluh paralel, lan pelacakan lembaga dhewe nuduhake rampung luwih cepet kanthi kaukur kanggo alur kerja sing tetep aktif, sanajan total sing mlaku bebarengan mudhun akeh.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka ngatur flow efficiency lan WIP kanthi sengaja iku kontra-intuitif nanging didokumentasi apik: throughput cenderung munggah, ora mudhun, nalika organisasi nglakoni luwih sithik bebarengan, amarga pindah konteks sing luwih sithik lan antrean sing luwih cendhak tegese saben potongan karya rampung luwih cepet. Conto layanan keuangan ing ndhuwur, throughput sing dikali loro saka nyuda karya bebarengan kanthi sengaja, iku pola umum yen organisasi sejatine ngukur lan tumindak marang flow efficiency, dudu nganggep karya paralel luwih akeh tansah tegese kemajuan luwih akeh.

Total biaya ngadopsi disiplin iki umume organisasional, dudu teknis: papan sing katon, wates WIP sing disepakati, lan disiplin ngomong ora marang miwiti karya anyar nalika wates tekan. Disiplin kuwi luwih angel dijaga tinimbang diadopsi, mula rekomendasi "waspadai WIP mundhak maneh" ing ndhuwur penting kaya adopsi awal dhewe.

## Anti-pola lan jebakan

- **Nganggep upaya aktif dominan ing wektu pangiriman tanpa ngukur flow efficiency:** biasane salah, lan nyasarake upaya perbaikan menyang tuas sing salah.
- **Nerapake wates WIP minangka kuota individu tinimbang kendala sistem:** salah nerapake teknik lan ngrisiko pangakalan individu.
- **Miwiti karya anyar kanthi refleks amarga krasa kaya kemajuan:** kebiasaan inti sing dirancang diselani flow efficiency lan wates WIP.
- **Mbiyarake pengecualian wates WIP dadi rutin lan ora katon:** ngrusak disiplin bali menyang kahanan asline tanpa ana sing mutusake kanthi sengaja.
- **Ngukur WIP mung ing tingkat tim, kelewatan beban kakehan tingkat portofolio:** umum ing organisasi gedhe sing ngatur akeh inisiatif strategis bebarengan.
- **Nganggep angka flow-efficiency sing kurang minangka tandha tim sing ala:** iku umum ing umume saluran pangiriman lan dadi titik wiwitan panyelidikan, dudu putusan.

## Model kematangan

- **Tingkat 1, Miwiti:** Work in process ora dilacak; tim miwiti karya anyar kanthi refleks tanpa visibilitas marang total beban bebarengan.
- **Tingkat 2, Ngembangake:** Sawetara tim nggunakake papan ora resmi, nanging wates WIP ora ditegakake kanthi konsisten lan flow efficiency ora tau diitung.
- **Tingkat 3, Standarisasi:** Tim duwe wates WIP eksplisit lan katon ing tingkat sistem, lan flow efficiency diukur périodik saka data cycle-time nyata.
- **Tingkat 4, Ngatur:** Pengecualian wates WIP dilacak minangka keputusan sengaja lan katon; flow efficiency dipantau kanggo ngrusak saka wektu menyang wektu lan diselidiki yen mudhun.
- **Tingkat 5, Orkestrasi:** WIP katon lan diatur ing tingkat portofolio, ora mung tingkat tim, lan organisasi bisa nuduhake perbaikan throughput tartamtu sing diasilake saka nyuda karya bebarengan kanthi sengaja.

## Gagasan kanggo dirembug

1. Pira flow efficiency kita sejatine, diitung kanthi jujur saka data nyata?
2. Pira work in process sing saiki kita duwe sing durung tau diitung ana wong sadurunge rembugan iki?
3. Apa sing kudu kita tolak kanggo negakake wates WIP sing tenan?
4. Apa alasan paling umum karya nganggur ing saluran kita?
5. Ing ngendi ing organisasi kita WIP tingkat portofolio ora katon lan mbokmenawa kakehan?

## Poin utama

- **Flow efficiency**, rasio wektu aktif marang total wektu, biasane kurang saka 25% ing saluran pangiriman nyata; wektu antre, dudu upaya, sing dominan.
- **Mbatesi work in process cenderung nambah throughput**, ora nyuda, kanthi nyuda pindah konteks lan nyendhekake antrean.
- Trapna **wates WIP minangka kendala sistem**, ora tau minangka kuota individu.
- Selidikana **alasan spesifik** karya nganggur tinimbang ngetokake arahan umum "nyuda wektu antre."
- Waspadai wates WIP **ngrusak liwat pengecualian rutin**; anggepen saben pengecualian minangka keputusan sengaja lan katon.
- Topik 2.4 menehi jeneng kuantitas iki **flow load** lan topik 2.7 ngformalake hubungane minangka hukum Little: work in process padha karo laju rawuh dikali cycle time, kanggo antrean stabil apa wae.

## Referensi lan bacaan luwih lengkap

- *The Principles of Product Development Flow*, dening Donald G. Reinertsen (teori antrean, ukuran batch, lan wates WIP ing pangembangan produk).
- *Kanban: Successful Evolutionary Change for Your Technology Business*, dening David J. Anderson (teks dhasar babagan wates WIP lan alur kanggo tim piranti lunak).
- *Actionable Agile Metrics for Predictability*, dening Daniel S. Vacanti (pangukuran flow efficiency lan prakiraan adhedhasar alur).
- *The Goal*, dening Eliyahu M. Goldratt (teori kendala lan hubungan kontra-intuitif antarane kesibukan lokal lan throughput sistem).

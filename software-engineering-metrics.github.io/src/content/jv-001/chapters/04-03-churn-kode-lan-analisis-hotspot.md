# 4.3 Churn kode lan analisis hotspot

## Ringkesan lan motivasi

**Churn kode** ngukur sepira kerep file utawa modul owah ing wektu, baris sing ditambahake, diowahi, lan dibusak ing commit berturut-turut. Piyambak, churn iku sinyal sing rada lemah: sawetara file owah kerep amarga lagi dikembangake kanthi aktif lan sehat, lan sawetara arang owah amarga stabil lan bener, dudu amarga dilalekake. Daya diagnostik sejati pendekatan topik iki teka saka nggabungake churn karo kompleksitas (topik 4.1): file sing kerep diowahi lan banget kompleks, **hotspot**, ora proporsional kemungkinan dadi sumber cacat lan beban kanggo kacepetan tim, lan riset empiris mbuktekake iki kanthi konsisten ing akeh basis kode lan organisasi.

**Analisis hotspot**, dipopulerake dening karya Adam Tornhill babagan analitik piranti lunak, utamane berharga amarga ora butuh survei manual utawa pertimbangan subyektif kanggo nemokake targete. Riwayat [version control](https://en.wikipedia.org/wiki/Version_control) wis ngemot kabeh sing dibutuhake kanggo ngitung churn lan, digabung karo piranti analisis statis, kompleksitas, kanggo saben file ing basis kode kanthi otomatis. Iki ngidini tim utawa organisasi ngidentifikasi, nganggo bukti nyata tinimbang anekdot utawa keluhan paling banter ing retrospektif, persis bagean cilik saka basis kode endi sing pantes perhatian refactoring dhisik.

Kanggo tim gedhe, analisis hotspot ngrampungake masalah alokasi sejati: basis kode kanthi atusan ewu baris duwe kode luwih akeh tinimbang sing bisa dibayar tim kanggo direfaktor kanthi lengkap, lan intuisi babagan ing ngendi masalah paling ala manggon asring salah, dimiringake dening sapa sing paling bubar sambat utawa file endi sing kebeneran ora disenengi insinyur senior. Organisasi enterprise lan pamarentah sing ngatur basis kode gedhe lan urip suwe gumantung marang prioritas adhedhasar data iki kanggo ngarahake anggaran refactoring sing tenan langka menyang kode sing bakal ngasilake bali paling gedhe.

## Prinsip utama

- **Churn piyambak iku sinyal lemah; churn digabung karo kompleksitas iku kuwat.** Kombinasi, dudu salah siji metrik piyambak, sing ngidentifikasi hotspot sejati.
- **Analisis hotspot ora butuh survei manual.** Riwayat version control wis ngemot kabeh sing dibutuhake kanggo ngitung kanthi otomatis.
- **Hotspot iku sinyal prioritas, dudu putusan otomatis.** Pertimbangan manungsa isih dibutuhake kanggo mutusake tindakan apa sing pantes kanggo hotspot tartamtu.
- **Owah-owahan sing kerep ora ala dhewe.** Sawetara churn nggambarake pangembangan aktif lan sehat tinimbang masalah kualitas.
- **Analisis iki skala persis ing ngendi intuisi gagal**: ing basis kode gedhe sing kegedhen kanggo disurvei lan diprioritasake dening individu kanthi rasa piyambak.

## Rekomendasi

### Itungen churn lan kompleksitas bebarengan, lan ringkaten miturut kombinasine

Ekstrak frekuensi owah-owahan saben file saka riwayat version control sajrone jendela sing bermakna, biasane nem sasi nganti setaun, lan pasangna karo ukuran kompleksitas (topik 4.1) kanggo file sing padha. Ringkaten file miturut kombinasi, umume produk churn lan kompleksitas, tinimbang miturut salah siji metrik piyambak, amarga kombinasi iki sing digandhengake riset dhasar kanthi konsisten karo laju cacat lan biaya pangreksan sing dhuwur.

### Selidikana hotspot paling dhuwur nganggo pertimbangan manungsa sadurunge tumindak

Dhaptar hotspot sing diringkat ngidentifikasi calon kanggo perhatian, dudu dhaptar tindakan otomatis. Kanggo saben hotspot paling dhuwurmu, selidikana nganggo mripat manungsa: apa iki kode sing tenan dirancang ala sing butuh refactoring, utawa file sing sah butuh owah-owahan kerep amarga manggon ing tengah logika bisnis sing aktif lan berkembang, ing kasus kuwi prioritas bisa luwih apik tes sing luwih apik utawa dokumentasi sing luwih cetha tinimbang nulis ulang struktural. Iki nyerupai pembedaan kompleksitas esensial-versus-kebetulan topik 4.1, ditrapake ing kene marang sinyal churn-kompleksitas gabungan.

### Cek silang hotspot marang data insiden lan cacat

Ing ngendi ana, priksa apa hotspot sing diidentifikasi gegandhengan karo insiden produksi sejati (topik 6.2) utawa data defect-escape (topik 5.1). Korelasi kuwat nvalidasi analisis hotspot minangka tenan prediktif kanggo basis kodemu spesifik lan nguwatake kasus bisnis kanggo tumindak marang; korelasi lemah utawa ora ana nuduhake salah siji masalah kualitas data utawa yen churn lan kompleksitas ora, ing konteksmu tartamtu, kombinasi sinyal sing bener kanggo prioritas.

### Lacaken tren hotspot ing analisis berturut-turut, ora mung siji potret

Lakokna maneh analisis hotspot périodik, kuartalan iku umum, lan lacaken apa hotspot sing sadurunge diidentifikasi saya apik, saya ala, utawa wis rampung, lan apa sing anyar muncul. Hotspot sing tetep ing pirang-pirang siklus analisis sanajan wis ditandhani bola-bali nuduhake salah siji yen upaya remediasi durung sejatine ditrapake utawa yen upaya remediasi sadurunge ora ngatasi masalah dhasar sing nyata.

### Gunakna data hotspot kanggo menehi informasi, dudu ngganti, rembugan prioritas tingkat tim

Presentasekna analisis hotspot minangka bukti ing rembugan prioritas, dudu minangka mandat otomatis sing ngalahake pertimbangan kontekstual tim dhewe babagan apa sing paling penting saiki. Tim bisa duwe alesan sing apik lan sah kanggo nurunake prioritas hotspot sing wis dingerteni kanggo sementara, nulis ulang sing wis direncanakake ing mbesuk ndadekake refactoring incremental dadi upaya sing kebuwang, umpamane, lan analisis kudu menehi informasi marang rembugan kuwi, dudu ngganti.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Prioritas adhedhasar intuisi | Cepet, ora butuh piranti, nggunakake pengetahuan kontekstual tim | Dimiringake dening kebaruan, preferensi pribadi, lan sapa sing paling banter sambat |
| Churn piyambak | Prasaja diitung | Sinyal lemah piyambak; owah-owahan kerep ora ala dhewe |
| Churn digabung karo kompleksitas (analisis hotspot) | Kuwat, adhedhasar bukti, otomatis saka data sing ana | Mbutuhake nggabung rong sumber data lan nafsirake asil nganggo pertimbangan |
| Analisis hotspot dicek silang karo data insiden | Bukti paling kuwat lan divalidasi kanggo prioritas | Mbutuhake sambungan insiden-menyang-kode sing andal, sing ora dimiliki saben organisasi |

Ketegangan utama yaiku **bukti versus konteks**. Analisis hotspot nyedhiyakake bukti obyektif lan bisa diskala sing ora bisa ditandhingi prioritas adhedhasar intuisi ing ukuran basis kode gedhe, ora kenal, utawa urip suwe, nanging kurang pertimbangan kontekstual sing dimiliki tim babagan kenapa hotspot tartamtu penting, utawa ora, saiki. Selesekna ketegangan kuwi kanthi nganggep analisis hotspot minangka dhasar bukti kanggo rembugan prioritas, digabung karo, ora tau ngganti, pertimbangan kontekstual tim dhewe babagan wektu lan kompromi.

## Pitakon kanggo dirembug karo tim

1. **Apa lima hotspot paling dhuwur kita, diringkat miturut churn lan kompleksitas gabungan, lan apa peringkat kuwi bakal cocog karo intuisi tim kita babagan ing ngendi masalah paling ala manggon?** Lakokna analisis lan bandhingna asile karo sing bakal ditebak timmu sadurunge ndeleng data; ora cocog asring dadi temuan paling berharga.

2. **Apa hotspot sing diidentifikasi kita gegandhengan karo insiden produksi sejati utawa data defect-escape?** Yen sampeyan duwe data kanggo mriksa iki, lakokna langsung; yen ora, celah kuwi dhewe pantes dijenengake minangka perkara kanggo dibangun.

3. **Kanggo hotspot paling dhuwur kita saiki, apa masalah ing ngisor kompleksitas esensial sing sah butuh owah-owahan kerep, utawa kompleksitas kebetulan sing bisa tenan didandani refactor?** Telusuri file bareng-bareng lan gawe pertimbangan iki kanthi eksplisit tinimbang nganggep salah siji jawaban.

4. **Apa hotspot sing sadurunge diidentifikasi tetep ing pirang-pirang siklus analisis sanajan wis ditandhani?** Yen ya, selidikana kanthi jujur kenapa: remediasi ora tau sejatine dicoba, utawa upaya sadurunge ora ngatasi sebab dhasar sing nyata.

5. **Apa saiki kita ngprioritasake karya refactoring adhedhasar bukti, utawa adhedhasar sapa sing paling bubar utawa paling banter sambat?** Jujura babagan proses prioritas nyata timmu saiki lan kepriye dibandhingake karo apa sing disaranake analisis hotspot adhedhasar bukti.

6. **Apa regane kanggo kita, ing laju cacat utawa perlambatan pangiriman, yen ninggalake hotspot paling dhuwur kita saiki ora ditangani setaun maneh?** Pitakon iki meksa prakiraan biaya konkret sing bisa dadi jangkar keputusan prioritas, tinimbang ninggalake hotspot minangka kuwatir abstrak lan gampang diturunake prioritase.

## Pandhangan miturut sektor

**Startup.** Analisis hotspot resmi biasane ora perlu karo basis kode cilik lan enom sing kabeh tim isih nyekel bareng ing sirahe. Teknik iki dadi berharga khusus sawise basis kode tuwuh ngluwihi ukuran ing ngendi individu apa wae bisa andal ngidentifikasi area paling ala saka memori piyambak, asring ing sawetara panggonan ing setaun utawa rong taun pisanan pertumbuhan terus-terusan.

**Usaha cilik.** Piranti gratis utawa murah bisa ngekstrak data churn langsung saka riwayat version control sing wis ana kanthi persiapan minimal; gabungna karo data kompleksitas apa wae sing wis dilaporake linter utawa piranti analisis statis sing ana, tinimbang nandur modal ing piranti lunak analisis-hotspot komersial khusus ing skala iki.

**Perusahaan gedhe.** Analisis hotspot iku panggonan prioritas adhedhasar bukti entuk bali paling akeh, amarga intuisi tenan gagal ing skala basis kode sing ngliputi atusan layanan lan ewonan file. Investasia nglakokake analisis iki kanthi rutin ing sak basis kode lan cek silang marang data insiden kanggo mbangun kasus sing divalidasi lan bisa dipertahanake kanggo investasi refactoring.

**Pamarentah.** Sistem urip suwe, kadhang wis pirang-pirang dasawarsa, cocog banget kanggo analisis hotspot, amarga riwayat version control sing diklumpukake nyedhiyakake sinyal jangka dawa sing sugih babagan bagean sistem endi sing tenan bermasalah ing wektu. Pendekatan adhedhasar bukti iki uga dadi piranti sing mbujuk lan konkret kanggo mbenerake investasi modernisasi marang pemangku kepentingan sing butuh luwih saka pendapat ora resmi insinyur kanggo nyetujoni pendanaan.

## Conto

**Perusahaan gedhe.** Platform pamrosesan klaim sawijining perusahaan asuransi, ngliputi luwih saka rong yuta baris kode ing puluhan layanan, wis nglumpukake pirang-pirang taun keluhan ora resmi babagan "modul validasi-klaim" sing bermasalah, nanging ora ana prioritas resmi sing tau ngetutake saka keluhan kuwi. Analisis hotspot sing nggabung nem sasi data churn karo skor kompleksitas ngidentifikasi file sing sakabehe beda, utilitas konversi-mata-uang bareng sing kakubur jero ing dependensi sing arang dirembug, minangka hotspot paling dhuwur sejati, sing ora tau muncul ing keluhan retrospektif apa wae. Cek silang karo data insiden ngonfirmasi utilitas iki kalebu ing bagean ora proporsional saka cacat itungan-finansial sajrone taun sadurunge, lan refactor sing ditargetake kanggo utilitas spesifik kuwi, tinimbang modul sing kabeh wong wis ora resmi disalahake, ngasilake pangurangan insiden sing gegandhengan kanthi kaukur sajrone kuartal sabanjure.

**Pamarentah.** Sistem lisensi sawijining lembaga kendaraan bermotor negara bagian sing wis pirang-pirang dasawarsa ngalami analisis hotspot minangka bagean saka kasus bisnis modernisasi. Analisis ngidentifikasi klompok cilik file, makili kurang saka 3% total basis kode, sing tanggung jawab marang bagean ora proporsional saka churn lan kompleksitas, lan cek silang karo log insiden lembaga nuduhake klompok sing padha kalebu meh 40% kabeh cacat sistem sing dilaporake sajrone telung taun sadurunge. Temuan konkret lan adhedhasar bukti iki, luwih mbujuk banget tinimbang klaim umum yen "sistem wis tuwa lan butuh modernisasi," dadi pusat panjaluk anggaran sing kasil kanggo upaya modernisasi incremental lan ditargetake sing fokus khusus ing klompok kuwi tinimbang panggantos sistem lengkap sing luwih larang banget.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka analisis hotspot yaiku investasi sing ditargetake lan adhedhasar bukti: loro conto ing ndhuwur nuduhake kasus ing ngendi analisis resmi ngalihake perhatian refactoring saka ing ngendi keluhan ora resmi wis fokus menyang ing ngendi data sejatine nuduhake masalah manggon, ngasilake bali sing luwih apik kanthi kaukur tinimbang investasi sing ora ditargetake utawa didorong intuisi.

Total biaya kepemilikan kurang, amarga data churn teka langsung saka riwayat version control sing wis ana lan data kompleksitas biasane wis kasedhiya saka piranti analisis statis (topik 4.4); investasi utama yaiku upaya analisis périodik lan wektu pertimbangan manungsa kanggo nafsirake asil lan mutusake tindakan apa sing pantes kanggo saben hotspot sing diidentifikasi.

## Anti-pola lan jebakan

- **Nggunakake churn piyambak tanpa kompleksitas:** sinyal lemah piyambak sing bisa nandhani kode sehat lan dikembangake kanthi aktif minangka positif palsu.
- **Nganggep peringkat hotspot minangka dhaptar tindakan otomatis tanpa pertimbangan manungsa:** kelewatan pembedaan esensial-versus-kebetulan sing nemtokake respon sing bener.
- **Ngprioritasake refactoring adhedhasar keluhan paling banter tinimbang bukti:** asring ngarahake upaya salah arah saka ing ngendi data sejatine nuduhake masalah manggon.
- **Ora tau cek silang hotspot marang data insiden utawa cacat:** kelewatan langkah validasi sing nguwatake kasus kanggo tumindak marang analisis.
- **Nglakokake analisis sepisan lan ora tau mbaleni:** kelewatan apa upaya remediasi sejatine kerja ing wektu.
- **Ora nggatekake hotspot sing tetep ditandhani tanpa nyelidiki kenapa remediasi ora nempel:** mbuwang nilai diagnostik analisis bola-bali.

## Model kematangan

- **Tingkat 1, Miwiti:** Prioritas refactoring ditetepake dening intuisi utawa volume keluhan, tanpa data churn utawa kompleksitas sing menehi informasi marang keputusan.
- **Tingkat 2, Ngembangake:** Sawetara tim sacara ora resmi mriksa data churn utawa kompleksitas, nanging ora ana praktik analisis hotspot saindhenging organisasi sing konsisten.
- **Tingkat 3, Standarisasi:** Analisis hotspot sing nggabung churn lan kompleksitas mlaku kanthi rutin lan konsisten menehi informasi marang prioritas refactoring saindhenging organisasi.
- **Tingkat 4, Ngatur:** Hotspot dicek silang marang data insiden lan cacat kanggo nvalidasi analisis, lan tren ing siklus berturut-turut dilacak kanthi aktif.
- **Tingkat 5, Orkestrasi:** Organisasi bisa nuduhake perbaikan laju cacat utawa pangiriman sing spesifik lan kaukur saka investasi refactoring sing diinformasikake hotspot, lan analisis iku input rutin lan dipercaya kanggo keputusan investasi rekayasa.

## Gagasan kanggo dirembug

1. Kaya apa dhaptar hotspot paling dhuwur kita yen kita nglakokake analisis iki dina iki?
2. Apa dhaptar kuwi bakal cocog, utawa bertentangan, karo rasa ora resmi tim kita saiki babagan area masalah paling ala?
3. Apa kita duwe data kanggo cek silang hotspot marang insiden sejati?
4. Apa area masalah sing wis dingerteni tetep sanajan wis ana upaya sadurunge kanggo mbenerake, lan kenapa?
5. Apa regane kanggo kita yen ninggalake hotspot paling dhuwur kita saiki ora ditangani setaun maneh?

## Poin utama

- **Churn digabung karo kompleksitas** ngidentifikasi hotspot sejati luwih andal banget tinimbang salah siji metrik piyambak.
- Analisis hotspot **ora butuh survei manual**; bisa diitung kanthi otomatis saka data version control lan analisis statis sing wis ana.
- Perlakokna peringkat hotspot minangka **bukti kanggo prioritas**, dudu putusan otomatis; pertimbangan manungsa isih dibutuhake.
- **Cek silang hotspot marang data insiden lan cacat** kanggo nvalidasi analisis lan nguwatake kasus kanggo tumindak marang.
- Lacaken hotspot **ing siklus analisis berturut-turut** kanggo ngonfirmasi remediasi sejatine kerja, ora mung sepisan minangka potret.

## Referensi lan bacaan luwih lengkap

- *Your Code as a Crime Scene*, dening Adam Tornhill (teks dhasar babagan analisis hotspot sing nggabung churn lan kompleksitas saka data version control).
- *Software Design X-Rays*, dening Adam Tornhill (teknik luwih lanjut kanggo analisis kode prilaku nggunakake riwayat version control).
- Nagappan, Nachiappan, lan Thomas Ball, "Use of Relative Code Churn Measures to Predict System Defect Density," *ICSE* (2005): riset empiris babagan hubungan antarane churn lan kepadatan cacat.
- *Refactoring: Improving the Design of Existing Code*, dening Martin Fowler (teknik kanggo ngatasi kompleksitas kebetulan sawise diidentifikasi).

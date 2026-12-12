# 5.1 Laju cacat sing lolos lan kualitas sing lolos

## Ringkesan lan motivasi

**Laju cacat sing lolos** ngukur cacat sing tekan produksi lan mengaruhi pangguna nyata, beda karo cacat sing kecekel luwih awal liwat tes, code review, utawa analisis statis, kabeh dibahas ing Bagian 4 buku iki. Pembedaan iki penting banget: cacat sing kecekel ing code review butuh sawetara menit kanggo didandani lan ora ana pangguna sing tau ndeleng; cacat sing padha, yen lolos menyang produksi, bisa regane pirang-pirang jam tanggapan insiden, cilaka pelanggan nyata, lan kapercayan sing kaukur mudhun. Metrik iki, kanthi nyata, minangka kartu skor pungkasan kanggo kabeh sing dibahas Bagian 4, amarga laju cacat lolos sing mundhak sanajan metrik kualitas internal kuwat (kompleksitas, cakupan, analisis statis) biasane tegese sinyal internal kuwi ora sejatine nyekel mode gagal sing penting kanggo pangguna nyata.

Topik iki nganggep cacat sing lolos kanthi keseriusan sing pantes biayane nalika nolak godaan nganggep cacah mentah minangka papan skor prasaja. Ora kabeh cacat padha: salah ketik ing teks bantuan sing arang dideleng lan bug korupsi data ing sistem transaksi finansial loro-lorone, sacara teknis, cacat sing lolos, lan nganggep padha ngasilake metrik sing salah ngrame banget kanggo ditindakake utawa, luwih ala, aktif nyasarake babagan ing ngendi risiko sejati manggon. Rekomendasi inti topik iki, pelacakan kabobot keparahan kanthi ati-ati marang cara cacat diklasifikasi, ditujokake langsung marang masalah kuwi.

Kanggo tim gedhe, laju cacat sing lolos iku salah siji jembatan paling cetha antarane metrik rekayasa internal buku iki lan jagat sing madhep pelanggan sing dipeduleni Bagian 5 sakabehe. Organisasi enterprise nggunakake kanggo mbenerake investasi ing praktik tes lan review saka Bagian 4; organisasi pamarentah, ing ngendi cacat sing lolos bisa tegese itungan tunjangan sing salah utawa interaksi layanan publik sing gagal, nganggepe minangka ukuran langsung kapercayan publik lan paparan hukum, dudu mung statistik rekayasa internal.

## Prinsip utama

- **Laju cacat sing lolos iku kartu skor pungkasan kanggo praktik kualitas internal.** Laju sing mundhak sanajan metrik Bagian 4 kuwat tegese metrik kuwi ora nyekel apa sing penting.
- **Keparahan luwih penting tinimbang cacah mentah.** Bobotana cacat miturut dampak pelanggan utawa bisnis sejati, ora nganggep saben lolos padha.
- **Konsistensi klasifikasi iku penting.** Rong tim sing ngklasifikasi keparahan kanthi beda ngasilake angka sing ora bisa dibandhingake kanthi adil.
- **Metrik iki kena definition gaming**, persis kaya change failure rate (topik 2.10): nyepitake apa sing dietung "cacat" ngluhurake angka tanpa nyuda cilaka pelanggan sejati.
- **Kategorisasi sebab dhasar ngowahi cacah dadi piranti diagnostik.** Ngerti *kenapa* cacat lolos luwih bisa ditindakake tinimbang ngerti mung pira.

## Rekomendasi

### Bobotana cacat sing lolos miturut keparahan, nggunakake skala sing konsisten lan didokumentasi

Klasifikasikna saben cacat sing lolos nggunakake skala keparahan tetep (umume kritis, mayor, minor, utawa padha-padhane sing nganggo angka) adhedhasar dampak pelanggan utawa bisnis sejati: kelangan utawa korupsi data, paparan keamanan, lan fitur sing ora kasedhiya babar pisan ana ing ndhuwur; masalah kosmetik tanpa dampak fungsional ana ing ngisor. Lacaken tren kabobot keparahan, ora mung cacah mentah, supaya lonjakan masalah minor ora kanthi visual nutupi kenaikan kritis sing luwih cilik nanging luwih akeh akibate.

### Standarisasikna kriteria klasifikasi ing antarane tim

Tim sing beda sing ditinggalake ngklasifikasi keparahan mandhiri bakal ngambang menyang standar sing beda, sawetara konservatif, sawetara longgar, ndadekake perbandingan antar tim ora bermakna lan, luwih ala, nggawe insentif ngklasifikasi kanthi murah-murah mudhun supaya angka tim dhewe katon luwih apik (varian definition gaming topik 1.2). Publikasikna kriteria klasifikasi sing cetha lan adhedhasar conto, lan périodik audit conto klasifikasi ing antarane tim kanggo mriksa konsistensi.

### Lacaken [sebab dhasar](https://en.wikipedia.org/wiki/Root_cause_analysis), ora mung cacah lan keparahan

Kanggo saben cacat sing lolos, cathet kenapa lolos: celah tes, kasus pinggir sing kelewatan ing syarat, beda lingkungan antarane staging lan produksi, review sing kelewatan masalah. Agregatna data sebab dhasar iki ing wektu kanggo nemokake pola sistemik; yen kategori spesifik (umpamane cacat beda-lingkungan) ndominasi lolosmu, kuwi nuduhake langsung celah proses spesifik sing bisa didandani tinimbang ajakan umum samar kanggo "nyoba luwih akeh."

### Sambungna cacat sing lolos bali menyang sinyal kualitas internal asale

Ing ngendi bisa, lacaken cacat sing lolos bali menyang area kode asale lan priksa apa area kuwi nuduhake tandha peringatan ing metrik Bagian 4: apa hotspot kompleksitas (topik 4.1, topik 4.3), apa duwe laju mateni mutasi kurang (topik 4.2), apa analisis statis nandhani apa wae ing cedhake (topik 4.4). Sambungan iki sing nvalidasi apa metrik kualitas internalmu sejatine prediktif kanggo cacat sing madhep pelanggan nyata, utawa apa ngukur perkara sing ora, ing konteksmu spesifik, gegandhengan karo apa sing sejatine dialami pelanggan.

### Jaga supaya klasifikasi cacat ora dadi latihan nyalahake

Bingkaikna analisis sebab dhasar cacat kanthi eksplisit minangka pitakon sistem, miturut pambingkaian diagnostik topik 1.1, dudu latihan nyalahake individu. Tim sing wedi disalahake kanggo cacat sing lolos duwe insentif kuwat kanggo nglaporake kurang, salah ngklasifikasi mudhun, utawa nolak analisis sebab dhasar sing tuntas, kabeh ngrusak data sing dadi gumantungan topik iki. Praktik postmortem tanpa nyalahake, dibahas luwih jero ing topik 6.2, langsung ditrapake ing kene.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Cacah cacat lolos mentah | Prasaja dilaporake | Nganggep salah ketik lan bug korupsi data padha; ngrame lan nyasarake |
| Pelacakan kabobot keparahan | Nggambarake dampak pelanggan sejati kanthi luwih akurat | Mbutuhake klasifikasi sing konsisten lan disiplin |
| Standar klasifikasi mandhiri saben tim | Luwes, koordinasi kurang | Ngasilake angka sing ora bisa dibandhingake antar tim; ngundang drift longgar |
| Klasifikasi standar lan diaudit | Adil, bisa dibandhingake, nolak gaming | Mbutuhake tata kelola terus-terusan lan upaya audit périodik |

Ketegangan utama yaiku **keluwesan lokal versus kemampuan dibandhingake antar tim**. Ngidini saben tim ngklasifikasi keparahan cacat kanthi cara apa wae sing cocog konteks dhewe luwih prasaja diimplementasekake nanging ngasilake angka sing ora bisa dibandhingake utawa diagregasi kanthi adil ing tingkat organisasi, lan nggawe insentif meneng-meneng kanggo tim ngklasifikasi murah-murah kanggo nglindhungi metrik dhewe. Selesekna ketegangan kuwi kanthi nandur modal ing kriteria klasifikasi sing standar lan didokumentasi lan audit antar tim périodik, nganggep iki karya tata kelola (topik 1.4) sing pantes investasi amarga sepira langsung metrik iki nyambung karo dampak pelanggan sejati.

## Pitakon kanggo dirembug karo tim

1. **Apa kita nglacak cacat sing lolos miturut keparahan, utawa cacah mentah nganggep masalah kosmetik minor padha karo masalah data kritis?** Tarik dashboard sejatimu lan priksa; yen pembobotan keparahan durung ana, iki owah-owahan paling dhuwur nilaine sing disaranake topik iki.

2. **Apa rong tim beda bakal ngklasifikasi keparahan cacat sing padha kanthi cara sing padha, utawa klasifikasi wis ngambang ing antarane organisasi?** Pilih cacat nyata, ambigu saka jaman kepungkur lan jaluken wakil saka rong tim beda ngklasifikasi kanthi mandhiri; bandhingna asile kanthi jujur.

3. **Apa sebab dhasar paling umum kanggo cacat sing lolos, lan apa proses saiki sejatine ngatasi, utawa kita mung terus nanggapi insiden individu nalika kedadeyan?** Agregatna data sebab dhasarmu sajrone sawetara sasi kepungkur lan goleki pola dominan.

4. **Apa cacat sing lolos kita wis dilacak bali menyang area sing metrik kualitas internal kita (kompleksitas, cakupan, analisis statis) wis nandhani minangka beresiko?** Sambungan iki nvalidasi apa metrik Bagian 4mu tenan prediktif ing konteksmu spesifik, utawa kelewatan mode gagal sing sejatine penting.

5. **Apa proses klasifikasi cacat kita rumangsa aman, utawa insinyur wedi disalahake nalika nglaporake utawa ngklasifikasi cacat sing gegandhengan karo dheweke?** Budaya sing gampang nyalahake sacara sistematis ngrusak data iki liwat laporan kurang lan klasifikasi longgar; jujura babagan budayamu saiki ing kene.

6. **Apa laju cacat sing lolos kita tau apik kanthi curiga cepet tanpa owah-owahan sing cocog ing praktik tes utawa review?** Kaya change failure rate (topik 2.10), iki tandha paling cetha yen kriteria klasifikasi, dudu risiko nyata, sing pindah.

## Pandhangan miturut sektor

**Startup.** Klasifikasi keparahan resmi asring ora perlu karo volume cacat sithik lan tim cilik sing bisa mbahas saben siji langsung. Kebiasaan sing pantes diadopsi awal yaiku mung nglacak cacat kanthi konsisten saka wiwitan, sanajan ora resmi, supaya data historis ana nalika tim wis cukup gedhe kanggo butuh analisis sing luwih resmi.

**Usaha cilik.** Skala keparahan prasaja lan bareng, sanajan mung telung tingkat (kritis, mayor, minor), ditrapake kanthi konsisten dening sapa wae sing nangani dhukungan lan triase bug, nangkep umume nilai topik iki tanpa butuh piranti canggih utawa fungsi kualitas khusus.

**Perusahaan gedhe.** Konsistensi klasifikasi antar tim iku investasi daya ungkit paling dhuwur ing kene, amarga standar sing ora konsisten ing puluhan tim ndadekake perbandingan kualitas saindhenging organisasi ora bermakna. Investasia ing kriteria klasifikasi sing didokumentasi lan adhedhasar conto lan audit périodik, lan sambungna cacat sing lolos kanthi sistematis bali menyang sinyal kualitas internal Bagian 4 kanggo nvalidasi sinyal endi sing sejatine prediktif kanggo organisasimu.

**Pamarentah.** Cacat sing lolos ing sistem sing madhep publik utawa ngitung tunjangan nggawa bobot hukum lan kapercayan publik ngluwihi biaya rekayasane. Perlakokna klasifikasi keparahan kanthi ketatan khusus kanggo cacat sing mengaruhi layanan sing madhep warga, lan siyapa supaya keputusan klasifikasi bisa ngadhepi pengawasan njaba, sing dadi argumen kuwat kanggo kriteria sing didokumentasi, diaudit, lan konsisten tinimbang pertimbangan ad hoc.

## Conto

**Perusahaan gedhe.** Cacah cacat sing lolos sawijining perusahaan piranti lunak langganan wis mundhak sajrone rong kuartal, lan kuwatir awal fokus ing angka mentah. Analisis kabobot keparahan nuduhake yen kenaikan meh kabeh ing masalah minor lan kosmetik, bertepatan karo desain ulang UI anyar, nalika cacat kritis lan mayor sejatine mudhun rada sajrone periode sing padha. Analisis sebab dhasar lonjakan masalah minor nuduhake celah ing tes visual-regression khusus kanggo komponen UI anyar, perbaikan sing ditargetake lan murah sing bakal kelewatan babar pisan yen tim nanggapi cacah mentah sing ora dibobot minangka krisis kualitas sing ora dibedakake.

**Pamarentah.** Sistem itungan tunjangan sawijining lembaga pengangguran negara bagian duwe cacat sing lolos sing salah nolak persentase cilik klaim sing sejatine layak sajrone pirang-pirang sasi sadurunge diketemokake. Investigasi sebab dhasar nemokake cacat asale saka area kode sing sadurunge ditandhani minangka hotspot kompleksitas (topik 4.1, topik 4.3) ing review kualitas internal wolulas sasi sadurunge, nanging hotspot ora tau diprioritasake kanggo remediasi amarga durung ana cacat sing kedadeyan kanggo ndadekake risiko konkret. Proses sing wis direvisi lembaga saiki kanthi eksplisit mbobot area sing ditandhani hotspot luwih dhuwur ing prioritas tes lan review khusus amarga sambungan sing kabuktekake lan tervalidasi iki antarane sinyal kompleksitas internal lan risiko cacat sing lolos sejati.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka nglacak laju cacat sing lolos kanthi ketat, kanthi pembobotan keparahan lan analisis sebab dhasar, yaiku kemampuan ngarahake investasi kualitas menyang ngendi bakal sejatine nyuda cilaka sing madhep pelanggan, tinimbang nanggapi cacah sing ora dibedakake sing nyampur masalah sepele lan abot tanpa pembedaan. Conto piranti lunak langganan ing ndhuwur nuduhake iki kanthi cetha: reaksi cacah-mentah bakal micu inisiatif kualitas sing amba lan ora fokus, nalika tanggapan kabobot-keparahan lan diinformasikake sebab-dhasar ngidentifikasi perbaikan spesifik, murah, lan ditargetake.

Total biaya kepemilikan kalebu disiplin klasifikasi (kriteria konsisten, audit périodik) lan upaya pelacakan sebab dhasar, loro-lorone utamane investasi proses tinimbang biaya piranti. Investasi kuwi mbayar dhewe langsung ing biaya cilaka pelanggan lan tanggapan insiden sing dihindari kanthi ngarahake upaya kualitas menyang sumber risiko cacat lolos sing nyata lan tervalidasi.

## Anti-pola lan jebakan

- **Nganggep cacah cacat mentah minangka metrik:** nyampur masalah sepele lan abot lan nutupi sinyal sejati.
- **Klasifikasi keparahan sing ora konsisten ing antarane tim:** ndadekake perbandingan antar tim ora bermakna lan ngundang drift klasifikasi longgar.
- **Ora ana pelacakan sebab dhasar:** ngowahi cacah dadi angka tanpa nilai diagnostik, ninggalake pola sistemik ora katon.
- **Budaya pelaporan sing gampang nyalahake:** ngrusak data liwat laporan kurang lan klasifikasi longgar, persis risiko paparan insentif sing diperingatake topik 1.2.
- **Ora tau nyambungake cacat sing lolos bali menyang sinyal kualitas internal:** kelewatan kesempatan nvalidasi, utawa nginvalidasi, metrik prediktif Bagian 4 nglawan asil nyata.
- **Perbaikan sing curiga cepet tanpa owah-owahan proses ing mburine:** tandha paling cetha yen kriteria klasifikasi, dudu risiko nyata, sing owah.

## Model kematangan

- **Tingkat 1, Miwiti:** Cacat sing lolos dilacak, yen ana, minangka cacah mentah tanpa pembobotan keparahan utawa analisis sebab dhasar.
- **Tingkat 2, Ngembangake:** Sawetara klasifikasi keparahan ana, nanging standar beda ing antarane tim lan pelacakan sebab dhasar ora konsisten.
- **Tingkat 3, Standarisasi:** Klasifikasi keparahan distandarisasi lan didokumentasi saindhenging organisasi, kanthi kategorisasi sebab dhasar ditrapake kanthi konsisten.
- **Tingkat 4, Ngatur:** Cacat sing lolos dilacak kanthi sistematis bali menyang sinyal kualitas internal kanggo nvalidasi nilai prediktife, lan klasifikasi diaudit périodik kanggo konsistensi.
- **Tingkat 5, Orkestrasi:** Organisasi bisa nuduhake pangurangan spesifik lan kaukur ing laju cacat lolos sing dilacak menyang investasi kualitas sing ditargetake lan diinformasikake sebab-dhasar, divalidasi nglawan sinyal kualitas internal.

## Gagasan kanggo dirembug

1. Apa cacat lolos paling dhuwur kuartal kepungkur bakal diklasifikasi kanthi cara sing padha dening tim liya?
2. Apa sebab dhasar paling umum kanggo cacat sing lolos, lan apa kita sejatine ngatasi?
3. Apa cacat sing lolos tau dilacak bali menyang area sing metrik internal kita wis nandhani?
4. Apa tim kita rumangsa aman nglaporake lan ngklasifikasi kanthi jujur cacat sing disebabake dheweke?
5. Apa sing bakal dibukak tampilan kabobot-keparahan saka cacah cacat saiki sing didhelikake cacah mentah?

## Poin utama

- Laju cacat sing lolos iku **kartu skor pungkasan** kanggo praktik kualitas internal; laju sing mundhak sanajan metrik Bagian 4 kuwat tegese metrik kuwi ora nyekel apa sing penting.
- **Bobotana miturut keparahan**, nggunakake skala klasifikasi sing konsisten, didokumentasi, lan diaudit, ora tau cacah mentah piyambak.
- Lacaken **sebab dhasar**, ora mung cacah lan keparahan, kanggo ngowahi metrik dadi piranti diagnostik sejati.
- **Sambungna cacat sing lolos bali menyang sinyal kualitas internal** (kompleksitas, cakupan, analisis statis) kanggo nvalidasi apa sinyal kuwi sejatine prediktif.
- Jaga saka **budaya gampang nyalahake** sing ngrusak pelaporan lan klasifikasi liwat laporan kurang lan drift longgar.

## Referensi lan bacaan luwih lengkap

- *Site Reliability Engineering*, dening Betsy Beyer, Chris Jones, Jennifer Petoff, lan Niall Richard Murphy, eds. (praktik postmortem tanpa nyalahake sing ditrapake kanggo analisis sebab dhasar cacat).
- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (hubungan antarane praktik pangiriman lan asil kualitas).
- *Code Complete*, dening Steve McConnell (praktik klasifikasi cacat lan analisis sebab dhasar).
- *The Field Guide to Understanding Human Error*, dening Sidney Dekker (pambingkaian sistemik lan tanpa nyalahake saka investigasi kegagalan).

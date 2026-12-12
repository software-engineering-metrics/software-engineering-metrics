# 1.2 Hukum Goodhart lan psikologi metrik

## Ringkesan lan motivasi

[Hukum Goodhart](https://en.wikipedia.org/wiki/Goodhart%27s_law), dijenengi miturut ekonom Charles Goodhart, biasane diucapake: nalika ukuran dadi target, ukuran kuwi ora dadi ukuran sing apik maneh. Pengamatan asli Goodhart ing taun 1975 iku bab kebijakan moneter, nanging pernyataan ulang antropolog Marilyn Strathern sabanjure yaiku versi sing sejatine dibutuhake tim piranti lunak, lan iku ukara sing dadi dhasar buku iki kabeh. Saben metrik ing saben topik sabanjure, frekuensi deployment, test coverage, skor kepuasan, nggawa risiko iki, lan saben rekomendasi ing buku iki, ing sawetara wujud, minangka strategi kanggo ngatur.

Mekanismene ora misterius. Wong nanggapi insentif, lan metrik sing disambungake menyang ganjaran, review, utawa reputasi iku insentif sanajan ora ana sing nyengaja. Yen tim wis ngerti "frekuensi deployment" lagi diawasi, cara paling murah kanggo nggeser angka kuwi ora tansah sing dikarepake: pecah siji owah-owahan sing migunani dadi lima deploy sing remeh, lan angka munggah nalika ora ana sing nyata saya apik. Iki dudu crita babagan wong jahat. Insinyur biasa sing duwe niat apik nanggapi persis kaya iki marang insentif sing dirancang elek, amarga insentif, dudu niat ing mburine, sing mbentuk prilaku ing sangisoring tekanan.

Kanggo organisasi gedhe taruhane luwih dhuwur amarga jarak antarane perancang metrik lan wong sing prilakune dibentuk saya gedhe karo skala. Pimpinan tim sing nggawe metrik kanggo tim wolung wonge dhewe bisa nonton ngakali langsung lan mbenerake arah kanthi cepet. Metrik sing diluncurake ing divisi enem atus wong, utawa diterbitake ing laporan kinerja pamarentah sing diwaca legislatif, lelungan liwat lapisan wong sing ora tau ketemu panulise lan duwe saben alasan kanggo nganggep huruf metrik minangka tujuan. Distorsi nambah karo jarak, sing persis kenapa topik iki, dudu sing sabanjure, papan buku iki nyelehake pusat gravitasine.

## Prinsip utama

- **Anggep saben metrik sing diinsentifake bakal diakali.** Rancang nglawan kuwi saka versi sepisanan, dudu sawise distorsi ditemokake.
- **Ngakali iku rasional, dudu jahat.** Wong nanggapi kanthi wajar marang insentif sing sampeyan gawe; nyalahake dheweke ora ndandani apa-apa.
- **Jarak saka pemilik metrik nambah risiko distorsi.** Saya adoh angka lelungan saka wong sing ngerti tujuane, saya dadi huruf aturan tinimbang jiwa.
- **Rasio lan rentang luwih tahan ngakali tinimbang etungan mentah.** Etungan mentah ganjar volume; rasio sing dipilih kanthi apik ganjar prilaku sing sampeyan pengin.
- **Pager pengaman ora opsional ing metrik sing diinsentifake.** Saben metrik sing sampeyan sambungake menyang ganjaran butuh metrik tandhingan sing ora oleh mudhun.

## Rekomendasi

### Klasifikasikake saben metrik miturut paparan insentif

Sadurunge nerbitake metrik ing ngendi wae sing katon, takon langsung: apa ganjaran, review, reputasi, utawa anggaran wong gumantung marang angka iki obah menyang arah tartamtu? Yen ya, iku metrik sing diinsentifake lan butuh pager pengaman (ing ngisor iki) sadurunge tayang. Yen ora, iku metrik diagnostik (topik 1.1) lan nggawa risiko ngakali sing luwih murah, sanajan ora tau nol, amarga wong isih bisa mbentuk angka sing mung dikarepake bakal dinilai mengko sanajan ora ana insentif formal sing dilampirake saiki.

### Pilih rasio, tingkat, lan kohort tinimbang etungan mentah

Etungan mentah kaya "tiket sing ditutup" bisa diakali kanthi nindakake luwih akeh perkara sing regane murah. Rasio kaya "persentase tiket sing rampung ing kontak sepisanan" ganjar prilaku sing ndasari tinimbang volume. **Kohort**, klompok sing ditetepake dening titik wiwitan bareng kayata kabeh deploy ing minggu tartamtu, nyegah tren anyar sing elek ndhelik ing agregat jangka dawa sing nyenengake. Ing ngendi wae sampeyan milih antarane etungan lan tingkat sing nangkep prilaku dhasar sing padha, pilih tingkat.

### Pasangake saben metrik sing diinsentifake karo pager pengaman

**Metrik pager pengaman** yaiku metrik tandhingan sing ora oleh mudhun nalika metrik utama apik. Frekuensi deployment dipasangake karo tingkat kegagalan owah-owahan; lead time dipasangake karo tingkat cacat sing bocor; wektu penanganan tim dhukungan dipasangake karo kepuasan pelanggan. Pager pengaman yaiku sing nggawe ngakali murah katon larang: tim sing nambah angka sing diinsentifake kanthi nurunake pager pengaman kena dening pasangan, dudu amarga begja. Rancang pager pengaman bareng karo metrik utama, ora tau minangka pikiran susulan sawise ngakali wis ditemokake.

### Waspadai papat pola ngakali klasik

Distorsi ing sangisoring hukum Goodhart cenderung tiba ing sawetara wujud sing bisa dingerteni. **Ngakali ambang** ngoptimalake nganti target banjur mandheg (target test coverage 95% ngasilake tes remeh kanggo nggayuh persis 95%, dudu coverage asli). **Ngakali definisi** ngowahi apa sing diitung tinimbang apa sing kedadeyan (nemtokake maneh "rampung" kanggo ngecualekake kasus angel). **Ngakali wektu** nggeser kapan karya dicathet tinimbang kapan kedadeyan (ngumpulake deploy sadurunge jendela laporan ditutup). **Ngakali substitusi** ngirim huruf metrik nalika ninggalake tujuane (mecah siji owah-owahan nyata dadi akeh sing remeh kanggo ngundhakake frekuensi deployment). Nyebutake pola iki marang tim sampeyan, kanthi eksplisit, nggawe luwih gampang dideleng nalika muncul ing angka sampeyan dhewe.

### Pisahake pangukuran saka ganjaran ing ngendi wae bisa

Pager pengaman paling kuwat yaiku struktural: pisahake metrik saka ganjaran individu. Metrik sing digunakake mung kanggo ngerti sistem, tanpa gaji, rating, utawa kedudukan wong gumantung marang arahe, ngadhepi tekanan ngakali sing luwih lemah tinimbang sing disambungake menyang evaluasi. Iki kenapa bedane diagnostik-versus-evaluatif topik 1.1 penting banget ing praktik: njaga metrik tetep diagnostik asring luwih murah lan efektif tinimbang rekayasa pager pengaman apa wae sing ditrapake sawise kedadeyan.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Etungan mentah | Gampang diitung lan diterangake | Gampang diakali kanthi volume |
| Rasio lan tingkat | Ganjar prilaku sing bener, tahan ngakali volume | Bisa ndhelikake masalah denominator sing nyusut |
| Pasangan pager pengaman | Nggawe ngakali murah katon larang | Nggandakake metrik sing kudu ditetepake, dipiyunani, lan dijaga |
| Diagnostik wae (ora ana ganjaran individu) | Tekanan ngakali paling murah saka opsi apa wae | Tuas motivasi langsung sing luwih lemah kanggo pimpinan |
| Metrik sing diinsentifake banget | Tanggapan prilaku kuwat lan cepet | Risiko distorsi dhuwur, asring ing siji siklus laporan |

Ketegangan utama yaiku **daya motivasi versus risiko distorsi**. Metrik sing paling cepet nggeser prilaku, nyambungake angka langsung menyang ganjaran, persis sing paling kena hukum Goodhart. Atasi ketegangan kanthi nyadhangake insentif kuwat kanggo metrik asil sing bener-bener angel diakali kanthi murah, lan kanthi nyandhingake apa wae sing sampeyan insentifake karo pager pengaman sing dirancang bareng, dudu ditempelake sawise distorsi pisanan muncul.

## Pitakon kanggo dirembug karo tim

1. **Kanggo saben metrik sing ganjaran wong gumantung, apa cara paling murah kanggo ngakali, lan apa kita bakal nyekel ngakali kuwi saiki?** Lungguh lan rancang eksploit kanthi sengaja kanggo saben angka sing diinsentifake ing dashboard sampeyan: kepiye tim rasional sing duwe niat apik nggawe iki katon apik tanpa nindakake karya dhasar? Yen sampeyan ora bisa nyebutake cara sampeyan bakal nyekel ngakali kuwi, sampeyan durung siap ngenteni metrik. Latihan iki ora nyaman lan rasa ora nyaman kuwi tujuane.

2. **Metrik kita saiki endi sing wis geser menyang salah siji papat pola ngakali, ambang, definisi, wektu, utawa substitusi, tanpa ana sing nyebut?** Distorsi arang ngumumake awake dhewe; muncul minangka angka sing katon apik banget nalika keluhan, insiden, utawa umpan balik pelanggan sing ndasari nyritakake crita beda. Telusuri dashboard sampeyan marang saben pola kanthi jeneng lan jujur babagan sing cocog.

3. **Apa saben metrik sing diinsentifake ing dashboard kita duwe pager pengaman sing dipasangake, lan apa pager pengaman kuwi dirancang bareng karo metrik?** Pager pengaman sing ditambahake mung sawise ngakali ditemokake iku tambalan, dudu pilihan desain, lan biasane teka telat kanggo nyegah ronde pisanan karusakan marang kapercayan. Audit metrik sing diinsentifake sampeyan kanggo pasangan iki khusus.

4. **Pira adoh metrik iki lelungan saka wong sing ngerti tujuane sadurunge tekan wong sing prilakune dibentuk?** Metrik sing dibangun dening tim platform lan dikonsumsi telung lapisan manajemen adoh, utawa diterbitake ing laporan umum sing diwaca wong sing ora tau weruh instrumentasi, luwih kena ngakali huruf-dudu-jiwa tinimbang sing dirancang tim kanggo awake dhewe. Peta jarak kuwi kanggo metrik sampeyan sing paling akibat.

5. **Apa kita tau mbusak insentif saka metrik sawise nemokake yen diakali, lan apa biaya kanggo kapercayan kanggo mbenerake?** Organisasi asring nemokake hukum Goodhart kanthi cara angel, sawise sakuartal utawa setaun prilaku sing terdistorsi, lan reparasi luwih larang tinimbang pencegahan. Gawa insiden nyata, yen duwe, lan jupuk piwulang kanthi eksplisit tinimbang meneng-meneng nerusake.

6. **Ing ngendi kita nganggep ngakali minangka masalah integritas pribadi tinimbang tanggapan rasional marang insentif sing dirancang elek?** Nyalahake individu amarga nanggapi kanthi bisa ditebak marang insentif sing sampeyan gawe arang ndandani apa-apa lan asring ngrusak kapercayan luwih akeh. Bingkai maneh saben insiden ngakali sing bisa sampeyan elingi minangka masalah desain ing metrik, dudu masalah karakter ing wong, lan takon desain ulang apa sing bakal nyegahe.

## Pandhangan miturut sektor

**Startup.** Kanthi tim cilik, pager pengaman paling cepet yaiku obrolan langsung: kabeh wong bisa weruh angka lan langsung takon "ngenteni, kenapa kuwi mlumpat." Risiko nyata yaiku pendiri nyambungake metrik menyang narasi penggalangan dana (tuwuh kanthi biaya apa wae) tanpa pager pengaman sing dipasangake, amarga investor njaba nrapake persis jinis tekanan adoh lan taruhan dhuwur sing nggawe ngakali nggoda.

**Usaha cilik.** Piranti sing wis siap asring ngirim dashboard standar sing dibangun ngubengi etungan (tiket sing ditutup, telpon sing ditangani) amarga etungan gampang diitung. Aktif ngowahi iki dadi tingkat ing ngendi wae piranti ngidini, lan tahan nyambungake angka tunggal apa wae menyang bonus utawa review tanpa nemtokake pager pengamane dhisik.

**Perusahaan gedhe.** Jarak yaiku risiko dominan: metrik sing dirancang tim platform kanggo diagnosis internal dijupuk telung lapisan manajemen mengko lan diowahi dadi KPI sing ora ana wong sing mbangun bakal ngenali. Atur iki kanthi eksplisit (topik 1.4): mbutuhake pager pengaman sing didokumentasikake sadurunge metrik apa wae disetujoni kanggo digunakake ing review kinerja utawa scorecard eksekutif.

**Pamarentah.** Ukuran kinerja sing diterbitake ngadhepi tekanan ngakali paling kuwat saka kategori apa wae ing buku iki, amarga target sing kantun bisa nggawa akibat anggaran utawa politik. Audit definisi dhewe kanthi irama tetep, dudu mung angka, amarga pola ngakali sektor publik klasik yaiku meneng-meneng nemtokake maneh sapa sing diitung (dhaptar tunggu "rampung" kanthi ngklasifikasi maneh sapa sing nunggu) tinimbang nambah layanan dhasar.

## Conto

**Perusahaan gedhe.** Perusahaan teknologi ritel nyetel target 99% test coverage otomatis ing kabeh layanan, disambungake menyang skor kualitas tingkat tim sing digunakake ing review kuartalan. Ing rong kuartal, coverage tekan 99%, lan tingkat insiden munggah. Audit nemokake tim nulis tes remeh, negesake yen fungsi bali tanpa mbuwang, mung kanggo nyenengake piranti coverage, nalika tes kasus pinggir asli ora apik babar pisan. Solusine ngganti target coverage mentah karo metrik pasangan: coverage plus skor mutation testing (topik 4.2) sing ngukur apa tes bener-bener nangkep cacat sing disuntikake, sing luwih angel diakali kanthi murah.

**Pamarentah.** Agensi asuransi pengangguran negara diukur ing median dina nganti pambayaran pisanan, diterbitake marang legislatife. Ing sangisoring tekanan kanggo nggayuh target, siji kantor regional wiwit meneng-meneng ngklasifikasi maneh klaim sing luwih angel diproses minangka "ora lengkap" lan ngecualekake saka denominator, sing nggawe median sing diterbitake katon apik banget nalika sawetara penuntut nunggu luwih suwe tinimbang sing disaranake laporan. Audit independen babagan definisi dhewe, dudu mung angka, nemokake praktik kuwi. Solusi agensi ngethok definisi, nerbitake kriteria pengecualian kanthi umum, lan nambah metrik pager pengaman sing nglacak tingkat klaim ora lengkap dhewe, supaya lonjakan klasifikasi ulang saiki bakal katon tinimbang didhelikake.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali saka nganggep serius hukum Goodhart yaiku ngindhari karya ulang. Organisasi sing ngrancang pager pengaman ing wiwitan ngentekake upaya tambahan sing sithik kanggo nemtokake metrik nomer loro bareng sing sepisanan. Organisasi sing nglewati langkah iki asring ngentekake sakuartal utawa luwih upaya sing salah arah sadurunge distorsi muncul, disusul biaya sing luwih angel kanggo mbatalake prilaku sing diakali lan mbangun maneh kapercayan ing angka. Conto ritel ing ndhuwur iku khas: murah kanggo dicegah, larang kanggo didandani.

Total biaya kepemilikan pager pengaman ora gratis: iku metrik nomer loro sing kudu ditetepake, diinstrumentasi, lan ditinjau. Nanging biaya kuwi cilik lan tetep dibandhingake biaya tanpa wates saka insentif sing meneng-meneng ganjar prilaku sing salah sajrone pirang-pirang sasi sadurunge ana sing ngerti. Saben topik sawise iki ngetung trade-off kuwi, sing kenapa pasangan pager pengaman katon minangka rekomendasi ing sepanjang buku iki ora mung ing kene.

## Anti-pola lan jebakan

- **Nerbitake metrik sing diinsentifake tanpa pager pengaman:** panyebab dhasar paling umum saka dashboard sing terdistorsi ing buku iki.
- **Nganggep ngakali minangka kegagalan pribadi:** nyalahake individu kanggo tanggapan rasional marang insentif sing dirancang elek, lan ora ndandani apa-apa.
- **Ngaudit angka nanging ora tau definisi:** mode kegagalan sektor publik klasik, ing ngendi metrik katon apik amarga sapa sing diitung wis meneng-meneng owah.
- **Nganggep metrik sing bisa digunakake minangka diagnostik bakal tetep aman yen dadi evaluatif:** paparan owah nalika ganjaran dilampirake, sanajan ora ana liyane babagan metrik sing owah.
- **Ngrancang pager pengaman mung sawise insiden ngakali pisanan:** tambalan sing teka sawise karusakan marang kapercayan wis rampung.
- **Ora nggatekake jarak:** nganggep metrik bakal diwaca kaya sing dikarepake perancange yen wis lelungan pirang-pirang lapisan manajemen utawa laporan umum adoh saka dheweke.

## Model kematangan

- **Tingkat 1, Miwiti:** Metrik diinsentifake ad hoc, tanpa pertimbangan risiko ngakali, lan distorsi ditemokake mung sawise kualitas utawa kapercayan jelas nandhang.
- **Tingkat 2, Ngembangake:** Sawetara tim ngenali ngakali sawise kedadeyan lan nyetel kanthi informal, nanging ora ana praktik konsisten kanggo ngrancang pager pengaman luwih dhisik.
- **Tingkat 3, Standarisasi:** Saben metrik sing diinsentifake ing saindhenging organisasi mbutuhake pager pengaman sing didokumentasikake sadurunge disetujoni, lan papat pola ngakali dijenengi lan diwulangake.
- **Tingkat 4, Ngatur:** Risiko ngakali dipantau kanthi aktif: definisi diaudit periodik, pasangan pager pengaman ditinjau apa isih nangkep distorsi, lan insiden ngakali dilacak minangka metrik dhewe.
- **Tingkat 5, Orkestrasi:** Organisasi nganggep hukum Goodhart minangka kendala desain permanen, ditinjau kanthi otomatis nalika metrik anyar diusulake, lan bisa nuding desain ulang tartamtu sing nyegah distorsi sadurunge kedadeyan, ora mung sawise.

## Gagasan kanggo dirembug

1. Apa metrik paling akibat ing organisasi kita sing ora duwe pager pengaman saiki?
2. Apa kita tau weruh angka apik nalika kasunyatan dhasar saya elek?
3. Sapa sing bakal ngerti yen definisi ing mburi salah siji metrik umum kita meneng-meneng owah?
4. Endi saka papat pola ngakali (ambang, definisi, wektu, substitusi) sing paling kerep kena organisasi kita?
5. Apa biaya kanggo kita, ing kapercayan, yen nemokake metrik utama wis diakali setaun?

## Poin utama

- **Hukum Goodhart:** ukuran sing dadi target ora dadi ukuran sing apik maneh, lan iki ngatur saben metrik ing buku iki.
- Ngakali iku **tanggapan rasional marang insentif**, dudu cacat karakter; ndandani desain insentif, dudu wong.
- Pilih **rasio, tingkat, lan kohort** tinimbang etungan mentah ing ngendi wae nangkep prilaku sing padha.
- Saben metrik sing diinsentifake butuh **pager pengaman**, dirancang bareng, dudu ditambahake sawise distorsi ditemokake.
- Waspadai papat pola ngakali kanthi jeneng: **ngakali ambang, definisi, wektu, lan substitusi**.
- **Jarak** antarane perancang metrik lan wong sing prilakune dibentuk nambah risiko distorsi; jaga jarak kuwi cendhak ing ngendi wae bisa.

## Referensi lan bacaan luwih lengkap

- Goodhart, C. A. E., "Problems of Monetary Management: The UK Experience" (1975): asal hukum Goodhart.
- Strathern, Marilyn, "'Improving Ratings': Audit in the British University System" (1997): pernyataan ulang sing akeh dikutip, "when a measure becomes a target, it ceases to be a good measure."
- *Seeing Like a State*, dening James C. Scott (carane metrik sing bisa diwaca ngrusak sistem sing diukur, ing skala bangsa).
- *The Tyranny of Metrics*, dening Jerry Z. Muller (perawatan sak buku babagan fiksasi metrik lan biayane ing akeh profesi).
- *Lean Analytics*, dening Alistair Croll lan Benjamin Yoskovitz (metrik vanity versus actionable, lan desain pager pengaman ing konteks startup).
- Pandhuan U.S. Government Accountability Office (GAO) babagan pangukuran kinerja lan GPRA Modernization Act: pelaporan kinerja sektor publik lan risiko ngakali.

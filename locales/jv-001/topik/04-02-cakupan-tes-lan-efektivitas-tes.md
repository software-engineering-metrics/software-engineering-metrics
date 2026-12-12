# 4.2 Cakupan tes lan efektivitas tes

## Ringkesan lan motivasi

**[Cakupan tes](https://en.wikipedia.org/wiki/Code_coverage)** ngukur persentase kode sing dieksekusi dening suite tes: cakupan baris, cakupan cabang, utawa cakupan jalur sing luwih ketat. Iki salah siji metrik sing paling akeh dilacak ing kabeh buku iki, murah diitung, gampang divisualisasi minangka persentase tunggal, lan akibate salah siji sing paling kerep diakali, persis kaya sing diramalake topik 1.2 kanggo metrik apa wae sing dadi target. Suite tes bisa entuk cakupan dhuwur nalika verifikasi meh ora ana sing bermakna, amarga cakupan ngukur apa kode dieksekusi sajrone tes mlaku, dudu apa tes sejatine mriksa yen kode mlaku kanthi bener.

Celah antarane cakupan lan efektivitas tes sejati iki dudu cathetan sikil sing cilik; iku kuwatir utama topik iki. Tes sing nyeluk fungsi lan ora negesake apa-apa babagan asile nambah cakupan padha karo tes sing verifikasi prilaku fungsi kanthi teliti ing kasus pinggiran. Perbaikan sing disaranake topik iki, **mutation testing**, kanthi sengaja ngenalake cacat cilik lan buatan menyang kode lan mriksa apa suite tes sejatine nyekel, iku jawaban langsung marang celah iki, lan topik iki nganggep minangka pelengkap perlu cakupan, dudu tambahan opsional.

Kanggo tim gedhe, target cakupan asring diadopsi saindhenging organisasi minangka gerbang kualitas, persis jinis metrik sing diinsentifake lan katon banget sing diperingatake topik 1.2 paling kena pangakalan. Organisasi enterprise lan pamarentah sing netepake syarat persentase cakupan blanket tanpa pamriksa efektivitas sing dipasangake, kanthi efektif, nginsentifake persis pola pangakalan-ambang sing diterangake buku iki: tes sepele sing ditulis murni kanggo tekan angka, tanpa perbaikan sing cocog ing pencegahan cacat sejati.

## Prinsip utama

- **Cakupan ngukur eksekusi, dudu verifikasi.** Baris sing dijalanake tes ora ngandhani apa-apa babagan apa tes mriksa apa wae sing bermakna babagan.
- **Target cakupan tanpa pamriksa efektivitas iku persiapan hukum Goodhart sing klasik** (topik 1.2): angka apik nalika kualitas sejati ora.
- **Mutation testing iku pelengkap perlu cakupan**, dudu penggantine; gunakna loro-lorone bebarengan.
- **Cakupan luwih migunani minangka lantai tinimbang target kanggo dimaksimalake.** Angka kurang mbukak kode sing tenan ora diuji; ngoyak 100% asring ngasilake bali sing nyusut utawa negatif.
- **Cakupan jalur kritis luwih penting tinimbang cakupan blanket sing seragam.** Ora kabeh kode nggawa risiko padha yen gagal.

## Rekomendasi

### Gunakna cakupan kanggo nemokake kode sing ora diuji, dudu minangka target kanggo dimaksimalake

Perlakokna laporan cakupan utamane minangka peta apa sing ora duwe tes babar pisan, sing tenan informasi migunani, tinimbang minangka skor kanggo didorong menyang 100%. Kode kanthi cakupan nol iku celah sejati sing pantes ditutup; nilai marginal ndorong cakupan saka 85% menyang 95% biasane luwih kurang banget lan asring ora pantes upaya sing dibutuhake, utamane yen upaya kuwi ngasilake tes nilai kurang mung kanggo tekan angka sing luwih dhuwur.

### Pasangna saben target cakupan karo mutation testing

Piranti **mutation testing** kanthi otomatis ngenalake cacat cilik menyang kodemu, mbalikake operator perbandingan, ngowahi kondisi wates, banjur ngjalanake suite tesmu marang saben versi sing wis dimutasi. Suite tes sing "mateni" (gagal marang) umume mutan iku tenan verifikasi prilaku; suite tes kanthi cakupan baris dhuwur nanging laju mateni mutasi kurang iku ngeksekusi kode tanpa mriksa kanthi bermakna. Pasangan iki pager pengaman tunggal paling efektif marang pangakalan target-cakupan, lan buku iki nyaranake minangka praktik standar, dudu teknik lanjut utawa opsional.

### Prioritasake cakupan lan mutation testing ing jalur kritis dhisik

Ora kabeh kode nggawa risiko padha. Jalur pamrosesan pembayaran, pamriksa autentikasi, utawa skrip migrasi data pantes pengujian sing luwih ketat banget tinimbang laporan administratif sing arang dienggo. Tinimbang ngoyak cakupan seragam ing saindhenging basis kode, identifikasi jalur kode risiko paling dhuwur lan akibat paling gedhe lan konsentrasi upaya cakupan lan mutation testing ing kono dhisik, nampa cakupan luwih kurang ing kode risiko kurang sejati minangka kompromi sing sengaja lan diinformasikan tinimbang kelalen.

### Waspadai pola pangakalan cakupan spesifik

Cara paling umum cakupan diakali, sanalika dadi target, kalebu: tes sing nyeluk fungsi nanging ora negesake apa-apa sing bermakna babagan asile (pangakalan ambang topik 1.2 sing ditrapake ing metrik iki), mateni utawa mbusak tes sing gagal tinimbang mbenerake masalah ing ngisor, lan ngecualekake kode sing angel diuji saka itungan cakupan babar pisan tinimbang ngatasi kenapa angel diuji. Périodik audit conto tes langsung, maca pernyataan sejatine, tinimbang ngandelake persentase cakupan piyambak.

### Tetepna lantai cakupan, dudu langit-langit cakupan, ing saluran CI mu

Konfigurasikna saluran build supaya gagal yen cakupan mudhun ing ngisor lantai sing disepakati kanggo kode anyar, nyegah regresi, tinimbang mbutuhake saben owah-owahan ndorong angka sakabehe luwih dhuwur. Pembedaan iki penting: lantai nglindhungi saka mundur tanpa nggawe tekanan munggah sing ora mandheg padha sing ngasilake tes nilai kurang sing ditulis murni kanggo nggeser angka luwih dhuwur maneh.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Persentase cakupan piyambak | Murah, prasaja, akeh didhukung piranti | Gampang diakali; ngukur eksekusi, dudu verifikasi |
| Cakupan plus mutation testing | Verifikasi tes sejatine nyekel prilaku, tahan pangakalan | Luwih larang sacara komputasi; mbutuhake investasi piranti |
| Target cakupan seragam ing saindhenging basis kode | Prasaja dinyatakake lan ditegakake | Mbuwang upaya ing kode risiko kurang; kurang investasi relatif marang risiko ing panggonan liya |
| Cakupan adhedhasar risiko, jalur-kritis-dhisik | Konsentrasi upaya ing panggonan sing paling penting | Mbutuhake pertimbangan kanggo ngidentifikasi jalur kritis kanthi bener |

Ketegangan utama yaiku **kesederhanaan versus kejujuran**. Persentase cakupan tunggal gampang dilaporake lan gampang ditetepake minangka target, nanging kesederhanaan kuwi persis sing ndadekake gampang diakali sanalika dadi angka sing diinsentifake. Selesekna ketegangan kuwi kanthi nampa kompleksitas tambahan mutation testing lan prioritas adhedhasar risiko minangka biaya sinyal jujur, lan kanthi ngomunikasikake kanthi eksplisit marang timmu kenapa angka cakupan sakabehe sing luwih kurang, dikonsentrasi kanthi bener ing jalur kritis lan didhukung laju mateni mutasi sing kuwat, luwih berharga tinimbang sing luwih dhuwur, luwih seragam disebar nanging kurang efektif diverifikasi.

## Pitakon kanggo dirembug karo tim

1. **Pira laju mateni mutasi kita ing jalur kode risiko paling dhuwur kita, lan kepriye dibandhingake karo persentase cakupan kita ing kode sing padha?** Celah gedhe antarane angka cakupan dhuwur lan laju mateni mutasi kurang iku tandha paling cetha yen cakupan piyambak ora ngandhani apa sing sampeyan kira.

2. **Apa kita tau nulis tes utamane kanggo nambah angka cakupan, kanthi sithik pamikiran nyata babagan apa sing kudu diverifikasi?** Jujura ing kene; iki kedadeyan luwih kerep tinimbang sing disenengi tim ngakoni, utamane ing sangisore tekanan tenggat nalika gerbang cakupan mblokir merge.

3. **Apa upaya cakupan kita dikonsentrasi ing jalur kode risiko paling dhuwur kita, utawa disebar seragam ora preduli akibat yen kode kuwi gagal?** Petakna distribusi cakupan saiki marang penilaian risiko jujur saka basis kodemu lan goleki ora cocog.

4. **Apa kita tau mateni utawa mbusak tes sing gagal tinimbang mbenerake masalah ing ngisor sing dibukak?** Iki salah siji wujud pangakalan cakupan paling ngrusak, amarga aktif mbusak pangayoman nyata nalika angka cakupan sing dilaporake meh ora obah.

5. **Apa saluran CI kita negakake lantai cakupan kanggo kode anyar, utawa ndorong langit-langit sing saya dhuwur ora preduli bali sing nyusut?** Rembugen apa desain gerbang saiki nggawe insentif sing bener, nglindhungi saka regresi, utawa sing salah, tekanan munggah sing ora mandheg sing ngganjar tes padding nilai kurang.

6. **Kode apa ing basis kode kita sing dikecualekake saka itungan cakupan, lan apa pengecualian kuwi bisa dibenerake utawa nyelehake celah pengujian sejati?** Tinjaunen konfigurasi pengecualian sejatimu; umum dhaptar iki tuwuh meneng-meneng saka wektu menyang wektu tanpa ana sing nyawang maneh apa saben pengecualian isih bisa dibenerake.

## Pandhangan miturut sektor

**Startup.** Target cakupan resmi asring ora perlu sadurunge iki; fokusna upaya nulis tes langsung ing jalur kode paling beresiko lan paling kritis bisnismu (biasane logika pembayaran utawa alur kerja inti) tinimbang ngoyak persentase blanket ing basis kode sing isih owah cepet lan bisa ditulis ulang substansial ora suwe maneh.

**Usaha cilik.** Umume platform CI nglaporake cakupan kanthi otomatis kanthi biaya persiapan minimal; gunakna utamane kanggo nemokake kode kritis sing babar pisan ora diuji tinimbang ngoyak persentase target tartamtu, lan pikirna mutation testing mung sawise sampeyan duwe kapasitas rekayasa kanggo tumindak marang apa sing dibukak.

**Perusahaan gedhe.** Target cakupan blanket saindhenging organisasi iku kesalahan umum lan akibat gedhe ing skala iki, amarga nginsentifake persis pangakalan sing diterangake topik iki ing puluhan tim bebarengan. Tetepna pangarepan cakupan adhedhasar risiko sing beda miturut kritisitas layanan, lan investasia ing infrastruktur mutation testing kanggo sistem risiko paling dhuwurmu khusus.

**Pamarentah.** Syarat cakupan kadhang katon ing dokumentasi pengadaan utawa kepatuhan minangka proksi sing kasar lan gampang ditetepake kanggo jaminan kualitas. Yen bisa, pasangna persentase cakupan sing diwajibake kontrak apa wae karo syarat mutation-testing utawa efektivitas adhedhasar cacat, supaya insentif kontrak ora ora sengaja ngganjar persis tes padding nilai kurang sing diperingatake topik iki.

## Conto

**Perusahaan gedhe.** Pimpinan platform e-commerce wis netepake syarat cakupan 95% saindhenging perusahaan kanggo kabeh kode anyar, ditegakake minangka gerbang CI keras. Audit rong taun mengko, didorong dening gelombang cacat produksi ing kode sing mestine diuji apik, nemokake laju mateni mutasi ing ngisor 40% ing umume basis kode: tim wis nulis tes sing ngeksekusi jalur kode tanpa negesake prilakune kanthi bermakna, murni kanggo nyukupi gerbang ing sangisore tekanan tenggat. Perusahaan ngganti syarat cakupan blanket nganggo kebijakan bertingkat risiko: cakupan ketat plus mutation testing wajib ing ndhuwur ambang laju mateni 80% kanggo kode pembayaran lan autentikasi, lan lantai cakupan sing luwih entheng banget kanggo piranti internal risiko kurang, sing nyuda upaya pengujian sing kebuwang lan nambah laju cacat kanthi kaukur ing jalur kritis sejati.

**Pamarentah.** Sistem kelayakan tunjangan sawijining lembaga kesehatan umum wis diwajibake kontrak njaga cakupan tes 90% miturut perjanjian vendor pangembangane. Review pasca-insiden, sawise cacat itungan-kelayakan sing signifikan sing wis dikirim sanajan syarat cakupan kepenuhi, nemokake fungsi spesifik sing tanggung jawab wis entuk cakupan kabeh liwat tes sing nyeluk fungsi nganggo input sah nanging ora tau nguji kondisi wates utawa input ora sah, persis ing ngendi cacat kedadeyan. Kontrak vendor sing wis direvisi lembaga saiki mbutuhake skor mutation-testing sing didokumentasi bareng cakupan kanggo kode itungan-kelayakan apa wae, nutup celah spesifik sing ngidini pengujian patuh nanging ora efektif nyukupi kontrak.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka masangake cakupan karo mutation testing yaiku nyekel celah antarane kualitas tes sing katon lan sejati sadurunge regane cacat produksi. Conto e-commerce ing ndhuwur nuduhake pola kanthi cetha: syarat cakupan piyambak wis ngasilake rasa aman palsu sing pungkasane dibukak gelombang cacat kanthi biaya luwih gedhe banget tinimbang investasi mutation-testing sing bakal nyekel celah luwih awal.

Total biaya kepemilikan kalebu biaya komputasi mutation testing, sing luwih larang dilakokake tinimbang instrumentasi cakupan prasaja lan mula biasane disisihake kanggo kode jalur-kritis tinimbang kabeh basis kode, ditambah wektu rekayasa kanggo nafsirake lan tumindak marang asil. Biaya kuwi dibenerake khusus kanggo kode risiko paling dhuwur, ing ngendi biaya celah sing ora kedeteksi ing efektivitas tes paling dhuwur.

## Anti-pola lan jebakan

- **Nganggep persentase cakupan minangka putusan kualitas langsung:** ngukur eksekusi, dudu verifikasi.
- **Nulis tes utamane kanggo nyukupi gerbang cakupan:** ngasilake persis pola nilai-kurang lan pangakalan-ambang sing diperingatake topik 1.2.
- **Mateni utawa mbusak tes sing gagal tinimbang mbenerake masalah ing ngisor:** mbusak pangayoman nyata nalika meh ora mengaruhi angka sing dilaporake.
- **Nerapake target cakupan seragam ora preduli risiko kode:** mbuwang upaya ing kode risiko kurang lan kurang investasi ing jalur kritis sejati.
- **Ngidini dhaptar pengecualian tuwuh meneng-meneng saka wektu menyang wektu:** ndhelikake celah pengujian nyata ing mburine angka cakupan sing akurat sacara teknis nanging nyasarake.
- **Ngoyak langit-langit cakupan tinimbang lantai cakupan:** nggawe tekanan munggah sing ora mandheg sing ngganjar padding tes tinimbang verifikasi sejati.

## Model kematangan

- **Tingkat 1, Miwiti:** Cakupan ora diukur, utawa diukur ora konsisten tanpa lantai, target, utawa pamriksa efektivitas.
- **Tingkat 2, Ngembangake:** Target cakupan ana lan dilacak, nanging ora ana mutation testing utawa prioritas adhedhasar risiko sing menehi informasi marang kepriye upaya dialokasikake.
- **Tingkat 3, Standarisasi:** Lantai cakupan ditegakake kanthi konsisten ing CI, kanthi prioritas adhedhasar risiko ngarahake ing ngendi upaya cakupan konsentrasi.
- **Tingkat 4, Ngatur:** Mutation testing mlaku ing kode jalur-kritis, kanthi ambang laju mateni sing dilacak sing kudu kepenuhi bareng cakupan, lan dhaptar pengecualian diaudit périodik.
- **Tingkat 5, Orkestrasi:** Organisasi bisa nuduhake pangurangan cacat spesifik sing dilacak menyang prioritas sing diinformasikake mutation-testing, lan data cakupan lan efektivitas bebarengan langsung menehi informasi marang keputusan investasi pengujian.

## Gagasan kanggo dirembug

1. Pira laju mateni mutasi kita ing jalur kode paling kritis kita, lan apa kita malah ngerti?
2. Apa kita tau nulis tes nilai kurang murni kanggo nyukupi gerbang cakupan?
3. Apa upaya cakupan kita saiki dikonsentrasi ing ngendi risiko paling dhuwur, utawa disebar seragam?
4. Kode apa sing saiki dikecualekake saka itungan cakupan, lan apa pengecualian kuwi isih bisa dibenerake?
5. Apa investasi mutation-testing ing sistem risiko paling dhuwur kita sepadan karo biaya komputasine?

## Poin utama

- Cakupan tes ngukur **eksekusi, dudu verifikasi**; baris sing dicakup ora ngandhani apa-apa babagan apa sejatine dipriksa kanthi bermakna.
- Pasangna cakupan karo **mutation testing** kanggo verifikasi yen tes sejatine nyekel cacat nyata, ora mung yen mlakokake kode.
- Konsentrasi upaya pengujian ing **jalur kritis lan risiko dhuwur** tinimbang ngoyak cakupan seragam ing sak basis kode.
- Gunakna cakupan minangka **lantai kanggo nglindhungi saka regresi**, dudu langit-langit kanggo dimaksimalake tanpa mandheg.
- Waspadai pola pangakalan cakupan spesifik: **tes nilai kurang, tes gagal sing dipateni, lan dhaptar pengecualian sing tuwuh meneng-meneng**.

## Referensi lan bacaan luwih lengkap

- *Working Effectively with Legacy Code*, dening Michael Feathers (strategi cakupan tes kanggo basis kode sing wis ana lan angel diuji).
- Jia, Yue, lan Mark Harman, "An Analysis and Survey of the Development of Mutation Testing," *IEEE Transactions on Software Engineering* (2011): survei komprehensif teknik mutation testing lan efektivitase.
- *xUnit Test Patterns*, dening Gerard Meszaros (pola desain tes sing relevan kanggo nulis tes sing tenan efektif, ora mung nyukupi cakupan).
- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (hubungan antarane praktik tes lan kinerja pangiriman).

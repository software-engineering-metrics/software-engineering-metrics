# 2.7 Teori antrean

## Ringkesan lan motivasi

**[Teori antrean](https://en.wikipedia.org/wiki/Queueing_theory)** iku kajian matematika babagan baris nunggu. Kayane ora cocok kanggo buku babagan metrik rekayasa piranti lunak nganti sampeyan ngerti sepira akeh saluran pangiriman iku antrean: pull request nunggu reviewer, commit nunggu runner CI, tiket nunggu dijupuk, pesen dhukungan pelanggan nunggu wangsulan. Topik 2.4 wis ngenalake flow load lan flow time lan nuduhake yen kakehan beban ing aliran nilai ndadekake pangiriman alon banget, lan topik 2.5 lan 2.6 nuduhake yen umume wektu pangiriman iku wektu antre, dudu wektu kerja. Teori antrean iku matematika dhasar sing nerangake kenapa kabeh kuwi bener, dudu mung pola sing diamati.

Asil paling migunani yaiku **[hukum Little](https://en.wikipedia.org/wiki/Little%27s_law)**, teorema sing dibuktekake peneliti operasi John Little ing taun 1961: rata-rata jumlah item ing sistem stabil padha karo rata-rata laju rawuhe item, dikali rata-rata wektu sing dienggo saben item ing sistem. Topik 2.4 wis nggunakake asil iki nganggo jeneng Flow Framework dhewe, flow load padha karo laju rawuh dikali flow time. Ing kosakata buku iki sing luwih amba uga diwaca minangka work in process (topik 2.5) padha karo laju rawuh karya anyar dikali cycle time (topik 2.6). Iki dudu aturan jempol utawa korelasi sing diamati ing sawetara studi. Iku bukti sing berlaku kanggo antrean stabil apa wae, ora preduli apa sing diproses antrean utawa kepiye mutusake apa sing digarap sabanjure.

Kanggo tim gedhe, generalitas kuwi titik utamane. Hukum Little menehi pamriksa kewarasan sing bisa dienggo padha manawa antrean iku papan kanban, message broker, utawa saluran CI bareng. Yen work in process, laju rawuh, lan cycle time sing diukur ora kira-kira nuhoni persamaan, salah siji saka telung angkamu salah, biasane amarga definisi sing ora konsisten babagan apa sing diitung "lagi diproses" utawa "wis rawuh." Organisasi enterprise lan pamarentah mbukak puluhan antrean kaya ngono bebarengan, kolam code review bareng, lingkungan uji bareng, papan persetujuan bareng, lan hukum Little iku piranti paling murah sing kasedhiya kanggo nyekel definisi metrik sing ala sadurunge nuntun keputusan staf utawa proses sing ala.

## Prinsip utama

- **Hukum Little iku bukti, dudu heuristik.** Work in process padha karo laju rawuh dikali cycle time, kanggo antrean stabil apa wae, lan iku pamriksa cepet apa metrik pangirimanmu konsisten ing njero.
- **Pemanfaatan ora skala linier karo wektu antre.** Nalika sumber daya bareng nyedhaki pemanfaatan lengkap, tundha antrean tuwuh drastis, ora alon-alon. Sumber daya sing mlaku 95% sibuk asring nunggu pirang-pirang kali luwih suwe tinimbang sing mlaku 80%, ora mung "rada luwih ala."
- **Rata-rata antrean nutupi kasus paling ala.** Nglaporake mung rata-rata wektu antre ndhelikake buntut dawa lan nyiksa ing cedhak kapasitas, persis sing diperingatake topik 1.6 babagan nggunakake persentil tinimbang rata-rata.
- **Cara antrean ditetepake bisa diakali kaya metrik liyane.** Apa sing diitung "wis rawuh," "lagi diproses," utawa "wis dilayani" iku pilihan, lan bisa disetel kanggo ngluhurake dashboard tanpa ngowahi apa sing kedadeyan marang karya.
- **Saluran biasane antrean saka antrean.** Saluran pangiriman ngrangkai pirang-pirang tahap, lan tahap paling alon nemtokake kacepetan kabeh rantai ora preduli sepira cepet liyane.

## Rekomendasi

### Gunakna hukum Little kanggo mriksa angkamu dhewe sadurunge percaya

Jupuken rata-rata work in process, rata-rata laju rawuh item anyar saben minggu, lan rata-rata cycle time timmu sing wis diukur, lan priksa apa work in process kira-kira padha karo laju rawuh dikali cycle time. Yen ora, aja nganggep teorine salah. Goleki sebab sejatine: wates tahap sing diitung ora konsisten, karya sing nganggur "diblokir" nanging isih diitung lagi diproses, utawa laju rawuh sing diukur ing jendela beda saka cycle time. Pamriksa tunggal iki nyekel instrumentasi sing ala luwih akeh tinimbang cara liya sing ditemokake umume tim.

### Lacaken pemanfaatan langsung kanggo saben sumber daya bareng sing kapasitase winates

Identifikasi sumber daya sing dienggo bareng saluran pangirimanmu ing akeh tim, kolam code review, cluster CI, lingkungan staging, lan ukuren sepira sibuk saben sing mlaku minangka proporsi kapasitas sing kasedhiya, sadurunge sampeyan ngrencanakake mbukak cedhak watese. Klompok reviewer bareng sing mlaku cedhak kapasitas lengkap ngasilake wektu antre review sing tuwuh luwih cepet banget tinimbang kenaikan panjaluk moderat sing nyebabake, persis dinamika ing mburine saran topik 2.9 supaya nonton time-to-first-review minangka indikator utama.

### Pisahna laju rawuh, laju sukses, laju gagal, lan laju skip

Tolaken godaan nggabung kabeh sing metu saka antrean dadi siji angka "throughput" utawa "laju layanan." Lacaken patang perkara kanthi kapisah: sepira cepet karya rawuh, pira sing rampung kanthi sukses, pira sing gagal lan butuh rework, lan pira sing ditinggalake utawa dibuwang meneng-meneng sadurunge ana sing ngrampungake. Saluran sing katon cepet amarga laju skip-e meneng-meneng munggah ora sejatine ngirim luwih akeh, lan mung nglacak patang laju iki kanthi kapisah sing bakal nuduhake kuwi.

### Modelna saluran multi-tahap minangka antrean saka antrean

Perlakokna saluran pangiriman, utawa proses multi-tahap apa wae, siklus urip insiden, saluran rekrutmen, minangka rantai antrean tinimbang siji gumpalan "wektu" sing ora dibedakake. Laju rawuh sakabehe ditetepake tahap pisanan, laju rampung sakabehe dening tahap pungkasan, lan total cacah kesalahan lan skip saluran iku jumlah saka saben tahap dhewe. Pambingkai iki ngandhani langsung tahap endi sing pantes diinvestasi: sing duwe kombinasi paling ala saka pemanfaatan dhuwur lan laju gagal utawa skip dhuwur, dudu sing kebeneran paling gampang diinstrumentasi.

### Tetepna wates staf lan WIP kanthi nggatekake pemanfaatan, ora mung throughput

Nalika mutusake pira reviewer utawa runner CI sing dibutuhake tim, aja ngukur kapasitas supaya persis cocog karo rata-rata laju rawuh. Antrean sing mlaku ing pemanfaatan 100% rata-rata duwe wektu antre tanpa wates ing praktik, amarga rawuhe nyata ora rata, ora mulus sampurna. Rencanakna ruang kosong kanthi sengaja, lan anggepen "reviewer kita meh tansah sibuk" minangka tandha peringatan babagan wektu antre sing bakal teka, dudu bukti alokasi sumber daya sing efisien.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Ora ana model antrean resmi, staf adhedhasar naluri | Cepet diwiwiti; ora ana kosakata anyar kanggo tim | Konsisten nyepelekake sepira wektu antre mletus cedhak kapasitas lengkap |
| Hukum Little minangka pamriksa kewarasan marang metrik sing ana | Murah, ora mbutuhake piranti anyar, cepet nyekel definisi ala | Mung mriksa konsistensi, ora dhewe ndiagnosis sebabe |
| Simulasi antrean lengkap (distribusi rawuh, pirang-pirang server) | Prediksi paling akurat babagan prilaku wektu antre ing ngisor beban | Mbutuhake skill statistik nyata lan pangreksan sing ora bakal dijaga umume tim |
| Pelacakan pemanfaatan ing sumber daya bareng tanpa pemodelan luwih jero | Prasaja, bisa ditindakake, nyekel sebab paling gedhe wektu antre sing mlayu | Ora ngandhani kenapa pemanfaatan dhuwur utawa apa sing kudu ditindakake marang sebab ing ngisor |

Ketegangan utama yaiku **ketatan versus adopsi**. Simulasi antrean lengkap menehi jawaban paling akurat, nanging meh ora ana tim rekayasa sing bakal mbangun lan njaga, lan model sing ora dipercaya utawa dianyari iku luwih ala tinimbang tanpa model. Hukum Little lan pelacakan pemanfaatan dhasar ngorbanake sawetara presisi nanging ora mbutuhake skill statistik khusus lan pas langsung ing metrik sing wis dikumpulake tim kanggo topik 2.4 nganti 2.6. Gunakna pamriksa murah lan bisa diadopsi iku minangka standar, lan nyisihake simulasi lengkap kanggo kasus arang nalika siji sumber daya bareng, armada CI gedhe, kolam review khusus, cukup larang kanggo mbenerake investasi.

## Pitakon kanggo dirembug karo tim

1. **Apa work in process, laju rawuh, lan cycle time sing kita ukur sejatine nuhoni hukum Little, lan yen ora, kenapa?** Iki diagnostik paling cepet sing kasedhiya kanggo definisi metrik sing ala. Telusuri angka sejatine bareng-bareng, lan yen persamaan ora kira-kira kena, tilak ora cocok menyang ketidakkonsistenan definisi spesifik tinimbang nolak pamriksa.

2. **Sumber daya bareng endi ing saluran pangiriman kita sing mlaku cedhak pemanfaatan lengkap, lan apa kita sejatine ngerti angka pemanfaatane?** Umume tim bisa nyebutake sumber daya sing "tansah krasa sibuk" nanging durung tau ngukur pemanfaatane langsung. Identifikasi rong utawa telu sumber daya bareng sing paling kendhat lan entuk angka nyata kanggo saben.

3. **Apa kita nggabung sukses, gagal, lan skip dadi siji angka throughput, lan apa sing bakal kita deleng yen dipisah?** Cacah tunggal "item rampung" bisa munggah sanajan kualitas mudhun utawa karya ditinggalake meneng-meneng. Itungen maneh throughput periode anyar dadi telung angka kapisah lan rembugen apa sing dibukak pamisah sing ditutup angka gabungan.

4. **Ing ngendi ing saluran kita bottleneck sejati, tahap paling alon sing nemtokake kacepetan kabeh ing hilire?** Tim asring nandur modal kanggo nyepetake tahap sing paling gampang didandani tinimbang sing sejatine mbatesi throughput total. Identifikasi tahap kanthi kombinasi paling ala saka pemanfaatan dhuwur lan laju gagal utawa skip dhuwur.

5. **Yen kita nambah kapasitas ing sumber daya bareng sing paling kendhat, apa wektu antre bakal sejatine apik, utawa panjaluk mung bakal ngembang kanggo ngisi?** Pitakon iki misahake kekurangan kapasitas sejati saka masalah panjaluk, lan jawabane ngowahi apa perbaikan sing bener iku headcount luwih akeh, wates WIP, utawa owah-owahan cara karya diprioritasake sadurunge mlebu antrean.

6. **Apa kita tau nemtokake maneh apa sing diitung "lagi diproses" utawa "wis rawuh" kanthi cara sing ndadekake dashboard katon luwih apik tanpa ngowahi apa sing sejatine kedadeyan marang karya?** Iki pantes ditakoni kanthi jujur lan spesifik, nganggo conto nyata saka taun kepungkur, tinimbang nganggep minangka kuwatir hipotetis.

## Pandhangan miturut sektor

**Startup.** Kanthi sawetara insinyur, umume antrean cukup cendhak nganti analisis antrean resmi kakehan. Kebiasaan sing migunani luwih cilik: eling nalika siji wong, asring insinyur paling senior, wis dadi sumber daya bareng de facto sing ditunggu kabeh liyane, lan anggepen kuwi masalah pemanfaatan sing pantes dijenengake sanajan tanpa model resmi ing mburine.

**Usaha cilik.** Tim usaha cilik arang butuh apa-apa sing luwih canggih tinimbang nglacak pemanfaatan ing siji utawa rong sumber daya bareng sing tenan, asring siji reviewer utawa siji saluran deploy, lan nonton titik nalika "biasane kasedhiya" meneng-meneng dadi "biasane bottleneck." Spreadsheet wis cukup; piranti khusus ora dibutuhake ing skala iki.

**Perusahaan gedhe.** Sumber daya bareng nambah kanthi cepet ing skala enterprise: tim platform pusat, papan review keamanan bareng, armada CI bareng sing nglayani puluhan tim produk. Iki persis sumber daya sing pelacakan pemanfaatan mbuktekake gunane, amarga siji sumber daya bareng sing kakehan beban bisa meneng-meneng ngrusak wektu pangiriman kanggo saben tim sing gumantung marang, lan ora ana metrik tim individu sing bakal mbukak sebab sing manggon ing njaba saluran dhewe.

**Pamarentah.** Program pangiriman multi-lembaga lan multi-vendor asring ngarahake karya liwat papan persetujuan bareng, proses akreditasi keamanan bareng, lan lingkungan uji bareng sing ora dikontrol utawa bisa diowahi ukurane dening siji tim. Analisis antrean marang gerbang bareng iki, laju rawuh, kapasitas, pemanfaatan, kerep dadi bukti paling cetha kanggo kasus bisnis nambah kapasitas utawa ngowahi cara karya dibatch sadurunge tekan gerbang.

## Conto

**Perusahaan gedhe.** Tim platform internal sawijining panyedhiya infrastruktur cloud weruh lead time kanggo owah-owahan (topik 2.10) wis mundhak ing saben tim produk sing gumantung marang armada CI bareng, sanajan ora ana tim individu sing ngowahi cara kerjane. Analisis pemanfaatan nemokake armada mlaku luwih saka 90% sibuk nalika jam inti, adoh ngluwihi titik sing diramalake teori antrean yen wektu antre tuwuh drastis tinimbang alon-alon. Tim platform nambah kapasitas CI lan ngenalake kabijakan penjadwalan fair-share supaya ora ana lonjakan kegiyatan siji tim sing bisa monopoli antrean. Wektu antre CI median mudhun luwih saka setengah sajrone sasi, bukti yen bottleneck wis dadi antrean bareng sing ora katon saka wiwitan.

**Pamarentah.** Tim layanan digital sawijining lembaga perizinan nasional nglacak pamrosesan aplikasi minangka siji angka throughput "kasus ditutup saben minggu" sajrone rong taun, lan angka kuwi katon stabil. Analisis luwih cedhak, mecah angka kuwi dadi kasus disetujoni, ditolak, lan ditinggalake pelamar sawise tundha dawa, nemokake laju ditinggalake wis meh dadi telu ing periode sing padha nalika persetujuan tetep. Hukum Little, ditrapake ing antrean caseworker, nuduhake work in process wis tuwuh adoh ngluwihi sing diwenehake rata-rata wektu pamrosesan sing dinyatakake tim, tegese kasus meneng-meneng numpuk ing status sing ora diitung minangka "nunggu." Lembaga nata ulang definisi pelacakan kasus kanggo ngitung saben kasus mbukak kanthi jujur lan nambah kapasitas caseworker sing diukur supaya pemanfaatan tetep ing ngisor 85%, saiki dilacak minangka target operasional tetep bareng angka throughput.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka nerapake analisis antrean dhasar yaiku ngowahi "saluran krasa alon" dadi keputusan spesifik lan bisa dipertahanake, nambah ruang kosong ing sumber daya bareng iki, mecah metrik gabungan iki dadi komponen nyata, tinimbang dorongan samar kanggo "kerja luwih cepet" sing kelewatan sebab sejati. Conto infrastruktur cloud ing ndhuwur, wektu antre dipotong setengah saka perbaikan kapasitas lan penjadwalan tinimbang owah-owahan prilaku tim individu, iku pola sing dihasilake analisis iki kanthi andal: perbaikane meh tansah luwih murah tinimbang njaluk saben tim hilir obah luwih cepet ngubengi bottleneck sing ora bisa dideleng.

Total biaya adopsi pancen kurang. Hukum Little lan pelacakan pemanfaatan ora butuh piranti anyar ngluwihi sing wis dijaluk topik 2.4 nganti 2.6 supaya sampeyan klumpukake: laju rawuh, work in process, lan cycle time. Investasine umume disiplin analitik, mriksa angka-angka siji marang liyane lan périodik ngeceki pemanfaatan ing sumber daya bareng sadurunge dadi regresi lead-time organisasi sabanjure sing ora diterangake.

## Anti-pola lan jebakan

- **Ngukur kapasitas sumber daya bareng supaya persis cocog karo rata-rata laju rawuhe:** njamin pemanfaatan dhuwur lan wektu antre sing mlayu saben panjaluk ora rata sanajan sedhela.
- **Nglaporake mung rata-rata wektu antre, ora tau persentil:** ndhelikake buntut dawa sing paling penting kanggo wong sing nunggu ing njerone.
- **Nggabung sukses, gagal, lan skip dadi siji angka throughput:** vektor pangakalan ing jantung topik iki. Tim sing ditekan bisa ndadekake throughput katon sehat kanthi meneng-meneng mbiyarake laju skip munggah, tiket ditinggalake, panjaluk dibuwang meneng-meneng, karya sing ora tau diitung minangka gagal. Pager pengamane yaiku nglacak laju rawuh, sukses, gagal, lan skip minangka patang angka kapisah lan katon, disiplin padha sing dijaluk topik 1.2 saka saben metrik ing buku iki, supaya laju skip sing munggah ora bisa ndhelik ing mburine grafik throughput sing rata.
- **Nganggep "wong-wong kita tansah sibuk" minangka pujian:** iku gejala pemanfaatan dhuwur, sebab utama wektu antre sing dawa lan ora bisa diprediksi.
- **Nemtokake maneh "lagi diproses" kanggo meneng-meneng nyusutake work in process:** mindhah karya menyang status sing ora diitung, "diblokir," "ditahan," tanpa ngowahi sepira suwe butuh kanggo rampung, lan ngrusak pamriksa hukum Little sing digunakake kanggo nyekel.
- **Nganggep model antrean ora butuh pangreksan sawise dibangun:** pola rawuh lan kapasitas owah terus, lan model sing wis kadaluwarsa ngasilake prediksi sing salah kanthi yakin.

## Model kematangan

- **Tingkat 1, Miwiti:** Ora ana antrean sing diukur kanthi eksplisit; wektu antre dirembug kanthi anekdot minangka "barang-barang krasa alon."
- **Tingkat 2, Ngembangake:** Laju rawuh, work in process, lan cycle time dilacak kanggo paling ora siji saluran, nanging ora tau dicek marang hukum Little utawa marang pemanfaatan ing sumber daya bareng.
- **Tingkat 3, Standarisasi:** Hukum Little minangka pamriksa konsistensi rutin ing saluran pangiriman, lan pemanfaatan dilacak kanthi eksplisit kanggo sumber daya bareng sing paling signifikan.
- **Tingkat 4, Ngatur:** Laju sukses, gagal, lan skip dilacak kanthi kapisah kanggo saben antrean signifikan, lan keputusan kapasitas nggunakake target pemanfaatan, ora mung rata-rata panjaluk.
- **Tingkat 5, Orkestrasi:** Organisasi mbentuk model saluran utamane minangka antrean saka antrean, ngidentifikasi bottleneck sejati kanthi sistematis, lan bisa nuduhake owah-owahan kapasitas utawa proses tartamtu sing digawe amarga analisis antrean, kanthi perbaikan wektu antre sing kaukur minangka bukti.

## Gagasan kanggo dirembug

1. Pilihen siji saluran pangiriman kita lan priksa apa angkane nuhoni hukum Little saiki.
2. Jenengana siji sumber daya bareng ing organisasi kita sing disetujoni umume wong "tansah sibuk," lan golekana angka pemanfaatan sejatine.
3. Kaya apa grafik throughput kita yen dipisah dadi laju sukses, gagal, lan skip kanggo kuartal kepungkur?
4. Yen kita kudu nambah kapasitas ing persis siji sumber daya bareng taun iki, endi sing, lan bukti apa sing mbenerake?

## Poin utama

- **Hukum Little**, work in process padha karo laju rawuh dikali cycle time, iku bukti, dudu heuristik, lan iku pamriksa paling murah sing kasedhiya apa metrik pangirimanmu konsisten ing njero.
- **Wektu antre tuwuh drastis, ora alon-alon, nalika pemanfaatan nyedhaki kapasitas lengkap.** Anggepen "tansah sibuk" minangka tandha peringatan, dudu pujian.
- Lacaken **laju rawuh, sukses, gagal, lan skip** kanthi kapisah; nggabung dadi siji angka throughput iku vektor pangakalan utama topik iki.
- Modelna saluran multi-tahap minangka **antrean saka antrean**, lan investasia ing tahap kanthi kombinasi paling ala saka pemanfaatan dhuwur lan laju gagal utawa skip dhuwur, dudu tahap sing paling gampang didandani.
- Pilihen pamriksa murah lan bisa diadopsi, **hukum Little lan pelacakan pemanfaatan**, tinimbang simulasi antrean lengkap sing sithik tim sing bakal njaga.

## Referensi lan bacaan luwih lengkap

- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations Research*, 1961.
- Kleinrock, Leonard. *Queueing Systems, Volume 1: Theory*. Wiley-Interscience, 1975.
- Wescott, Bob. *The Every Computer Performance Book: How to Avoid and Solve Performance Problems on the Computer Systems You Work With*. CreateSpace Independent Publishing Platform, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.
- Vacanti, Daniel S. *Actionable Agile Metrics for Predictability*. Actionable Agile Press, 2015.

# 4.4 Analisis statis lan metrik code smell

## Ringkesan lan motivasi

Piranti **[analisis statis](https://en.wikipedia.org/wiki/Static_program_analysis)** mindai kode sumber tanpa nglakokake, nandhani pola sing dingerteni gegandhengan karo cacat, kerentanan keamanan, utawa masalah pangreksan: kode sing ora bisa dijangkau, sumber daya sing ora ditutup, koersi tipe sing curiga, logika duplikat, lan kategori sing luwih amba yaiku **code smell**, pola struktural sing ora mesthi bug nanging cenderung ndadekake kode luwih angel dimangerteni, diuji, utawa diowahi kanthi aman. Analisis statis iku lapisan otomatis lan terus-terusan ing ngisor metrik sing luwih ditargetake ing topik liya bagian iki, mlaku ing saben commit lan mbukak masalah nalika dienalake tinimbang ngenteni audit périodik.

Kuwatir utama topik iki yaiku celah antarane apa sing dilaporake piranti analisis statis lan apa sing sejatine penting. Piranti bisa nandhani ewonan temuan ing basis kode gedhe, lan cacah temuan piyambak iku metrik sing ora apik, amarga nyampur preferensi gaya sepele karo risiko abot sejati, lan bisa ditekan mudhun liwat suppression gampang kaya liwat perbaikan nyata. Nilai analisis statis ora teka saka cacah temuan mentah nanging saka sepira apik organisasi nindakake triase keparahan, nyegah regresi, lan nolak godaan nganggep pertimbangan piranti minangka pengganti review manungsa tinimbang pelengkap.

Kanggo tim gedhe, analisis statis iku siji-sijine cara praktis kanggo negakake baseline kualitas kode lan kebersihan keamanan ing basis kode sing luwih gedhe tinimbang sing bisa direview manual lengkap dening tim apa wae. Organisasi enterprise lan pamarentah, sing asring ngadhepi syarat kepatuhan babagan praktik kode aman, gumantung marang analisis statis minangka bukti sing didokumentasi lan bisa diaudit yen tingkat pengawasan baseline ditrapake kanthi konsisten, ora mung nalika reviewer manungsa kebeneran weruh masalah.

## Prinsip utama

- **Cacah temuan mentah iku metrik sing ora apik piyambak.** Nyampur masalah sepele lan abot, lan bisa diakali liwat suppression tinimbang perbaikan sejati.
- **Triase keparahan luwih penting tinimbang volume.** Sawetara temuan kritis pantes perhatian luwih akeh tinimbang akeh temuan sepele.
- **Analisis statis nglengkapi review manungsa; ora ngganti.** Piranti nyekel pola; ora ngerti maksud utawa konteks bisnis.
- **Tren "masalah anyar sing dienalake" luwih bisa ditindakake tinimbang cacah backlog total.** Ngandhani apa praktik saiki saya apik utawa regresi.
- **Positif palsu ngrusak kapercayan marang piranti.** Laju positif palsu sing ora diatur nuntun tim ngabaikan temuan sakabehe, kalebu sing nyata.

## Rekomendasi

### Lacaken temuan kabobot keparahan, dudu cacah mentah

Konfigurasikna piranti analisis statismu kanggo ngklasifikasi temuan miturut keparahan (kritis, dhuwur, medium, kurang, utawa skala sing padha), lan lacaken tren kabobot keparahan tinimbang cacah total sing rata. Basis kode kanthi nol temuan kritis lan limang atus saran gaya keparahan kurang ana ing kahanan beda banget tinimbang sing kanthi seket temuan kritis lan ora ana masalah gaya babar pisan, lan cacah mentah nganggep loro iki kira-kira padha nalika ora.

### Gerbang ing temuan anyar sing dienalake, dudu ing total backlog historis

Umume basis kode sing wis mapan nggawa backlog warisan temuan sing sadurunge praktik saiki lan bakal larang banget kanggo didandani kabeh sekaligus. Tinimbang mblokir kabeh karya nganti backlog kabeh resik, gerbang CI ing apa owah-owahan tartamtu ngenalake temuan anyar ing ndhuwur ambang keparahan sing disepakati, ngidini backlog nyusut alon-alon liwat pangreksan normal nalika nyegah akumulasi luwih lanjut. Pembedaan iki nyerupai rekomendasi lantai-cakupan topik 4.2: nglindhungi saka regresi tinimbang nuntut perbaikan sing ora realistis lan sakaligus.

### Atur laju positif palsu kanthi aktif

Périodik tinjaunen conto temuan, utamane kategori apa wae kanthi volume dhuwur, lan priksa pira sing positif palsu sejati, kasus ing ngendi piranti nandhani pola sing ora sejatine bermasalah ing konteks. Setelen konfigurasi aturan kanggo nekan kategori aturan sing tenan rame lan nilai kurang khusus, tinimbang ngidini tim ngembangake kebiasaan ngabaikan output piranti sakabehe amarga kakehan kuwi gangguan. Laju positif palsu sing dhuwur lan ora diatur iku cara paling cepet kanggo ngrusak kredibilitas program analisis statis.

### Gunakna temuan analisis statis minangka dorongan kanggo review, dudu putusan otomatis

Sanajan temuan sing sah lan dudu positif palsu ora tansah njamin perbaikan otomatis lan wajib; sawetara pola sing ditandhani bisa ditampa amarga konteks spesifik sing ora bisa dideleng piranti. Bangun proses entheng supaya manungsa bisa nelaah lan salah siji ndandani utawa kanthi eksplisit lan katon ngecualekake temuan nganggo alesan sing didokumentasi, tinimbang kanthi buta negakake saben temuan minangka wajib utawa ngidini suppression meneng lan ora didokumentasi sing ngrusak nilai piranti saka wektu menyang wektu.

### Gabungna analisis statis karo metrik kualitas kode liyane ing bagian iki

Temuan analisis statis, skor kompleksitas (topik 4.1), lan data hotspot (topik 4.3) iku bukti pelengkap, dudu metrik saingan. File kanthi konsentrasi dhuwur temuan analisis statis sing durung rampung sing uga hotspot churn-kompleksitas iku calon utamane kuwat kanggo perhatian sing diprioritasake, amarga pirang-pirang sinyal mandhiri konvergen marang kesimpulan sing padha.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Cacah temuan mentah minangka metrik | Prasaja dilaporake | Nyampur masalah sepele lan abot; gampang diakali liwat suppression |
| Tren kabobot keparahan | Nggambarake risiko sejati kanthi luwih akurat | Mbutuhake pangreksan klasifikasi keparahan terus-terusan |
| Gerbang ing kabeh backlog historis | Nggedhekake kebersihan kode pungkasane | Asring ora praktis kanggo basis kode sing wis mapan; bisa mandhegake kabeh karya |
| Gerbang ing temuan anyar mung | Praktis, nyegah regresi, ngidini backlog nyusut alon-alon | Masalah warisan tetep luwih suwe tanpa rencana remediasi sing sengaja |

Ketegangan utama yaiku **ketelitian versus kepraktisan**. Kebijakan analisis statis sing nuntut kabeh backlog historis diselesekake sadurunge karya anyar apa wae diterusake iku teliti nanging biasane ora praktis kanggo basis kode apa wae kanthi sejarah nyata, lan tim ing sangisore tekanan kuwi cenderung nekan temuan sakabehe tinimbang tenan ndandani. Selesekna ketegangan kuwi kanthi gerbang kanthi ketat ing temuan anyar nalika nglakokake upaya remediasi kapisah lan dilajokake kanthi sengaja marang backlog warisan, diprioritasake nggunakake teknik keparahan lan cek silang sing disaranake topik iki lan topik 4.3.

## Pitakon kanggo dirembug karo tim

1. **Apa kita nglacak tren kabobot keparahan, utawa mung cacah temuan total mentah?** Tarik dashboard sejatimu lan priksa; cacah mentah iku standar umum ing akeh piranti lan asring butuh konfigurasi sing sengaja kanggo nampilake keparahan kanthi bener.

2. **Pira backlog warisan temuan sing durung rampung saiki, lan apa kita duwe rencana sing sengaja lan dilajokake kanggo nyuda, utawa mung nglumpuk tanpa wates?** Backlog sing ora ditangani lan meneng-meneng tuwuh iku umum lan pantes dijenengake kanthi jujur tinimbang ditinggalake ora ditliti.

3. **Pira prakiraan laju positif palsu kita kanggo kategori temuan volume paling dhuwur kita, lan apa kita wis nyetel konfigurasi aturan kanggo nanggapi?** Yen sampeyan durung tau mriksa iki, jupuken conto temuan saka kategori paling rame lan nilai kanthi jujur pira sing tenan bisa ditindakake.

4. **Apa insinyur ing tim kita percaya temuan analisis statis, utawa wis sinau ngabaikan amarga kakehan output kuwi gangguan?** Iki pitakon cek-usus langsung lan jujur sing pantes ditakoni marang tim, amarga piranti sing diabaikan ora menehi nilai nyata ora preduli kapabilitas teoretise.

5. **Kepriye saiki kita nangani temuan sing sah sing diyakini tim kudu dikecualekake amarga konteks spesifik?** Priksa apa prosesmu ndadekake iki keputusan sing katon lan didokumentasi, utawa kedadeyan liwat suppression meneng lan ora didokumentasi sing ngrusak sinyal piranti saka wektu menyang wektu.

6. **Ing ngendi temuan analisis statis, skor kompleksitas, lan data hotspot konvergen ing file utawa modul sing padha?** Cek silang telung sinyal iki kanthi eksplisit; konvergensi ing pirang-pirang metrik mandhiri iku sinyal prioritas sing luwih kuwat tinimbang siji piyambak.

## Pandhangan miturut sektor

**Startup.** Piranti analisis statis gratis lan entheng sing diintegrasekake ing CI saka wiwitan iku asuransi murah lan nyekel masalah sejati awal, sadurunge backlog warisan duwe kesempatan nglumpuk. Simpenen set aturan fokus ing kategori nilai dhuwur lan gangguan kurang tinimbang ngaktifake saben aturan sing kasedhiya langsung.

**Usaha cilik.** Umume ekosistem basa modern kalebu piranti analisis statis gratis sing mumpuni; ngaktifake ing CI nganggo set aturan standar sing wajar mbutuhake investasi sithik. Fokusna ing gerbang temuan anyar tinimbang nyoba ngrampungake backlog sing wis ana sekaligus.

**Perusahaan gedhe.** Ngatur laju positif palsu lan triase keparahan kanthi sengaja dadi penting ing skala iki, amarga piranti sing disetel ala sing ngasilake gangguan kakehan ing puluhan tim bakal diabaikan saindhenging organisasi. Investasia ing pemilik khusus kanggo konfigurasi piranti analisis statis dhewe, nganggep penyetelan aturan minangka disiplin terus-terusan tinimbang tugas persiapan sepisan.

**Pamarentah.** Temuan analisis statis, utamane sing gegandhengan karo keamanan, asring langsung relevan kanggo syarat kepatuhan lan audit. Jagaen proses sing didokumentasi lan bisa diaudit babagan kepriye temuan ditriase, didandani, utawa resmi dikecualekake nganggo pembenaran sing dicathet, amarga dokumentasi iki dhewe asring sing arep dideleng auditor njaba.

## Conto

**Perusahaan gedhe.** Dashboard analisis statis sawijining perusahaan piranti lunak wis nglumpukake luwih saka patang puluh ewu temuan sing durung rampung ing basis kode sawise pirang-pirang taun tanpa triase kabobot-keparahan, angka sing kegedhen nganti insinyur umume mandheg nyawang dashboard babar pisan. Pendekatan sing wis direvisi ngklasifikasi temuan miturut keparahan, nemokake kurang saka rong atus sing tenan kritis, lan gerbang CI khusus ing temuan kritis lan keparahan-dhuwur anyar nalika ninggalake backlog keparahan-kurang nyusut alon-alon liwat pangreksan kode normal. Sajrone nem sasi, temuan kritis wis mudhun dadi angka siji digit, lan, sing luwih penting, data survei insinyur nuduhake kapercayan anyar marang output piranti saiki nalika nampilake sinyal sing bisa diatur lan tenan bisa ditindakake tinimbang backlog sing nggegirisi lan diabaikan.

**Pamarentah.** Kebijakan keamanan rantai pasokan piranti lunak sawijining lembaga pertahanan mbutuhake pemindaian analisis statis kanthi nol temuan sing durung rampung sadurunge rilis apa wae, kebijakan sing, ing praktik, wis nuntun tim pangembangan nekan akeh temuan, kalebu sawetara masalah keamanan sejati, mung kanggo nyukupi tenggat rilis ing sangisore gerbang kabeh-utawa-ora-ana sing ora bisa ditindakake. Kebijakan sing wis direvisi mbutuhake nol temuan kritis utawa keparahan-dhuwur anyar sing dienalake dening rilis apa wae, digabung karo rencana remediasi sing didokumentasi lan dilacak lan garis wektu kanggo backlog warisan, ditinjau kuartalan dening dewan tata kelola keamanan. Pendekatan praktis lan bertahap iki loro-lorone mulihake pengawasan keamanan sejati marang kode anyar lan nggawe kemajuan nyata lan kaukur marang backlog warisan sajrone wolulas sasi, beda karo kebijakan sadurunge sing ora bisa ditindakake sing umume ngasilake suppression tinimbang perbaikan sejati.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka analisis statis sing diatur kanthi apik yaiku nyekel cacat lan kerentanan keamanan nyata sadurunge tekan produksi, kanthi biaya luwih murah banget tinimbang upaya review manungsa sing padha bakal mbutuhake kanggo cakupan sing padha. Conto lembaga pertahanan ing ndhuwur nuduhake biaya salah: kebijakan kabeh-utawa-ora-ana sing ora bisa ditindakake wis sejatine nyuda pengawasan keamanan sejati kanthi ndorong suppression, kosok baline saka maksude.

Total biaya kepemilikan kalebu piranti dhewe, asring gratis utawa murah kanggo ekosistem basa umum, lan disiplin terus-terusan triase keparahan, manajemen positif palsu, lan perencanaan remediasi backlog warisan. Disiplin terus-terusan kuwi, luwih saka piranti dhewe, sing nemtokake apa program analisis statis menehi nilai sejati lan dipercaya utawa mudhun dadi gangguan sing diabaikan.

## Anti-pola lan jebakan

- **Nganggep cacah temuan mentah minangka metrik:** nyampur masalah sepele lan abot lan gampang diakali liwat suppression.
- **Mbutuhake kabeh backlog historis rampung sadurunge karya anyar apa wae diterusake:** biasane ora praktis lan ndorong suppression tinimbang perbaikan sejati.
- **Ora nggatekake laju positif palsu:** tingkat gangguan sing ora diatur nuntun tim ngabaikan output piranti sakabehe, kalebu temuan nyata.
- **Suppression meneng lan ora didokumentasi saka temuan sing sah:** ngrusak sinyal piranti lan ora ninggalake jejak audit kanggo tujuan kepatuhan.
- **Nganggep temuan analisis statis minangka putusan otomatis tanpa review manungsa:** kelewatan konteks sing ora bisa dideleng piranti.
- **Ora tau cek silang temuan karo data kompleksitas lan hotspot:** kelewatan sinyal prioritas sing luwih kuwat sing diwenehake bukti konvergen.

## Model kematangan

- **Tingkat 1, Miwiti:** Analisis statis ora dilakokake, utawa temuan nglumpuk tanpa diatur tanpa triase keparahan utawa pelacakan tren.
- **Tingkat 2, Ngembangake:** Sawetara analisis statis mlaku ing CI, nanging triase keparahan ora konsisten lan laju positif palsu ora diatur.
- **Tingkat 3, Standarisasi:** Temuan kabobot keparahan lan CI gerbang ing temuan kritis lan keparahan-dhuwur anyar, saindhenging organisasi.
- **Tingkat 4, Ngatur:** Laju positif palsu disetel kanthi aktif, backlog warisan duwe rencana remediasi sing didokumentasi lan dilajokake, lan pengecualian katon lan didokumentasi.
- **Tingkat 5, Orkestrasi:** Temuan analisis statis, data kompleksitas, lan data hotspot rutin dicek silang kanggo prioritas investasi, lan organisasi bisa nuduhake perbaikan cacat utawa keamanan sing spesifik lan kaukur sing dilacak menyang program.

## Gagasan kanggo dirembug

1. Kaya apa tren kabobot-keparahan kita saiki, lan apa saya apik utawa saya ala?
2. Pira gedhe backlog temuan warisan kita, lan apa kita duwe rencana sing sengaja kanggo nyuda?
3. Pira prakiraan laju positif palsu kita kanggo kategori temuan paling rame kita?
4. Apa insinyur ing tim kita saiki percaya utawa ngabaikan output analisis statis kita?
5. Ing ngendi temuan analisis statis konvergen karo data kompleksitas utawa hotspot ing basis kode kita?

## Poin utama

- Lacaken **tren kabobot-keparahan**, dudu cacah temuan mentah, sing nyampur masalah sepele lan abot.
- Gerbang CI ing **temuan anyar sing dienalake**, dudu kabeh backlog historis, kanggo nyegah regresi tanpa nuntut perbaikan sing ora praktis lan sekaligus.
- Atur **laju positif palsu** kanthi aktif; gangguan sing ora diatur ngrusak kapercayan marang piranti lan nuntun temuan diabaikan sakabehe.
- Perlakokna temuan minangka **dorongan kanggo review manungsa**, kanthi pengecualian sing katon lan didokumentasi, dudu putusan otomatis utawa suppression meneng.
- Cek silang analisis statis karo **data kompleksitas lan hotspot** (topik 4.1, 4.3) kanggo bukti prioritas konvergen lan luwih kuwat.

## Referensi lan bacaan luwih lengkap

- *Static Program Analysis*, dening Anders Møller lan Michael I. Schwartzbach (dhasar teoretis lan praktis teknik analisis statis).
- Pituduh OWASP babagan static application security testing (SAST), bagean saka sumber daya OWASP Foundation sing luwih amba babagan praktik pangembangan piranti lunak aman.
- *Refactoring: Improving the Design of Existing Code*, dening Martin Fowler (katalog code smell sing dijupuk akeh piranti analisis statis).
- *Working Effectively with Legacy Code*, dening Michael Feathers (ngatur backlog warisan masalah kualitas ing basis kode sing wis mapan).

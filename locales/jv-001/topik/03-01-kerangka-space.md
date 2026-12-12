# 3.1 Kerangka SPACE

## Ringkesan lan motivasi

[Kerangka SPACE](https://queue.acm.org/detail.cfm?id=3454124), diterbitake taun 2021 dening peneliti Nicole Forsgren, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, lan Jenna Butler, dibangun kanggo njawab masalah spesifik: metrik [produktivitas pangembang](https://en.wikipedia.org/wiki/Productivity) angka tunggal, baris kode, cacah commit, story point, gampang banget diakali lan rutin nyasarake. SPACE ngusulake ngukur ing limang dimensi: **Satisfaction and well-being** (kepuasan lan kesejahteraan), **Performance** (kinerja), **Activity** (aktivitas), **Communication and collaboration** (komunikasi lan kolaborasi), lan **Efficiency and flow** (efisiensi lan alur). Ora ana siji aksara sing dikarepake ngadeg piyambak; sumbangan nyata kerangka yaiku disiplin nyekel kabeh lima ing pandelengan bebarengan, supaya tim ora bisa katon produktif ing siji sumbu kanthi meneng-meneng ngrusak sumbu liyane.

Iki penting amarga produktivitas pangembang dudu siji perkara. Tim bisa banget aktif (akeh commit, akeh pull request) nalika kinerjane ala (karya ora ngobahake asil sing penting). Tim bisa kinerja apik ing jangka cendhak nalika kepuasan ambruk, indikator utama attrition lan ambruke kualitas sing muncul pirang-pirang sasi mengko. Wawasan SPACE, sing langsung dibangun ing topik 1.2 lan topik 1.3 buku iki, yaiku dimensi apa wae saka iki, yen dikejar minangka target mandhiri, bakal diakali kanthi ngorbanake liyane, lan kerangka ana khusus kanggo ndadekake kompromi kuwi katon sadurunge nyebabake karusakan nyata.

Kanggo tim gedhe, SPACE menehi pimpinan kosakata bareng kanggo rembugan sing biasane standar menyang dimensi apa wae sing paling gampang diukur, meh tansah aktivitas. Organisasi enterprise sing mbandhingake produktivitas ing akeh tim butuh kerangka sing tahan marang tarikan kanggo ngitung commit; organisasi pamarentah sing ngadhepi tekanan rekrutmen lan retensi ing pasar tenaga kerja sing kompetitif butuh data kepuasan lan kesejahteraan kanthi serius padha karo data pangiriman, amarga kélangan insinyur sing berpengalaman amarga burnout regane luwih mahal tinimbang output sprint apa wae sing bisa diirit.

## Prinsip utama

- **Ora ana siji dimensi SPACE sing bisa dipercaya piyambak.** Nilai kerangka teka khusus saka ngukur pirang-pirang bebarengan.
- **Paling ora siji metrik saka paling ora telung dimensi, nyampur sumber subyektif lan obyektif, iku minimum kanggo gambaran imbang.** Set metrik sing ditarik sakabehe saka siji dimensi utawa siji jinis data ora tenan nggunakake SPACE.
- **Aktivitas iku dimensi sing paling cenderung disalahgunakake minangka proksi mandhiri.** Paling gampang diukur lan paling kurang makili nilai nyata piyambak.
- **Pangukuran tingkat tim lan tingkat individu butuh perlakuan beda.** SPACE dirancang utamane kanggo wawasan tingkat tim lan sistem, dudu kartu skor individu.
- **Limang dimensi saling ngganggu.** Owah-owahan sing nambah siji bisa ngrusak liyane, lan kerangka ana kanggo nyekel kompromi kuwi.

## Rekomendasi

### Bangunen set metrikmu saka paling ora telung dimensi sadurunge percaya

Aja ngadopsi SPACE kanthi milih siji dimensi favorit, biasane aktivitas utawa kinerja, banjur nganggep rampung. Pilihen kanthi sengaja paling ora siji metrik saka paling ora telung saka limang dimensi, nyampur instrumentasi obyektif (topik 1.5) karo data survei subyektif (topik 3.7), sadurunge nyajikake kesimpulan apa wae babagan produktivitas tim. Komposisi minimum iki sing nyegah SPACE ambruk bali dadi masalah proksi tunggal sing dirancang diatasi.

### Perlakokna metrik aktivitas minangka konteks, ora tau minangka judhul

Cacah commit, baris kode, lan cacah pull request iku data dimensi aktivitas SPACE sing sah, nanging ora kena dadi metrik utama utawa tunggal sing dipresentasekake babagan produktivitas tim. Gunakna data aktivitas kanggo menehi konteks marang dimensi liyane, umpamane nyathet yen penurunan aktivitas ketepakan karo kenaikan kepuasan amarga tim pungkasane duwe ruang kanggo nyicil utang teknis, tinimbang minangka putusan mandhiri. Topik 3.4 mbahas risiko spesifik dimensi iki kanthi jero.

### Trapna SPACE ing tingkat tim lan sistem, dudu tingkat individu

Riset asli SPACE lan adopsi industri sabanjure loro-lorone nganggep kerangka minangka lensa kanggo mangerteni produktivitas tim lan organisasi, dudu kartu skor kinerja individu. Nerapake dimensi SPACE kanggo meringkat individu, utamane dimensi aktivitas, nggawe maneh persis risiko pangakalan sing diperingatake topik 1.2 lan salah nerapake kerangka sing ora tau divalidasi kanggo panggunaan kuwi.

### Waspadai kompromi ing antarane dimensi, ora mung gerakan ing njero siji

Daya diagnostik nyata kerangka teka saka nonton kepriye dimensi obah relatif marang siji liyane. Metrik kinerja sing munggah bareng kepuasan sing mudhun iku tandha peringatan sing pantes diselidiki langsung, bisa nuduhake kacepetan sing ora lestari. Metrik aktivitas sing munggah bareng kinerja sing rata utawa mudhun nuduhake kesibukan tinimbang kemajuan sejati. Tinjau kabeh limang dimensi bebarengan ing ritme tetep khusus kanggo nyekel pola lintas dimensi iki, ora mung mriksa saben angka piyambak.

### Campuren ritme kanthi cocog ing saindhenging dimensi

Sawetara dimensi SPACE owah alon lan paling apik diukur périodik (kepuasan, biasane siklus survei kuartalan); liyane owah cepet lan entuk manfaat saka pelacakan sing luwih kerep lan otomatis (aktivitas, efisiensi lan alur, loro-lorone umume bisa diinstrumentasi saka sistem sing ana). Cocogna ritme pangukuranmu karo laju owah alami saben dimensi tinimbang meksa saben metrik menyang jadwal pelaporan sing padha.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Set metrik siji-dimensi (biasane aktivitas) | Prasaja, murah, wis dikenal | Gampang diakali, kelewatan biaya manungsa saka praktik sing ora lestari |
| Adopsi SPACE limang-dimensi lengkap | Imbang, tahan pangakalan siji-sumbu, nyekel kompromi | Mbutuhake investasi instrumentasi lan survei luwih akeh |
| Penerapan SPACE tingkat tim | Cocog karo panggunaan kerangka sing wis divalidasi, nglindhungi individu saka salah penerapan | Ora bisa njawab pitakon tingkat individu sing kadhang dikarepake pimpinan |
| Penerapan SPACE tingkat individu | Krasa luwih bisa ditindakake langsung kanggo sawetara manajer | Salah nerapake kerangka; risiko pangakalan lan semangat kuwat |

Ketegangan utama yaiku **kelengkapan pangukuran versus biaya lan kompleksitas**. Implementasi SPACE sing lengkap lan imbang mbutuhake instrumentasi luwih akeh, upaya desain survei luwih akeh, lan disiplin luwih akeh kanggo nglebokake kabeh limang dimensi bebarengan tinimbang dashboard aktivitas prasaja. Selesekna ketegangan kuwi kanthi miwiti saka set sing tenan minimal nanging imbang, paling ora siji metrik saka paling ora telung dimensi, tinimbang nglewati disiplin kerangka babar pisan utawa nyoba versi lengkap lan sarwa-diinstrumentasi saka kabeh limang dimensi ing dina pisanan.

## Pitakon kanggo dirembug karo tim

1. **Apa set metrik produktivitas kita saiki narik saka paling ora telung dimensi SPACE, utawa didominasi data aktivitas piyambak?** Auditen dashboardmu marang limang dimensi kanthi eksplisit; umume organisasi, yen dinilai jujur, luwih abot aktivitas tinimbang sing disadari.

2. **Apa kita tau weruh siji dimensi SPACE nambah nalika liyane meneng-meneng mudhun, lan apa kita ngerti nalika kuwi?** Kompromi lintas dimensi iki persis sing dirancang dicekel kerangka. Delengen mundur setaun kepungkur kanggo periode nalika metrik pangiriman nambah lan takon apa sing ditunjukake data kepuasan utawa kesejahteraan ing jendela sing padha.

3. **Apa data SPACE tau dienggo, sanajan ora resmi, kanggo ngevaluasi utawa mbandhingake individu tinimbang tim?** Iki salah nerapake kerangka lan ngundang pangakalan. Jujura babagan kepriye metrik iki sejatine dirembug ing praktik, ora mung kepriye kebijakan nyatakake kudu dienggo.

4. **Kepriye kita bakal weruh yen tim nambah metrik kinerjane kanthi ngorbanake kacepetan sing ora lestari?** Tanpa data kepuasan lan kesejahteraan sing ditinjau bareng data kinerja, kompromi jinis iki ora katon nganti muncul minangka attrition utawa ambruke kualitas pirang-pirang sasi mengko.

5. **Apa ritme pangukuran kita kanggo saben saka limang dimensi, lan apa cocog karo sepira cepet saben dimensi sejatine owah?** Survei kepuasan kuartalan dipasangake karo data aktivitas wektu nyata iku ora cocog ritme sing wajar; ritme padha ditrapake ing kabeh limang tanpa dipikir ora.

6. **Yen manajer rekayasa anyar gabung sesuk lan mung ndeleng dashboard kita, apa dheweke bakal entuk gambaran produktivitas tim sing imbang, utawa sing miring?** Iki ujian praktis apa set metrikmu sejatine entuk imbang SPACE, utawa mung ngisyaratake kerangka nalika tetep didominasi aktivitas ing praktik.

## Pandhangan miturut sektor

**Startup.** Implementasi limang-dimensi lengkap biasane kakehan kanggo sawetara insinyur sing ngobrol saben dina lan bisa ngrasakake kesehatan kepuasan lan kolaborasi langsung. Siji kebiasaan sing pantes diadopsi awal yaiku nolak tarikan menyang metrik aktivitas wae nalika tim wiwit tuwuh ngluwihi ukuran ing ngendi kesadaran ora resmi nutupi kabeh.

**Usaha cilik.** Tanpa fungsi analitik wong khusus, simpenen prasaja: pasangna data pangiriman apa wae sing wis sampeyan duwe (topik 2.10) karo cek-in singkat, ora resmi, lan rutin babagan kepuasan, sanajan survei pulse siji pitakon prasaja. Pasangan minimal kuwi wis nyekel disiplin inti kerangka luwih apik banget tinimbang dashboard aktivitas wae.

**Perusahaan gedhe.** Iki panggonan kerangka lengkap mbuktekake kompleksitase. Standarisasikna set metrik SPACE sing imbang ing antarane tim supaya pimpinan bisa mbandhingake produktivitas kanthi adil tinimbang standar menyang tim sing duwe grafik commit sing paling nyengsemake, lan investasia ing infrastruktur survei sing dibahas topik 3.7 supaya data kepuasan lan kolaborasi bisa dipercaya kaya instrumentasi obyektif.

**Pamarentah.** Tekanan rekrutmen lan retensi, utamane ing ngendi gaji sektor publik ora tansah bisa saingan karo tawaran sektor swasta, ndadekake data kepuasan lan kesejahteraan perkara strategis sejati, dudu tambahan lunak. Anggepen SPACE kanthi serius padha karo metrik pangiriman ing perencanaan tenaga kerja lan pembenaran anggaran, amarga biaya kélangan insinyur berpengalaman amarga burnout diukur ing pirang-pirang sasi pengetahuan institusional sing ora bisa langsung diwenehake pengganti.

## Conto

**Perusahaan gedhe.** Pimpinan rekayasa sawijining perusahaan piranti lunak wis pirang-pirang taun nglacak cacah commit lan story point sing rampung minangka sinyal produktivitas utamane. Sawise ngadopsi set metrik SPACE sing luwih lengkap, kalebu survei kepuasan kuartalan lan analisis jaringan kolaborasi (topik 3.5), pimpinan nemokake yen tim kanthi angka aktivitas paling dhuwur uga duwe skor kepuasan paling kurang lan laju attrition sukarela paling dhuwur sajrone taun sabanjure. Angka aktivitas piyambak wis aktif nyasarake; gambaran sing luwih lengkap nuntun menyang pangurangan sengaja beban kerja bebarengan tim kuwi (prinsip WIP topik 2.5 sing ditrapake ing tingkat manungsa) lan pemulihan sing kaukur ing kepuasan lan, pungkasane, kinerja sing lestari.

**Pamarentah.** Lembaga layanan digital nasional, saingan kanggo bakat rekayasa nglawan gaji sektor swasta sing ora bisa ditandhingi, ngadopsi set metrik SPACE imbang khusus kanggo mbangun kasus investasi retensi non-moneter: piranti sing luwih apik, wektu fokus sing dilindhungi, lan gesekan proses sing suda. Data survei kepuasan sing digabung karo metrik efisiensi lan alur (topik 3.6) nuduhake yen frekuensi gangguan, dudu kompensasi, iku prediktor paling kuwat niat-metu ing data wawancara metu. Investasi lembaga sabanjure ing kebijakan wektu fokus sing dilindhungi, dibenerake langsung dening data SPACE iki, gegandhengan karo perbaikan retensi sing kaukur sajrone wolulas sasi sabanjure.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka ngadopsi SPACE sacara lengkap yaiku attrition sing dihindari lan ambruke kualitas amarga burnout sing dihindari, loro-lorone luwih larang banget tinimbang biaya instrumentasi kerangka. Set metrik aktivitas-wae bisa katon apik banget setaun utawa rong taun nganti biaya manungsa nyekel sekaligus, ing titik kuwi biaya ngganti keahlian sing ilang lan mbangun maneh kesehatan tim ngungkuli kauntungan produktivitas apa wae sing katon dituduhake set metrik sing sempit.

Total biaya kepemilikan kalebu infrastruktur survei (topik 3.7) lan disiplin nglebokake kabeh limang dimensi bebarengan tinimbang standar menyang sing paling gampang. Biaya kuwi pancen sepadan dibayar: conto enterprise ing ndhuwur nuduhake pola nyata lan bisa ditemokake, aktivitas dhuwur nutupi risiko attrition dhuwur, sing set metrik sing luwih sempit ora bakal tau mbukak nganti karusakan wis kedadeyan.

## Anti-pola lan jebakan

- **Ngadopsi SPACE mung jeneng nalika tetep didominasi aktivitas ing praktik:** mode gagal paling umum, lan ngalahake kabeh tujuan kerangka.
- **Nerapake dimensi SPACE marang kartu skor individu:** salah nerapake kerangka sing divalidasi kanggo wawasan tingkat tim lan sistem.
- **Nelaah dimensi kanthi kapisah tinimbang nonton kompromi lintas dimensi:** kelewatan pola sing dirancang khusus dicekel SPACE.
- **Meksa saben dimensi menyang ritme pangukuran sing padha:** mbuwang upaya ing dimensi sing owah alon lan kurang ngukur sing owah cepet.
- **Nganggep skor survei kepuasan tunggal cukup tanpa data obyektif:** ilang imbang antarane sumber subyektif lan obyektif sing dijaluk kerangka.
- **Ora nggatekake tren sing saya ala ing siji dimensi amarga liyane katon apik:** persis kegagalan sing disiplin lintas dimensi kerangka ana kanggo nyegah.

## Model kematangan

- **Tingkat 1, Miwiti:** Produktivitas diukur liwat metrik aktivitas wae, tanpa data kepuasan, kolaborasi, utawa efisiensi sing diklumpukake.
- **Tingkat 2, Ngembangake:** Sawetara dimensi tambahan diukur sacara ora resmi, nanging ora ana review lintas dimensi sing konsisten lan ora ana standar komposisi minimum.
- **Tingkat 3, Standarisasi:** Set metrik imbang sing narik saka paling ora telung dimensi SPACE ditrapake kanthi konsisten ing tingkat tim saindhenging organisasi.
- **Tingkat 4, Ngatur:** Kabeh limang dimensi ditinjau bebarengan ing ritme rutin, kompromi lintas dimensi diselidiki kanthi aktif, lan kerangka menehi informasi marang keputusan staf lan proses nyata.
- **Tingkat 5, Orkestrasi:** Data SPACE langsung mbentuk perencanaan tenaga kerja lan investasi retensi, lan organisasi bisa nuduhake intervensi tartamtu, diinformasikake pola lintas dimensi, sing kanthi kaukur nambah pangiriman lan kesejahteraan pangembang bebarengan.

## Gagasan kanggo dirembug

1. Dimensi SPACE endi sing paling kurang diukur ing set metrik kita saiki?
2. Apa kita tau weruh aktivitas tim munggah nalika kepuasan meneng-meneng mudhun?
3. Kepriye kita bakal nyekel tim sing nukar kelestarian jangka dawa karo output jangka cendhak saiki?
4. Apa ana data sing cedhak karo SPACE sing saiki dienggo kanggo ngevaluasi individu tinimbang tim?
5. Kaya apa dashboard produktivitas sing tenan imbang kanggo kita, kanthi konkret?

## Poin utama

- SPACE ngliputi limang dimensi, **Satisfaction and well-being, Performance, Activity, Communication and collaboration, lan Efficiency and flow**, lan ora ana siji sing bisa dipercaya piyambak.
- Bangunen set metrik saka **paling ora telung dimensi**, nyampur sumber data obyektif lan subyektif.
- Perlakokna **metrik aktivitas minangka konteks**, ora tau minangka sinyal produktivitas judhul (topik 3.4).
- Trapna SPACE ing **tingkat tim lan sistem**, dudu minangka kartu skor individu.
- Tinjaunen dimensi bebarengan, nonton **kompromi lintas dimensi**, ora mung gerakan ing njero siji.

## Referensi lan bacaan luwih lengkap

- Forsgren, Nicole, Margaret-Anne Storey, Chandra Maddila, Thomas Zimmermann, Brian Houck, lan Jenna Butler, "The SPACE of Developer Productivity," *ACM Queue* (2021): makalah kerangka SPACE asli.
- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (dhasar riset sing dienggo bareng karo metrik DORA).
- *Peopleware: Productive Projects and Teams*, dening Tom DeMarco lan Timothy Lister (kasus klasik kanggo nganggep produktivitas pangembang minangka pitakon manungsa, dudu murni mekanis).
- *Drive: The Surprising Truth About What Motivates Us*, dening Daniel H. Pink (riset motivasi sing relevan kanggo pangukuran kepuasan lan kesejahteraan).

# 2.8 Metrik aliran nilai Lean

## Ringkesan lan motivasi

Saben metrik sing wis dibahas bagian iki nganti saiki, flow time, flow load, cycle time, pemanfaatan, asale saka piranti sing luwih tuwa: lima pangukuran dhasar pemetaan aliran nilai **[Lean](https://en.wikipedia.org/wiki/Lean_manufacturing)** klasik, sing dikembangake ing Toyota lan digeneralisasi ing manufaktur, operasi, lan pangiriman layanan sadurunge piranti lunak ngadopsi. **Lead time (LT)** iku total wektu jam saka nalika karya dijaluk nganti dikirim. **Process time (PT)** iku wektu kerja langsung sing sejatine dienggo kanggo siji unit. **Cycle time (CT)** iku rata-rata wektu sing dibutuhake kanggo ngrampungake siji simpul utawa fase ing aliran. **Percent complete and accurate (%C/A)** iku persentase unit sing bisa diproses tim hilir tanpa butuh rework. **Takt time** iku wektu maksimal sing bisa ditampa kanggo ngrampungake siji unit supaya cocog resik karo panjaluk pelanggan.

Topik iki ana amarga rekayasa piranti lunak ora nemokake gagasan-gagasan iki, nanging nyilih, lan panyilihan kadhang nggunakake tembung padha kanggo perkara sing rada beda. Cycle time buku iki dhewe (topik 2.6) ngukur tahap rekayasa owah-owahan khusus, coding, review, test, deploy, dene CT klasik Lean luwih umum "rata-rata wektu saben simpul" sing ditrapake ing proses apa wae. Flow time (topik 2.4) iku jeneng buku iki kanggo apa sing diarani Lean lead time. Ngerti pemetaane penting amarga pembaca saka latar Lean Six Sigma, umum ing manufaktur, logistik, kesehatan, lan operasi pamarentah, bakal nggunakake istilah-istilah persis iki karo makna asline, lan tim piranti lunak sing ora nganggo basa padha ngilangake jembatan gampang lan didhukung bukti marang kolega ing njaba rekayasa.

Kanggo tim gedhe, %C/A iku metrik paling kurang dienggo ing topik iki. Nyekel perkara sing ora dicekel metrik alur ing topik 2.3 lan 2.4: pira saka apa sing diasilake tahap bisa dienggo tahap sabanjure tanpa dibalekake. Digulung ing sak aliran nilai multi-tahap, konsep sing diarani manufaktur **rolled throughput yield**, %C/A mbukak kepriye rework nambah kanthi ora katon ing serah-terima, pola sing utamane cenderung dialami organisasi enterprise kanthi saluran dawa lan multi-tim lan program pamarentah kanthi pirang-pirang gerbang persetujuan lan arang diukur langsung.

## Prinsip utama

- **Lima metrik iki ana sadurunge piranti lunak lan digeneralisasi ngluwihi.** Iki kosakata umum sing wis fasih dienggo pemangku kepentingan terlatih Lean Six Sigma, umum ing enterprise gedhe lan operasi pamarentah.
- **Tabrakan terminologi iku nyata lan pantes dijenengake kanthi eksplisit.** Cycle time buku iki (topik 2.6) lan CT klasik Lean gegandhengan nanging ora padha; dokumentasikna pemetaane supaya rembugan lintas fungsi ora meneng-meneng ngomong sing beda.
- **%C/A kudu digulung ing saben tahap, ora diukur sepisan ing pungkasan.** Rework sing dienalake awal ing aliran lan dicekel pungkasan ora katon marang metrik sing mung diukur ing pangiriman pungkasan.
- **Takt time ngowahi perencanaan kapasitas mubeng panjaluk, dudu upaya.** Pitakon geser saka "sepira cepet kita bisa" dadi "sepira cepet kita kudu," sing nyambung langsung karo pemanfaatan (topik 2.7) lan flow load (topik 2.4).
- **Iki metrik diagnostik, dudu metrik kesombongan.** Saben ana kanggo njawab pitakon operasional spesifik, dudu ngasilake angka nyengsemake kanggo dashboard.

## Rekomendasi

### Petakna aliran nilaimu karo kabeh lima metrik Lean sadurunge ngadopsi kerangka khusus piranti lunak

Itungen lead time, process time, cycle time, %C/A, lan takt time kanggo conto karya representatif sing mlaku liwat aliran nilaimu sadurunge numpuk metrik Flow Framework dhewe (topik 2.3 lan 2.4) ing ndhuwur. Iki menehi baseline sing bisa langsung dimangerteni pemangku kepentingan sing paham Lean Six Sigma, lan asring mbukak dominasi wektu antre padha sing diterangake topik 2.5, dijlentrehake nganggo kosakata sing ana sadurunge lan bakal langgeng ngluwihi kerangka piranti lunak apa wae.

### Gulungen percent complete and accurate kanthi perkalian ing saben tahap

Ukuren %C/A ing saben tahap kanthi kapisah, banjur kaliken persentase tingkat tahap bareng-bareng kanggo entuk rolled throughput yield aliran nilai. Telung tahap sing saben dhewe mlaku 90% complete and accurate nambah dadi kira-kira 73% sakabehe, angka sing ora padha karo laporan tahap tunggal apa wae lan biasane sing luwih jujur. Itungan tunggal iki cara paling cepet kanggo mbukak pira rework sing sejatine diserep saluran multi-tahap.

### Tetepna takt time kanthi eksplisit saka data panjaluk pelanggan nyata, dudu saka kapasitas

Itungen takt time minangka wektu kerja sing kasedhiya dibagi panjaluk pelanggan ing periode kuwi, kanthi sengaja ora gumantung sepira cepet timmu kebeneran bisa kerja saiki. Bandhingna process time lan cycle time sing diukur karo angka iki: process time sing nyaman ing ngisor takt time nuduhake kelonggaran sehat, dene cycle time sing ngluwihi takt time iku bukti konkret lan kaukur saka kekurangan kapasitas, dudu mung rasa yen ketinggalan.

### Dokumentasikna pemetaan antarane istilah Lean lan kosakata buku iki dhewe

Yen organisasimu wis mbukak program Lean Six Sigma ing njaba piranti lunak, utawa yen rekayasa lapor marang pimpinan sing fasih ing kosakata kuwi, tulisen pemetaane kanthi eksplisit ing piagam metrikmu (topik 1.4): flow time buku iki iku lead time Lean, cycle time buku iki (topik 2.6) iku penerapan spesifik CT Lean sing luwih umum, lan wektu aktif buku iki (topik 2.5) iku process time Lean. Dokumen tunggal iki nyegah pasulayan bola-bali lan nilai kurang babagan angka sapa sing "nyata."

### Gunakna %C/A minangka pager pengaman bareng flow velocity, dudu panggantine

Pasangna rolled throughput yield karo flow velocity (topik 2.3) kanthi cara padha buku iki masangake saben metrik kacepetan karo pager pengaman stabilitas. Cacah item sing mundhak karo %C/A gulungan sing mudhun tegese aliran nilai ngirim luwih akeh unit sing saya butuh rework mengko, persis pola kacepetan-tanpa-kualitas sing diperingatake topik 1.2 marang saben kulawarga metrik kanggo dijaga.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Metrik Lean klasik wae (LT, PT, CT, %C/A, takt time) | Kosakata universal; bisa dienggo ing tim piranti lunak lan non-piranti lunak padha | Ora khusus piranti lunak; butuh terjemahan kanggo tahap khusus rekayasa |
| Metrik Flow Framework wae (topik 2.3, 2.4) | Dibangun khusus kanggo aliran nilai piranti lunak lan visibilitas jinis item | Ora kenal marang pemangku kepentingan terlatih Lean Six Sigma ing njaba rekayasa |
| Loro-lorone, karo pemetaan eksplisit sing didokumentasi | Ngomong loro kosakata; jembatan lintas fungsi paling kuwat | Mbutuhake disiplin ing wiwitan nulis pemetaan lan njaga tetep anyar |
| %C/A diukur mung ing pangiriman pungkasan | Prasaja, siji angka | Ndhelikake rework sing dienalake lan dicekel luwih awal ing aliran |

Ketegangan utama yaiku **universalitas versus kekhususan**. Metrik Lean klasik langsung bisa diwaca sapa wae sing duwe pengalaman manufaktur, operasi, utawa Six Sigma, nanging ora dirancang kanthi nggatekake tahap khusus piranti lunak, code review, pengujian otomatis, persetujuan deployment. Selesekna ketegangan kuwi kanthi nggunakake metrik Lean minangka kosakata baseline bareng kanggo rembugan lintas fungsi lan eksekutif, lan metrik Flow Framework dhewe (topik 2.3 lan 2.4) kanggo karya diagnostik khusus piranti lunak sing ditindakake tim rekayasa saben dina.

## Pitakon kanggo dirembug karo tim

1. **Apa kita bisa ngitung kabeh lima metrik Lean klasik kanggo aliran nilai kita saiki, utawa mung duwe sawetara?** Umume tim piranti lunak duwe padha karo flow time lan cycle time nanging durung tau ngitung process time, %C/A, utawa takt time kanthi eksplisit. Identifikasi endi saka lima sing sejatine ilang sadurunge nganggep celah kuwi cilik.

2. **Apa kita tau nggulung %C/A ing saben tahap aliran nilai kita, utawa mung diukur ing pangiriman pungkasan?** Pangukuran tunggal ing pungkasan aliran ndhelikake persis rework sing nambah sing dirancang dibukak itungan rolled throughput yield topik iki. Cobanen itungan gulungan nganggo data nyata.

3. **Apa kita ngerti takt time kita, diitung saka panjaluk pelanggan nyata, lan kepriye cycle time sing diukur dibandhingake karo kuwi?** Umume tim durung tau ndadekake perbandingan iki eksplisit, tegese rembugan kapasitas tetep anekdot tinimbang kaukur.

4. **Yen pemangku kepentingan terlatih Lean Six Sigma saka njaba rekayasa takon babagan cycle time kita, apa kita yakin tegese padha karo sing dimaksud?** Cycle time buku iki (topik 2.6) lan CT klasik Lean gegandhengan nanging ora padha. Rembugen apa bedane iki tau nyebabake salah paham nyata ing organisasimu.

5. **Apa rolled throughput yield kita tau tenan luwih kurang tinimbang %C/A sing dilaporake tahap tunggal apa wae?** Yen sampeyan durung tau ngitung gulungan, rembugen apa sing bakal dideleng lan banjur cek marang data nyata.

6. **Apa organisasi kita wis mbukak program Lean utawa Six Sigma ing njaba piranti lunak sing bisa dilaras tinimbang njaga kosakata kapisah lan ora nyambung?** Akeh enterprise lan lembaga pamarentah wis duwe infrastruktur iki; priksa apa rekayasa tau sejatine nyambung karo.

## Pandhangan miturut sektor

**Startup.** Pemetaan aliran nilai Lean lengkap arang pantes upacara ing skala iki, nanging takt time pantes dimangerteni sacara ora resmi: ngerti kira-kira sepira cepet tim kudu obah kanggo cocog karo panjaluk pelanggan nyata, dudu kacepetan internal sakenane, nyegah mbangun kapasitas kakehan awal banget lan kurang mbangun sawise pertumbuhan teka.

**Usaha cilik.** %C/A iku sing paling langsung migunani saka lima metrik ing kene, amarga langsung njawab "pira sing kita kirim butuh dilakoni maneh," pitakon sing dirasakake banget pemilik lan tim cilik tanpa tansah duwe angka. Lacaken sacara ora resmi kanggo siji utawa rong proses kritis sadurunge nandur modal ing apa wae sing luwih rumit.

**Perusahaan gedhe.** Iki panggonan kosakata Lean klasik mbuktekake gunane, amarga enterprise gedhe kerep banget wis mbukak program Lean Six Sigma ing operasi, divisi cedhak manufaktur, utawa layanan bareng, lan rekayasa sing nganggo basa padha entuk jembatan langsung lan kredibel menyang fungsi kuwi tinimbang kudu mbenerake set metrik kapisah lan mung piranti lunak saka nol.

**Pamarentah.** Lembaga pamarentah, utamane sing duwe akar ing fungsi regulasi, cedhak manufaktur, utawa logistik, kerep duwe mandat Lean utawa perbaikan proses sing wis ana. Mbingkai aliran nilai layanan digital nganggo istilah klasik padha, lead time, process time, %C/A, takt time, sing wis dienggo kantor perbaikan proses lembaga asring dadi cara paling cepet kanggo entuk dhukungan institusional sejati kanggo upaya modernisasi piranti lunak.

## Conto

**Perusahaan gedhe.** Divisi piranti lunak internal sawijining perusahaan manufaktur wis pirang-pirang taun berjuang supaya metrik rekayasa digatekake serius dening tim pimpinan operasi sing fasih Lean Six Sigma saka lantai pabrik. Mbingkai maneh saluran pangiriman divisi nganggo lima metrik klasik padha, ngitung lead time, process time, cycle time, %C/A, lan takt time kanggo aliran nilai piranti lunake, langsung ndadekake angka divisi bisa diwaca pimpinan operasi kanggo pisanan. Itungan rolled throughput yield ing papat tahap saluran mbukak %C/A nyata 61%, adoh ing ngisor angka sing dilaporake tahap individu apa wae, sing dadi dhasar bukti inisiatif pangurangan rework sing didanai pimpinan operasi sajrone kuartal sing padha.

**Pamarentah.** Tim perizinan digital sawijining dinas transportasi negara bagian, lapor menyang lembaga kanthi kantor perbaikan proses Lean sing wis suwe, durung tau ngajak kantor kuwi amarga metrike dhewe nganggo basa khusus piranti lunak sing ora dikenali kantor. Sawise nerjemahake aliran nilai perizinan dadi lead time, process time, lan %C/A, kantor perbaikan proses ngidentifikasi yen kendala nyata tim dudu kacepetan rekayasa nanging tahap review hukum hilir sing mlaku adoh ing ngisor takt time efektife dibandhingake panjaluk izin, temuan sing kantor siap tumindak langsung amarga dibingkai nganggo istilah sing wis dikenal.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka ngadopsi kosakata Lean klasik bareng metrik khusus piranti lunak buku iki yaiku jembatan sing kredibel lan langsung menyang keahlian lan pendanaan perbaikan proses sing asring wis ana ing panggonan liya ing organisasi gedhe. Conto perusahaan manufaktur ing ndhuwur, entuk pendanaan pangurangan rework sajrone kuartal sing padha pambingkaian maneh ndadekake kasus bisa diwaca, iku pola sing dihasilake pendekatan topik iki kanthi andal: wawasan kuwi ora anyar, nanging kosakata sing ndadekake bisa ditindakake marang pamirsa sing bener.

Total biaya kepemilikan kurang: lima metrik iki ora butuh instrumentasi anyar ngluwihi sing wis diklumpukake topik 2.4 nganti 2.6, ditambah klasifikasi rework %C/A sing biasane tambahan prasaja ing pelacakan cacat lan flow item sing wis ana (topik 2.2). Investasi utama yaiku terjemahan, nulis pemetaan antarane istilah buku iki lan istilah klasik Lean, sing mbayar dhewe nalika pisanan nyegah salah paham lintas fungsi.

## Anti-pola lan jebakan

- **Ngukur %C/A mung ing pangiriman pungkasan:** vektor pangakalan ing jantung topik iki. Tim bisa nglaporake %C/A tahap pungkasan sing dhuwur dene tahap sadurunge meneng-meneng ngasilake rework sing didandani sadurunge ana sing ngukur, ndadekake sak aliran nilai katon luwih sehat tinimbang sejatine. Pager pengamane yaiku nggulung %C/A kanthi perkalian ing saben tahap, itungan rolled throughput yield, lan périodik ngaudit definisi "complete and accurate" saben tahap supaya ora bisa nyempit meneng-meneng saka wektu menyang wektu.
- **Nganggep cycle time buku iki lan CT klasik Lean tegese persis padha:** ngasilake kebingungan lintas fungsi nyata nalika loro kosakata ketemu tanpa pemetaan sing didokumentasi.
- **Netepake takt time saka kapasitas saiki tinimbang panjaluk pelanggan nyata:** ngalahake tujuan metrik, yaiku mbukak celah antarane panjaluk lan kapasitas, dudu ngonfirmasi kacepetan apa wae sing wis ana.
- **Nganggep metrik Lean klasik wis kadaluwarsa sawise kerangka khusus piranti lunak diadopsi:** mbuwang jembatan kredibel lan didhukung bukti menyang keahlian perbaikan proses sing mbokmenawa wis ana ing organisasi.
- **Ora nggatekake program Lean Six Sigma sing wis ana ing panggonan liya ing organisasi:** ngilangake pendanaan, keahlian, lan kredibilitas institusional sing bisa dibukak mbingkai maneh metrik pangiriman nganggo basa bareng.
- **Nglaporake %C/A tanpa dipasangake karo flow velocity:** ngidini angka throughput sing mundhak ndhelikake laju rework sing mundhak, celah pager pengaman padha sing diperingatake buku iki ing saindhenge.

## Model kematangan

- **Tingkat 1, Miwiti:** Ora ana saka lima metrik Lean klasik sing diitung; pangiriman dirembug tanpa referensi marang lead time, process time, utawa %C/A.
- **Tingkat 2, Ngembangake:** Lead time lan cycle time dilacak sacara ora resmi, nanging process time, %C/A, lan takt time ora diitung, lan ora ana pemetaan marang kosakata buku iki dhewe.
- **Tingkat 3, Standarisasi:** Kabeh lima metrik klasik diitung kanthi konsisten, lan pemetaan marang kosakata flow lan cycle-time buku iki didokumentasi ing piagam metrik bareng.
- **Tingkat 4, Ngatur:** Rolled throughput yield diitung ing saben tahap aliran nilai, lan takt time dibandhingake karo cycle time sing diukur kanggo ngitung celah kapasitas kanthi eksplisit.
- **Tingkat 5, Orkestrasi:** Organisasi wis nyambungake metrik pangiriman piranti lunake menyang program Lean utawa Six Sigma sing wis ana ing panggonan liya ing bisnis, lan bisa nuduhake keputusan investasi utawa proses tartamtu sing digawe amarga kosakata bareng ndadekake wawasan bisa ditindakake marang pamirsa non-rekayasa.

## Gagasan kanggo dirembug

1. Apa kita bisa ngitung lead time, process time, cycle time, %C/A, lan takt time kanggo aliran nilai kita saiki?
2. Pira rolled throughput yield kita yen %C/A saben tahap dikalikake bareng?
3. Apa organisasi kita wis mbukak program Lean utawa Six Sigma sing durung tau disambungake karo metrik rekayasa?
4. Kepriye cycle time kita sing diukur dibandhingake karo takt time kita, diitung saka panjaluk pelanggan nyata?

## Poin utama

- Lima metrik Lean klasik, **lead time, process time, cycle time, percent complete and accurate, lan takt time**, ana sadurunge piranti lunak lan tetep dadi kosakata umum pemangku kepentingan terlatih Lean Six Sigma.
- **Flow time lan cycle time buku iki dhewe cocog karo, nanging ora padha karo**, lead time lan CT klasik Lean; dokumentasikna pemetaane kanthi eksplisit kanggo ngindhari kebingungan lintas fungsi.
- Vektor pangakalan utama topik iki yaiku **ngukur %C/A mung ing pangiriman pungkasan**; pager pengamane yaiku nggulung kanthi perkalian ing saben tahap minangka rolled throughput yield.
- **Takt time ngowahi kapasitas mubeng panjaluk pelanggan nyata**, dudu kacepetan sing ana, lan pasangan langsung karo pemanfaatan (topik 2.7) lan flow load (topik 2.4).
- Mbingkai maneh pangiriman piranti lunak nganggo istilah Lean klasik asring dadi cara paling cepet kanggo nyambung karo **keahlian lan pendanaan perbaikan proses sing wis ana** ing organisasi gedhe.

## Referensi lan bacaan luwih lengkap

- Rother, Mike, lan John Shook. *Learning to See: Value Stream Mapping to Create Value and Eliminate Muda*. Lean Enterprise Institute, 1999.
- Womack, James P., lan Daniel T. Jones. *Lean Thinking: Banish Waste and Create Wealth in Your Corporation*. Free Press, 1996.
- Womack, James P., Daniel T. Jones, lan Daniel Roos. *The Machine That Changed the World*. Free Press, 1990.
- George, Michael L. *Lean Six Sigma for Service: How to Use Lean Speed and Six Sigma Quality to Improve Services and Transactions*. McGraw-Hill, 2003.
- Ohno, Taiichi. *Toyota Production System: Beyond Large-Scale Production*. Productivity Press, 1988.

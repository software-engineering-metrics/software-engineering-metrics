# 2.2 Flow item: fitur, cacat, risiko, lan utang

## Ringkesan lan motivasi

**Flow item** iku unit karya ing Flow Framework, lan saben flow item kalebu persis siji saka papat jinis: **fitur**, nilai bisnis utawa kemampuan anyar sing dikirim marang pelanggan; **cacat**, pangrampungan kualitas kanggo bug sing ditemokake pangguna utawa pengujian; **risiko**, karya keamanan, kepatuhan, privasi, lan tata kelola sing nglindhungi bisnis; lan **utang**, [utang teknis](https://en.wikipedia.org/wiki/Technical_debt), perbaikan arsitektur, lan karya infrastruktur sing ndadekake kacepetan ing mbesuk. Topik 2.1 wis ngenalake kerangka sing dadi papan papat kategori iki; topik iki mbahas taksonomi kuwi luwih jero, amarga kategori-kategori kuwi mung menehi nilai yen tim ngklasifikasi karyane kanthi jujur lan konsisten.

Sipat sing nemtokake flow item yaiku alokasi ing antarane papat jinis iku **permainan jumlah tetep**: kapasitas rekayasa ing sakwektu tartamtu jumlahe tetep, lan saben jam sing dienggo kanggo fitur iku jam sing ora dienggo kanggo karya utang, risiko, utawa cacat. Iki dudu kasunyatan anyar babagan pangiriman piranti lunak, saben pimpinan rekayasa wis ngerti kapasitas iku winates, nanging umume organisasi ora duwe cara sing konsisten lan jujur kanggo ndeleng pamisah sejatine. Velocity sprint ngitung story point tanpa mikirake jinis; backlog sing wis diturunake katon padha manawa karya ing mburine yaiku alur checkout anyar utawa telung sasi remediasi keamanan sing ora glamor. Flow item ana khusus kanggo ndadekake pamisah sing ora katon kuwi katon.

Kanggo tim gedhe, visibilitas iki ngowahi sifat rembugan alokasi sumber daya. Tinimbang pimpinan rekayasa nggawe argumen sing ora kaukur yen "kita butuh wektu luwih akeh kanggo utang teknis," klasifikasi flow item ngasilake angka sing nyata, utang nggunakake 30% kapasitas kuartal kepungkur, sing bisa dirembug, dibela, lan disetel kanthi sengaja karo pemangku kepentingan bisnis. Organisasi enterprise sing mbukak akeh lini produk bebarengan lan lembaga pamarentah sing nyeimbangake fungsi anyar madhep warga karo risiko sistem warisan padha-padha gumantung marang kompromi sing kaukur lan bisa dipertahanake kaya mengkono, luwih saka rasa pribadi lan ora resmi yen "kita nggunakake wektu kakehan kanggo pangreksan."

## Prinsip utama

- **Saben flow item kalebu persis siji jinis.** Meksa siji klasifikasi, dudu klasifikasi campuran utawa ambigu, iku sing ndadekake taksonomi bisa dienggo kanggo laporan agregat.
- **Alokasi iku jumlah tetep, dudu tambahan.** Kapasitas luwih akeh kanggo fitur mesthi tegese kapasitas luwih sithik kanggo cacat, risiko, lan utang ing wektu sing padha.
- **Ora ana distribusi sing sehat kanggo kabeh kahanan.** Produk enom ing fase pertumbuhan pancen pantes condong menyang fitur; sistem diwasa sing nggawa risiko teknis nyata pancen pantes condong menyang karya utang lan risiko.
- **Karya utang lan risiko kronis kurang dilaporake tanpa disiplin iki.** Biasane kedadeyan meneng-meneng, kecampur ing "tugas rekayasa" umum, nganti klasifikasi flow item meksa dadi katon.
- **Kualitas klasifikasi nemtokake kabeh nilai taksonomi.** Taksonomi sing ditrapake ora konsisten utawa diakali sawise kedadeyan ngasilake angka sing nyasarake, dudu menehi informasi.

## Rekomendasi

### Klasifikasikna saben item nalika intake, nganggo definisi tinulis kanggo saben jinis

Sepakatana definisi ringkes lan tinulis babagan apa sing kalebu fitur, cacat, risiko, lan utang ing konteksmu, lan wajibna saben karya anyar diklasifikasikake miturut definisi kuwi nalika mlebu aliran nilai, dudu sawise rampung. Definisi sing disepakati sadurunge nolak godaan kanggo ngklasifikasi mundur adhedhasar kepriye karya kuwi katon asile, sing persis risiko pangakalan sing dijenengake topik iki ing ngisor.

### Laporna flow distribution minangka tren, dudu potret tunggal

Distribusi ing siji periode ngandhani luwih sithik tinimbang tren ing pirang-pirang periode. Pergeseran terus-terusan menyang siji jinis item, fitur munggah dene utang pelan-pelan nyusut kuartal demi kuartal, iku sinyal sing luwih kuwat tinimbang angka siji periode, lan biasane pola sing pantes diangkat marang pemangku kepentingan sadurunge dadi krisis, dudu sawise.

### Tetepna target distribusi kanthi sengaja karo pemangku kepentingan bisnis, ora mung rekayasa

Mutusna, bareng pimpinan produk lan bisnis, kaya apa distribusi sehat kanggo fase aliran nilaimu saiki, lan tinjaunen target kuwi périodik tinimbang dibiyarake geser dhewe. Produk enom ing fase pertumbuhan lan sistem diwasa ing fase stabilitas pancen duwe target sehat sing beda, lan targete dhewe kudu dadi keputusan bisnis sing dirundingake, dudu perkara sing diputusake rekayasa dhewe meneng-meneng.

### Cek silang klasifikasi flow item karo bukti independen

Périodik mbandhingake flow distribution karo metrik sing ora gumantung marang klasifikasi dhewe: escaped defect rate (topik 5.1), pangukuran utang teknis (topik 4.5), lan metrik manajemen kerentanan (topik 6.4). Yen cacat utawa kerentanan mundhak dene bagean flow item "cacat" lan "risiko" tetep utawa nyusut, ora cocok kuwi iku sinyal paling cetha yen klasifikasi wis nyimpang saka kasunyatan.

### Waspadai pola feature factory kanthi khusus

Yen flow distribution nuduhake fitur terus-terusan nyerep meh kabeh kapasitas, kuartal sawise kuartal, dene karya utang lan risiko ora tau munggah ngluwihi bagean simbolik, pola kuwi (kadang diarani "feature factory") biasane tegese utang lan risiko dikelaparake saka kapasitas, dudu sistem pancen ora butuh pangreksan. Pola iki nyenengake ing jangka cendhak lan larang ing mbesuk, pungkasane muncul minangka krisis kualitas utawa keamanan sing teka tanpa tandha ing grafik flow distribution, amarga akumulasi ing ngisore ora tau katon.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Ora ana klasifikasi resmi (backlog umum) | Ora ana beban proses | Karya utang, risiko, lan cacat tetep ora katon; angel mbela keputusan alokasi sumber daya |
| Klasifikasi flow item papat jinis | Ndadekake alokasi kapasitas katon lan bisa dirundingake karo pemangku kepentingan | Mbutuhake disiplin nalika intake lan definisi tinulis sing disepakati kanggo saben jinis |
| Klasifikasi luwih rinci (akeh subjinis) | Rincian diagnostik luwih akeh | Upaya klasifikasi luwih akeh; angka luwih akeh kanggo diterangake marang pemangku kepentingan |
| Klasifikasi mundur | Luwih gampang ditrapake, ora ana owah-owahan proses ing wiwitan | Gampang banget diakali; klasifikasi nyimpang menyang apa wae sing katon paling apik |

Ketegangan utama yaiku **disiplin klasifikasi versus beban proses**. Taksonomi papat jinis sengaja kasar, kasar nganti ngklasifikasi item mung butuh sawetara detik, dudu debat, nanging kekasaran iku mung bisa dijaga yen disiplin ngklasifikasi nalika intake, miturut definisi tinulis, pancen dijaga tenanan. Selesekna ketegangan kuwi kanthi njaga taksonomi persis prasaja iki, papat jinis, ora luwih, lan nandur ketatan tambahan ing langkah audit (cek silang karo bukti independen) tinimbang ing skema klasifikasi sing luwih rumit sing bosok ing beban kerja nyata.

## Pitakon kanggo dirembug karo tim

1. **Yen kabeh sing dikirim tim kita kuartal kepungkur diklasifikasi, kaya apa pamisah sejatine ing antarane fitur, cacat, risiko, lan utang, lan apa bakal ngagetake pemangku kepentingan kita?** Umume tim durung tau nglakoni latihan iki kanthi jujur. Cobanen nganggo data nyata sadurunge nganggep sampeyan wis ngerti jawabane.

2. **Apa kita duwe definisi tinulis lan disepakati babagan apa sing kalebu fitur versus utang versus risiko ing konteks kita, utawa klasifikasi gumantung marang sapa wae sing kebeneran menehi label tiket?** Definisi ora resmi lan ora konsisten ngasilake angka sing katon tepat nanging ora sejatine bisa dibandhingake saka periode menyang periode.

3. **Apa flow distribution kita tau nggeser terus-terusan menyang siji jinis item tanpa ana sing mutusake kanthi sengaja?** Pergeseran alon gampang kelewatan periode demi periode nanging cetha banget yen digambar minangka tren. Tariken data pirang-pirang periode, yen ana, lan goleken pola iki kanthi jujur.

4. **Kaya apa flow distribution sing sehat kanggo fase produk kita saiki, lan apa kita wis sejatine nyepakati target kuwi karo pemangku kepentingan bisnis?** Umume organisasi durung tau ndadekake target iki eksplisit, tegese ora ana dhasar bareng kanggo ngerti yen distribusi sejati nyimpang saka target.

5. **Apa flow distribution kita cocog karo bukti independen, kayata escaped defect rate utawa jumlah kerentanan sing mbukak, utawa ana ora cocok sing pantes diselidiki?** Ora cocok ing kene iku tandha paling cetha yen klasifikasi wis nyimpang saka apa karya kuwi sejatine.

6. **Apa ana wong ing tim kita sing bisa meneng-meneng ngganti label item utang utawa risiko dadi fitur ing sangisore tekanan pangiriman, lan apa saiki kita bakal weruh yen mengkono?** Iki risiko pangakalan utama topik iki sing dijlentrehake langsung. Rembugen apa proses saiki sejatine bisa nyekel iki, ora mung apa ana wong sing bakal nglakoni kanthi sengaja.

## Pandhangan miturut sektor

**Startup.** Klasifikasi resmi asring krasa kaya beban nalika kabeh tim wis ngerti apa sing dikerjakake saben wong. Minimum sing migunani ing skala iki mung nyebutake papat kategori kanthi seru nalika perencanaan, supaya karya utang lan risiko ora diturunake prioritase meneng-meneng saben tenggat fitur nggawe tekanan, pola sing saya ala yen basis kode lan tim loro-lorone tuwuh.

**Usaha cilik.** Siji kolom khusus utawa label ing piranti pelacakan sing wis ana wis cukup kanggo nyathet jinis flow item tanpa investasi piranti khusus. Disiplin ngklasifikasi kanthi konsisten nalika intake luwih penting tinimbang canggihe piranti.

**Perusahaan gedhe.** Klasifikasi flow item iku panggonan kerangka iki mbuktekake nilaine ing skala, amarga organisasi gedhe sing mbukak akeh aliran nilai bebarengan ora duwe cara agregat liya sing dipercaya kanggo ndeleng kepriye kapasitas dipisah ing antarane fitur, cacat, risiko, lan utang. Investasia ing klasifikasi sing terintegrasi piranti lan cek silang périodik karo bukti independen; klasifikasi manual lan ad hoc ora bisa tahan ing skala organisasi nyata.

**Pamarentah.** Flow distribution menehi pimpinan teknologi sektor publik jawaban sing bisa dipertahanake lan kaukur nalika ditakoni kenapa fitur anyar madhep warga ora luwih akeh dikirim, yen jawaban jujure yaiku beban risiko lan utang sistem warisan nggunakake bagean kapasitas sing nyata lan bisa dibenerake. Ndadekake kompromi kuwi eksplisit lan dirundingake, tinimbang diserep kanthi meneng, biasane mbangun luwih akeh kapercayan karo badan pengawas tinimbang daya tarik sing ora kaukur marang "kabutuhan teknis."

## Conto

**Perusahaan gedhe.** Tim platform e-commerce sawijining perusahaan ritel gedhe percaya, adhedhasar velocity sprint, yen dheweke ngirim output fitur sing stabil. Latihan klasifikasi flow item jujur sing pertama nemokake yen "fitur" sejatine mung 40% karya sing rampung, dene utang, sing akeh gegandhengan karo sistem checkout sing wis tuwa, nggunakake meh sapratelon kapasitas tanpa tau dijenengake kuwi ing laporan apa wae sadurunge. Presentasi pamisah iki marang pimpinan produk, bareng escaped defect rate sing mundhak sing mbuktekake beban utang, entuk anggaran modernisasi sing wis rong taun dijaluk tim kanthi ora kasil mung nganggo argumen kualitatif.

**Pamarentah.** Tim lisensi digital sawijining lembaga kendaraan bermotor negara bagian ngklasifikasi backlog-e kanggo pisanan sawise pemadaman umum narik pengawasan marang stabilitas sistem ing ngisor. Latihan kuwi mbukak yen karya "risiko", utamane patching keamanan sing bola-bali diturunake prioritase kanggo ngutamakake fitur madhep warga sing katon, wis nyusut dadi kurang saka 5% kapasitas sajrone taun sadurunge, pola sing ora tau katon ing laporan standar tim. Pimpinan lembaga nggunakake temuan kuwi kanggo mewajibake alokasi karya risiko minimum ing mbesuk, didhukung data flow distribution, ora mung pernyataan kebijakan umum.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka klasifikasi flow item yaiku dhasar sing bisa dipertahanake lan kaukur kanggo keputusan alokasi sumber daya sing sadurunge diperdebatke sacara kualitatif lan asring kalah karo karya apa wae sing paling katon marang pemangku kepentingan. Conto ritel ing ndhuwur, sing entuk anggaran modernisasi nganggo data kapasitas nyata, dudu daya tarik umum, iku pola sing dihasilake disiplin iki kanthi andal: angka tartamtu luwih angel ditolak tinimbang kesan umum yen "kita butuh wektu luwih kanggo pangreksan."

Total biaya kepemilikan kurang yen taksonomi lan definisine wis disepakati: klasifikasi nambah sawetara detik ing intake, dudu beban proses sing signifikan, lan integrasi piranti sing dibutuhake kanggo nglacak biasane mung siji kolom khusus utawa label. Biaya nyata lan terus-terusan yaiku disiplin njaga klasifikasi jujur ing sangisore tekanan pangiriman, mula cek silang périodik karo bukti independen penting kaya adopsi awal.

## Anti-pola lan jebakan

- **Ngklasifikasi karya mundur, sawise asile dingerteni:** vektor pangakalan ing jantung topik iki. Ing sangisore tekanan pangiriman, tim bisa meneng-meneng menehi label karya utang utawa risiko minangka fitur sawise kedadeyan, utawa mbunderake item ambigu menyang jinis sing katon luwih apik ing grafik distribusi, tanpa ana siji keputusan sing katon ora jujur dhewe. Pager pengamane yaiku klasifikasi nalika intake miturut definisi tinulis, digabung karo audit périodik sing mbandhingake flow distribution karo bukti independen kayata escaped defect rate (topik 5.1) lan metrik kerentanan (topik 6.4), disiplin audit-marang-bukti-independen padha sing dijaluk topik 1.2 kanggo saben metrik ing buku iki.
- **Mbiyarake fitur terus-terusan nyerep meh kabeh kapasitas (pola feature factory):** meneng-meneng ngelaparake karya utang lan risiko nganti muncul minangka krisis.
- **Nganggep distribusi siji periode minangka gambaran sakabehe:** kelewatan karo pergeseran alon lan kumulatif sing cetha ing tampilan tren.
- **Netepake target distribusi tanpa pemangku kepentingan bisnis:** ngilangake nilai utama kerangka, pangerten bareng lan dirundingake babagan kompromi.
- **Nggunakake definisi sing ora konsisten utawa ora didokumentasi per jinis:** ngasilake angka sing katon tepat nanging ora sejatine bisa dibandhingake saka wektu menyang wektu.
- **Nggawe taksonomi kakehan rumit nganggo akeh subjinis:** nambah beban klasifikasi sing ngrusak disiplin tanpa nambah wawasan sing sebanding.

## Model kematangan

- **Tingkat 1, Miwiti:** Karya dilacak sacara umum, tanpa klasifikasi flow item; karya utang lan risiko ora katon ing laporan.
- **Tingkat 2, Ngembangake:** Sawetara tim ngklasifikasi flow item sacara ora resmi, nanging definisi ora konsisten lan klasifikasi asring kedadeyan mundur.
- **Tingkat 3, Standarisasi:** Kabeh tim ngklasifikasi nalika intake miturut definisi tinulis sing dienggo bareng, lan flow distribution dilacak minangka tren.
- **Tingkat 4, Ngatur:** Flow distribution dicek silang périodik karo bukti independen, lan target distribusi ditetepake kanthi sengaja karo pemangku kepentingan bisnis.
- **Tingkat 5, Orkestrasi:** Data flow item langsung dadi dhasar keputusan alokasi lan investasi ing saindhenging organisasi, lan pimpinan bisa nuduhake keputusan tartamtu sing dijupuk amarga klasifikasi ndadekake kompromi sing sadurunge ora katon dadi eksplisit.

## Gagasan kanggo dirembug

1. Apa sing bakal ditampilake pamisah flow item sing jujur saka karya kuartal kepungkur, lan apa bakal ngagetake sapa wae?
2. Apa kita duwe definisi tinulis kanggo saben saka papat jinis flow item, utawa klasifikasi gumantung marang sapa sing menehi label karya?
3. Apa flow distribution kita tau nggeser menyang siji jinis item tanpa keputusan sengaja ing mburine?
4. Bukti independen apa sing bisa kita enggo kanggo cek silang flow distribution kita saiki?

## Poin utama

- **Flow item** kalebu persis siji saka papat jinis, fitur, cacat, risiko, utawa utang, lan alokasi kapasitas ing antarane kuwi **jumlahe tetep**.
- **Ora ana distribusi sing sehat kanggo kabeh kahanan**; campuran sing bener gumantung marang fase produk lan kudu dadi target sing sengaja lan dirundingake karo pemangku kepentingan bisnis.
- Vektor pangakalan utama topik iki yaiku **klasifikasi mundur**, meneng-meneng ngganti label karya utang utawa risiko dadi fitur sawise kedadeyan; pager pengamane yaiku klasifikasi nalika intake lan audit périodik marang bukti independen.
- Waspadai khusus **pola feature factory**, fitur terus-terusan nyerep meh kabeh kapasitas, sing ngelaparake karya utang lan risiko nganti muncul minangka krisis.
- Flow distribution paling migunani minangka **tren**, lan kauntungane paling gedhe teka saka nuduhake langsung marang pemangku kepentingan bisnis.

## Referensi lan bacaan luwih lengkap

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Kim, Gene, Kevin Behr, lan George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.

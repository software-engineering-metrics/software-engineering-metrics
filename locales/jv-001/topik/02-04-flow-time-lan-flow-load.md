# 2.4 Flow time lan flow load

## Ringkesan lan motivasi

**Flow time** iku total wektu kepungkur saka nalika flow item (topik 2.2) mlebu aliran nilai nganti dikirim, ngukur responsivitas ing sak dalan saka kabutuhan bisnis diidentifikasi nganti pelanggan nampa nilai. **Flow load** iku total jumlah flow item sing lagi aktif utawa nunggu ing aliran nilai ing wektu apa wae, jeneng Flow Framework kanggo apa sing diarani topik 2.5 work in process. Bareng, loro iki metrik Flow Framework sing paling langsung nyambung karo matematika antrean, amarga flow load ora mung gegandhengan karo flow time, nanging kanthi matematis nemtokake.

Hubungan kuwi yaiku **[hukum Little](https://en.wikipedia.org/wiki/Little%27s_law)**, bukti saka teori antrean (topik 2.7 mbahas kanthi lengkap) sing nyatakake yen rata-rata jumlah item ing sistem sing stabil padha karo rata-rata laju rawuh dikali rata-rata wektu sing dienggo saben item ing sistem. Ditrapake ing kene: flow load padha karo laju rawuh dikali flow time. Iki fakta paling migunani ing topik iki, amarga ngowahi argumen sing biyen kualitatif, "kita kakehan beban, kabeh mundhak suwe," dadi argumen sing bisa dibuktekake lan kuantitatif sing ora gampang ditolak pimpinan bisnis: yen flow load terus munggah dene laju rawuh tetep, flow time dijamin sacara matematis bakal munggah uga, ora mung kemungkinan.

Kanggo tim gedhe, iki asring angka paling mbujuk ing kabeh kerangka. Pimpinan bisnis sing nolak gagasan ngomong ora marang karya anyar, amarga saben panjalukan krasa sah dhewe-dhewe, asring bakal nampa yen kakehan beban ing aliran nilai kanthi bukti nglambatake saben item sing wis ana ing njerone, yen flow load wis dilacak lan hubungane karo flow time ditampilake langsung, ora mung diperdebatke kanthi abstrak. Organisasi enterprise sing ngatur akeh inisiatif strategis bebarengan lan program pamarentah sing mbukak puluhan alur kerja paralel padha-padha gumantung marang bukti iki, ora mung intuisi ing mburine, kanggo mbenerake ngomong ora marang miwiti luwih akeh karya bebarengan.

## Prinsip utama

- **Flow load kanthi matematis nemtokake flow time, liwat hukum Little.** Iki dudu korelasi; iku bukti sing berlaku kanggo aliran nilai stabil apa wae.
- **Flow time ngliputi kabeh aliran nilai, ora mung rekayasa.** Diwiwiti nalika kabutuhan bisnis diidentifikasi, dudu nalika rekayasa njupuk karya, sing banjur diurai luwih lanjut dening cycle time topik 2.6.
- **Flow load sing mundhak iku tandha peringatan paling awal flow time sing mundhak.** Amarga hubungane bisa dibuktekake, flow load bisa dipantau minangka indikator utama, ora mung ditemokake sawise flow time wis mudhun.
- **Titik mlebu aliran nilai kudu ditetepake lan didokumentasi.** Ing ngendi jam flow-time diwiwiti iku pilihan definisi sing kena risiko pangakalan padha karo wates metrik apa wae ing buku iki.
- **Pimpinan bisnis bisa tumindak ing flow load langsung.** Beda karo flow time, sing minangka pangukuran susulan, flow load iku tuas: ngomong ora marang miwiti karya anyar iku tumindak sing kasedhiya saiki.

## Rekomendasi

### Tetepna lan dokumentasikna titik mlebu aliran nilai sadurunge ngukur flow time

Putusna kanthi eksplisit apa flow time diwiwiti nalika kabutuhan bisnis pisanan diidentifikasi, nalika disetujoni sacara resmi, utawa nalika rekayasa miwiti karya, lan dokumentasikna pilihan kuwi kanthi cara padha sing disaranake topik 1.4 kanggo piagam metrik apa wae. Keputusan siji iki nemtokake apa flow time ngukur responsivitas ujung-ke-ujung sing tenan utawa mung irisan sing luwih sempit sing dikontrol rekayasa, lan ngowahi definisi mengko tanpa pambukaan iku risiko pangakalan utama topik iki.

### Lacaken flow load terus-terusan, dudu périodik

Amarga flow load iku indikator utama, liwat hukum Little, kanggo flow time sing isih teka, lacaken minangka angka urip lan terus-terusan dianyari, dudu potret périodik. Flow load sing wis munggah pirang-pirang minggu nalika ana sing mriksa wis meneng-meneng nambah flow time sajrone wektu sing padha, ora katon, sadurunge metrik nututi.

### Gunakna hukum Little kanthi eksplisit nalika mbantah kanggo wates WIP utawa tambahan kapasitas

Nalika ngajokake argumen kanggo miwiti luwih sithik karya bebarengan, utawa nambah kapasitas, tampilna persamaan sejatine, ora mung rekomendasi: flow load padha karo laju rawuh dikali flow time, dadi yen laju rawuh kira-kira tetep, nyuda flow load dijamin sacara matematis nyuda flow time. Iki argumen sing luwih kuwat banget marang pemangku kepentingan skeptis tinimbang klaim ora kaukur yen "kita kakehan sibuk," amarga bisa dibuktekake, dudu mung dikandhakake.

### Pisahna flow time saka sebab-sebab flow load sadurunge ngusulake perbaikan

Yen flow load dhuwur, selidikana jinis flow item (topik 2.2) endi sing sejatine nyebabake: kakehan fitur sing dimulai bebarengan, tumpukan cacat sing ora ditangani, utawa karya risiko sing macet nunggu persetujuan bareng. Saben sebab nuduhake perbaikan sing beda, lan nganggep "flow load dhuwur" minangka masalah tunggal lan ora dibedakake cenderung ngasilake tanggapan umum lan ora efektif.

### Cek silang flow time karo cycle time kanggo ngisolasi ing ngendi tundha sejatine kedadeyan

Amarga flow time ngliputi kabeh aliran nilai lan cycle time (topik 2.6) mung ngliputi bagean rekayasa, bandhingna loro kuwi langsung. Celah gedhe antarane flow time lan cycle time tegese umume tundha kedadeyan sadurunge rekayasa ndeleng karya kuwi, ing antrean persetujuan, backlog prioritas, utawa serah-terima antar tim, sing nuduhake perbaikan sing beda banget tinimbang celah sing kakumpul ing njero rekayasa dhewe.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Ngukur flow time saka rekayasa njupuk karya wae | Prasaja, cocog karo instrumentasi cycle-time sing wis ana | Kelewatan tundha sadurunge rekayasa, nyepelekake responsivitas sejati |
| Ngukur flow time saka identifikasi kabutuhan bisnis sing tenan | Nyekel responsivitas ujung-ke-ujung sejati | Mbutuhake instrumentasi tahap ing njaba kontrol langsung rekayasa |
| Potret flow-load périodik | Murah diitung sesekali | Kelewatan nilai indikator utama; beban sing mundhak ora dideleng kakehan suwe |
| Pelacakan flow-load terus-terusan | Indikator utama urip lan bisa ditindakake | Mbutuhake integrasi piranti terus-terusan, ora mung laporan sesekali |

Ketegangan utama yaiku **ruang lingkup versus jangkauan instrumentasi**. Ngukur flow time mung saka rekayasa njupuk karya luwih gampang diinstrumentasi, amarga nggunakake maneh data cycle-time sing wis diklumpukake topik 2.6, nanging meneng-meneng nyepelekake responsivitas sejati kanthi ora nggatekake kabeh sing kedadeyan sadurunge rekayasa ndeleng karya kuwi. Selesekna ketegangan kuwi kanthi miwiti saka pangukuran sing luwih sempit lan dibatesi rekayasa yen mung kuwi sing bisa diinstrumentasi saiki, nanging anggepen ngluwihi titik wiwitan flow time menyang hulu, menyang identifikasi kabutuhan bisnis lan prioritas, minangka prioritas jangka cedhak, dudu watesan permanen.

## Pitakon kanggo dirembug karo tim

1. **Ing ngendi jam flow time kita sejatine diwiwiti saiki, lan apa kabeh wong ing organisasi setuju yen kuwi titik wiwitan sing bener?** Ora cocok antarane ing ngendi pemangku kepentingan nganggep jam diwiwiti lan ing ngendi sejatine diwiwiti iku sumber umum lan meneng saka ora percaya marang metrik. Konfirmasia yen definisi sing didokumentasi cocog karo pangerten bareng.

2. **Apa kita tau mriksa apa flow load, laju rawuh, lan flow time sing kita ukur sejatine nuhoni hukum Little?** Yen ora kira-kira imbang, salah siji saka telung angka iku diukur kanthi ora konsisten. Telusuri angka sejatine bareng-bareng, dudu nganggep priksa kuwi bakal lulus.

3. **Apa flow load dilacak terus-terusan, utawa kenaikan sing stabil bakal ora dideleng pirang-pirang minggu sadurunge ana sing mriksa?** Indikator utama mung nglindhungi yen ana wong sing sejatine mirsani meh wektu nyata, ora mung nilik ing laporan kuartalan.

4. **Yen flow load munggah, apa kita bisa nyebutake jinis flow item endi sing sejatine nyebabake, utawa katon minangka siji angka sing ora dibedakake?** Diagnosis umum "kita kakehan beban" ngasilake tanggapan umum lan asring ora efektif. Priksanen apa instrumentasi saiki bisa sejatine ngaitake beban mundhak karo sebab tartamtu.

5. **Sepira gedhe celah antarane flow time lan cycle time kita, lan apa celah kuwi nuduhake umume tundha kedadeyan sadurunge utawa sawise rekayasa ndeleng karya?** Perbandingan iki asring mbukak yen kesempatan perbaikan paling gedhe ana sakabehe ing njaba kontrol rekayasa dhewe.

6. **Apa tau ana wong meneng-meneng nyempitake titik wiwitan flow time kita supaya angka katon luwih apik, tanpa owah-owahan kuwi didokumentasi utawa dibukak?** Iki risiko pangakalan utama topik iki sing dijlentrehake langsung. Takon kanthi jujur apa definisimu tau nyimpang kanthi cara iki.

## Pandhangan miturut sektor

**Startup.** Flow load biasane kurang amarga mung ora ana wong sing cukup kanggo miwiti akeh karya bebarengan, nanging hubungan matematika sing padha isih ditrapake nalika pendiri utawa insinyur utama dadi bottleneck pribadi kanggo akeh inisiatif bebarengan. Lacaken flow load sacara ora resmi sanajan tanpa piranti khusus, amarga hukum Little berlaku ing skala apa wae.

**Usaha cilik.** Dhaptar prasaja lan dienggo bareng saka kabeh sing lagi aktif biasane cukup kanggo ngitung flow load tanpa piranti lunak manajemen aliran nilai khusus. Kebiasaan sing migunani yaiku mriksa cukup kerep supaya angka sing mundhak dicekel awal, ora mung ditemokake sawise flow time wis mudhun kanthi katon.

**Perusahaan gedhe.** Iki panggonan hukum Little mbuktekake gunane minangka argumen, ora mung metrik: organisasi gedhe sing ngatur puluhan inisiatif strategis bebarengan bisa nggunakake hubungan sing bisa dibuktekake antarane flow load lan flow time kanggo nggawe kasus adhedhasar bukti kanggo ngurutake karya, sing arang bisa dicapai argumen kualitatif "kita kakehan sibuk" marang tekanan pemangku kepentingan sing mantep.

**Pamarentah.** Program pirang-pirang taun rutin nglumpukake flow load gedhe lan implisit ing akeh alur kerja, saben sing dibenerake dhewe-dhewe, tanpa visibilitas saindhenging organisasi marang totale. Nyajikake hukum Little langsung, nuduhake yen pertumbuhan flow time program dhewe dijlentrehake sacara matematis dening flow load dhewe sing mundhak, asring dadi bukti paling cetha lan paling mbujuk sing kasedhiya kanggo ngurutake alur kerja tinimbang mbukak kabeh paralel tanpa wates.

## Conto

**Perusahaan gedhe.** Organisasi platform sawijining perusahaan teknologi media lagi mbukak rong puluh loro inisiatif strategis bebarengan karo kapasitas sing realistis kanggo kira-kira rolas, ora cocok sing ora ana sing ngukur nganti VP rekayasa anyar nyuwun flow load langsung. Flow time kanggo inisiatif median wis tuwuh 40% sajrone taun sadurunge, tren sing diatribusikake pimpinan marang "karya sing dadi luwih angel." Nyajikake hukum Little bareng angka flow load lan laju rawuh sing nyata nuduhake yen tuwuhe dijlentrehake sakabehe dening flow load sing mundhak piyambak, tanpa perlu owah-owahan kesulitan karya ing ngisor kanggo nerangake. Organisasi ngurutake inisiatif nganti flow load sing lestari, lan flow time median mudhun meh sapratelon sajrone rong kuartal.

**Pamarentah.** Program modernisasi sawijining lembaga manajemen hibah federal wis nglumpukake flow load ing puluhan alur kerja paralel tanpa total siji sing dilacak, saben sponsor alur kerja percaya inisiatife dhewe wis diwenehi sumber daya sing cukup kanthi kapisah. Analisis kantor program nganggo hukum Little nuduhake yen flow time agregat program, wektu saka persetujuan alur kerja nganti pangirimane, bisa diprediksi meh persis saka flow load agregate piyambak, temuan sing ngyakinake sponsor sing wis nolak argumen penurunan prioritas luwih saka setaun. Program ngadopsi plafon flow-load eksplisit, lan alur kerja anyar saiki mlebu antrean tinimbang langsung diwiwiti ora preduli beban saiki.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka nglacak flow load lan flow time bebarengan yaiku kasus sing bisa dibuktekake, ora mung mbujuk, kanggo ngurutake karya tinimbang mbukak kabeh paralel. Conto teknologi media ing ndhuwur, sing nerangake kabeh regresi flow-time liwat flow load piyambak, iku pola sing dihasilake kombinasi iki kanthi andal: argumen spesifik lan kuantitatif sukses ing ngendi daya tarik kualitatif marang "kakehan sibuk" sadurunge gagal marang tekanan organisasi nyata kanggo miwiti luwih akeh karya.

Total biaya kepemilikan kurang dibandhingake daya mbujuke: flow load mung mbutuhake cacah urip saka item aktif lan nunggu, lan flow time mbutuhake instrumentasi titik mlebu aliran nilai, karya sing mbayar dhewe nalika pisanan nyegah organisasi saka komitmen marang inisiatif bebarengan luwih akeh tinimbang sing bisa didhukung kapasitase.

## Anti-pola lan jebakan

- **Meneng-meneng nyempitake titik wiwitan flow-time kanggo ngluhurake angka:** vektor pangakalan ing jantung topik iki. Mindhah wiwitan jam saka identifikasi kabutuhan bisnis sing tenan menyang titik sing luwih mburi, rekayasa njupuk karya, persetujuan resmi, nyusutake flow time tanpa ngowahi responsivitas sejati babar pisan, lan bisa kedadeyan alon-alon nganti ora ana siji owah-owahan sing katon kaya manipulasi sengaja. Pager pengamane yaiku ndokumentasi titik mlebu kanthi eksplisit ing piagam metrik (topik 1.4) lan ngaudit périodik marang definisi sing didokumentasi, disiplin padha sing dijaluk buku iki saka saben wates metrik.
- **Ngukur flow load mung périodik:** ngilangake nilaine minangka indikator utama, amarga kenaikan stabil bisa ora dideleng pirang-pirang minggu.
- **Nganggep flow load minangka siji angka sing ora dibedakake:** kelewatan jinis flow item endi sing sejatine nyebabake beban kakehan, ngasilake tanggapan umum tinimbang sing ditargetake.
- **Ora nggatekake celah antarane flow time lan cycle time:** kelewatan apa tundha kakumpul sadurunge utawa sawise rekayasa, sing nuduhake perbaikan beda banget.
- **Mbantah kanggo nyuda karya bebarengan tanpa nyajikake hukum Little kanthi eksplisit:** daya tarik kualitatif luwih gampang ditolak pemangku kepentingan tinimbang hubungan kuantitatif sing bisa dibuktekake.
- **Nganggep hukum Little mung berlaku ing skala gedhe:** berlaku kanggo sistem stabil apa wae ora preduli ukuran, kalebu siji wong sing kakehan beban.

## Model kematangan

- **Tingkat 1, Miwiti:** Flow time lan flow load ora dilacak; tundha dirembug kanthi anekdot tanpa data panyengkuyung.
- **Tingkat 2, Ngembangake:** Flow time dilacak mung saka rekayasa njupuk karya, lan flow load dipriksa périodik, dudu terus-terusan.
- **Tingkat 3, Standarisasi:** Flow time diukur saka titik mlebu aliran nilai sing didokumentasi lan saindhenging organisasi, lan flow load dilacak terus-terusan minangka indikator utama.
- **Tingkat 4, Ngatur:** Hukum Little digunakake kanthi eksplisit kanggo mbenerake keputusan kapasitas lan urutan, lan flow load sing mundhak diatribusikake marang jinis flow item tartamtu sadurunge perbaikan diusulake.
- **Tingkat 5, Orkestrasi:** Organisasi netepake plafon flow-load eksplisit ing aliran nilaine, lan bisa nuduhake keputusan urutan tartamtu, didhukung hukum Little, sing kanthi kaukur nambah flow time.

## Gagasan kanggo dirembug

1. Ing ngendi jam flow time kita sejatine diwiwiti, lan apa definisi kuwi tau nyimpang tanpa dokumentasi?
2. Apa flow load, laju rawuh, lan flow time sing kita ukur kira-kira nuhoni hukum Little?
3. Apa flow load dilacak cukup terus-terusan supaya kenaikan stabil bakal dicekel sajrone dina, ora sasi?
4. Sepira gedhe celah antarane flow time lan cycle time kita, lan apa sing diandharake celah kuwi babagan ing ngendi tundha sejatine kedadeyan?

## Poin utama

- **Flow load kanthi matematis nemtokake flow time**, liwat hukum Little: flow load padha karo laju rawuh dikali flow time, kanggo aliran nilai stabil apa wae.
- **Flow time ngliputi kabeh aliran nilai**, saka identifikasi kabutuhan bisnis nganti pangiriman, luwih amba tinimbang ruang lingkup cycle time sing mung rekayasa (topik 2.6).
- Vektor pangakalan utama topik iki yaiku **meneng-meneng nyempitake titik wiwitan flow-time**; pager pengamane yaiku definisi titik mlebu sing didokumentasi lan diaudit.
- **Lacaken flow load terus-terusan**, dudu périodik, supaya dadi indikator utama sing tenan tinimbang panemuan susulan.
- Gunakna hukum Little **kanthi eksplisit**, ora mung minangka intuisi, nalika mbantah kanggo wates WIP, tambahan kapasitas, utawa ngurutake karya bebarengan.

## Referensi lan bacaan luwih lengkap

- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.
- Little, John D. C. "A Proof for the Queuing Formula: L = λW." *Operations Research*, 1961.
- Reinertsen, Donald G. *The Principles of Product Development Flow: Second Generation Lean Product Development*. Celeritas Publishing, 2009.

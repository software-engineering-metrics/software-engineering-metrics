# 7.1 Pergeseran paradigma AI generatif

## Ringkesan lan motivasi

Sajrone umume sejarah rekayasa piranti lunak, nulis kode iku cukup alon lan mbutuhake upaya nganti volume output mentah, baris sing ditulis, commit sing digawe, fitur sing dikirim, gegandhengan paling ora longgar karo upaya nyata lan, ora sampurna, karo nilai nyata. Korelasi kuwi ora tau sampurna, topik 3.4 nyedhiyakake kabeh topik kanggo kenapa metrik aktivitas nyasarake sanajan ing jagat sadurunge AI, nanging cukup kuwat nganti akeh organisasi mbangun program metrik ing asumsi implisit yen luwih akeh kode sing diasilake umume tegese luwih akeh karya rampung. Asisten coding [AI generatif](https://en.wikipedia.org/wiki/Generative_artificial_intelligence) wis ngrusak asumsi kuwi kanthi tegas: piranti saiki bisa ngasilake volume kode sing gedhe lan katon masuk akal ing sawetara detik, kanthi biaya sakedhik saka sadurunge, lan volume kuwi ngandhani meh ora ana apa-apa piyambak babagan apa kode sing diasilake bisa kerja, bisa dijaga, utawa nglayani tujuan nyata apa wae.

Klaim inti topik iki yaiku iki pergeseran paradigma, dudu owah-owahan piranti incremental. Pergeseran paradigma ngowahi apa sing sejatine diukur instrumen sing wis ana, ora mung nilai apa sing dilaporake. Speedometer isih ngukur kacepetan sawise sampeyan ngganti mesin mobil; sawetara metrik buku iki ora slamet saka transisi iki kanthi resik kaya ngono. Frekuensi deployment (topik 2.10) bisa mundhak amarga AI nggancang karya sing tenan berharga, utawa amarga AI ndadekake gampang banget ngasilake akeh owah-owahan cilik lan nilai kurang; angka piyambak ora bisa mbedakake loro maneh, kanthi cara sing meh bisa sadurunge, kanthi ati-ati sing cocog. Logika sing padha ditrapake kanthi kekuwatan luwih akeh marang cacah commit mentah, baris kode, lan volume pull request, kabeh sing wis diperingatake topik 3.4 minangka metrik individu, saiki digedhekake dadi risiko sing relevan ing tingkat tim lan organisasi uga.

Kanggo tim gedhe, pergeseran iki teka luwih cepet tinimbang praktik pangukuran umume organisasi bisa adaptasi, lan celah antarane kacepetan adopsi lan adaptasi pangukuran iku ing ngendi risiko sejati bagian iki manggon. Organisasi enterprise sing terus nglaporake metrik aktivitas jaman sadurunge AI tanpa panyesuaian ngrisiko ngrayakake metrik sing meneng-meneng wis mandheg gegandhengan karo nilai; organisasi pamarentah sing ngevaluasi investasi piranti AI butuh pangerten sing cetha babagan persis metrik endi sing isih dipercaya lan endi sing ora maneh, sadurunge komitmen marang keputusan pengadaan utawa kebijakan sing dibangun ing asumsi pangukuran sing kadaluwarsa.

## Prinsip utama

- **Iki pergeseran paradigma ing apa sing diukur metrik, dudu owah-owahan incremental.** Sawetara metrik sing wis ana meneng-meneng wis mandheg tegese apa sing biyen dikarepake.
- **Volume output ora tau dadi proksi nilai sing bisa diandelake, lan saiki dadi aktif ora bisa diandelake.** Peringatan topik 3.4 tansah bener; pergeseran iki ndadekake ora nggatekake luwih larang banget.
- **Celah antarane kacepetan adopsi AI lan kacepetan adaptasi pangukuran iku risiko sejati.** Organisasi ngadopsi piranti luwih cepet tinimbang nimbang maneh metrike.
- **Ora kabeh metrik ing buku iki kena pengaruh padha.** Metrik asil (Bagian 5) luwih tahan banget marang pergeseran iki tinimbang metrik aktivitas lan output mentah.
- **Pergeseran iki ing saindhenging industri lan terus-terusan, dudu panyesuaian sepisan.** Arepna owah-owahan terus nalika piranti lan pola adopsie terus berkembang.

## Rekomendasi

### Audit set metrikmu kanthi eksplisit kanggo validitas jaman-AI

Telusuri dashboardmu saiki lan, kanggo saben metrik, takon langsung: apa tim sing nggunakake bantuan AI abot nanging ora ngasilake nilai nyata luwih akeh tinimbang sadurunge bakal nuduhake bacaan sing luwih apik ing metrik iki. Cacah aktivitas, frekuensi commit, lan frekuensi deployment mentah (tanpa pager pengaman stabilitas sing dipasangake, topik 2.10) paling kena. Metrik asil saka Bagian 5, laju cacat sing lolos, adopsi fitur, asil bisnis, relatif tahan, amarga ngukur asil sejati tinimbang volume aktivitas sing ngasilake.

### Tinjaunen maneh frekuensi deployment lan lead time khusus, kanthi perhatian pager pengaman sing ditingkatake

Topik 2.10 wis ngelingake babagan gaming substitusi, mecah karya bermakna dadi deploy sepele kanggo nggedhekake cacah. AI generatif ndadekake pola gaming spesifik iki luwih murah lan luwih gampang diasilake sacara dramatis, sanajan ora sengaja, amarga owah-owahan sepele sing dibantu AI saiki meh gratis diasilake. Kencengna pager pengaman change-failure-rate (topik 2.10) khusus sebanding karo sepira abot tim ngadopsi pangembangan sing dibantu AI, lan waspadai tren ukuran deploy malah luwih cedhak tinimbang sadurunge.

### Perlakokna kapasitas code review minangka bottleneck anyar lan kritis

Yen bantuan AI nambah volume kode sing diusulake kanggo review kanthi dramatis, tahap review (topik 2.9), sing wis asring dadi panyumbang wektu-nunggu paling gedhe ing pipeline pangiriman, dadi kendala sing luwih landhep. Reviewer sing dijaluk ngevaluasi volume kode sing diasilake AI sing luwih dhuwur banget kanthi kacepetan padha kaya sadurunge mesthi salah siji bakal nyuda pipeline utawa nyuda ambane review, risiko rubber-stamp persis sing wis diperingatake topik 2.9, saiki ing sangisore tekanan luwih gedhe banget. Pantau pager pengaman ambane lan kualitas review kanthi perhatian sing ditingkatake nalika volume kode sing diasilake AI mundhak.

### Aja nganggep kode sing diasilake AI nggawa profil cacat padha karo kode sing ditulis manungsa

Bukti awal lan pengalaman praktisi nuduhake kode sing diasilake AI bisa duwe profil cacat beda saka kode sing ditulis manungsa: logika sing katon masuk akal nanging salah kanthi alus, panangan kasus pinggir sing diasilake kanthi yakin nanging salah, utawa kode sing lolos review dhangkal amarga katon idiomatik lan wajar, nanging sejatine ora dipikirake kanthi pangerten sejati babagan konteks spesifik sistem. Perlakokna iki minangka hipotesis sing pantes diuji kanthi aktif marang data cacat sing lolos dhewe (topik 5.1), nandhai cacat miturut apa kode asale umume diasilake AI, tinimbang nganggep hubungan laju-cacat historis sing dadi dhasar praktik kualitas organisasimu isih tetep ora owah.

### Anyari piagam metrik lan proses tata kelolamu kanthi eksplisit kanggo pergeseran iki

Ngetutake disiplin tata kelola topik 1.4, aja ngidini pergeseran iki kedadeyan marang program metrikmu kanthi pasif. Tinjaunen maneh piagam metrikmu kanthi eksplisit, nyebut metrik endi sing butuh pager pengaman anyar, endi sing butuh dipensiunake, lan endi sing isih dipercaya, minangka keputusan tata kelola sing sengaja tinimbang drift sing ora ditliti. Dokumentasikna nalarane, amarga iki persis jinis pergeseran definisional lan kontekstual sing diperingatake topik 1.4 bisa kedadeyan meneng-meneng lan diketemokake mung luwih akhir.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Terus nglaporake metrik sadurunge AI tanpa owah | Ora ana gangguan, pelaporan sing akrab | Ngrisiko ngrayakake metrik sing meneng-meneng wis mandheg gegandhengan karo nilai |
| Audit set metrik lengkap lan revisi sing sengaja | Mulihake pangukuran sing dipercaya | Mbutuhake upaya analitis nyata lan manajemen owah-owahan organisasi |
| Ninggalake metrik aktivitas lan output kanthi lengkap | Nyingkirake risiko paling kena langsung | Ilang sawetara sinyal kontekstual sing sah migunani (caveat topik 3.4) |
| Ngencengi pager pengaman tanpa audit lengkap | Luwih cepet diimplementasekake | Bisa kelewatan metrik sing paparane kurang jelas tinimbang kasus paling cetha |

Ketegangan utama yaiku **kontinuitas pangukuran versus validitas pangukuran**. Organisasi kanthi bisa dimangerteni luwih seneng terus nglaporake metrik sing akrab kanthi cara sing akrab, amarga ngowahi program metrik duwe biaya lan gangguan organisasi nyata. Nanging terus nglaporake metrik sing meneng-meneng wis mandheg ngukur apa sing biyen diukur luwih ala tinimbang gangguan, iku nyasarake sing aktif. Selesekna ketegangan kuwi kanthi nganggep iki persis jinis owah-owahan tata kelola sing sengaja lan didokumentasi sing diterangake topik 1.4, ngganggu ing jangka cendhak nanging perlu kanggo njaga metrik organisasi tetep jujur.

## Pitakon kanggo dirembug karo tim

1. **Kanggo saben metrik ing dashboard kita, apa tim sing nggunakake bantuan AI abot nanging ora ngasilake nilai nyata luwih akeh bakal nuduhake bacaan sing luwih apik?** Telusuri metrikmu kanthi eksplisit nganggo tes iki; sing gagal iku calon prioritas paling dhuwur kanggo pager pengaman sing direvisi utawa pensiun.

2. **Apa frekuensi deployment utawa volume commit kita wis mundhak wiwit ngadopsi asisten coding AI, lan apa kita wis mriksa apa change failure rate utawa laju cacat obah kanthi cocog?** Tarik data sing dipasangake nyata tinimbang nganggep asil positif utawa negatif.

3. **Apa kapasitas code review kita nyukupi kacepetan kenaikan volume kode sing dibantu AI, utawa ambane review meneng-meneng erosi ing sangisore tekanan sing ditambah?** Priksa metrik tahap review (topik 2.9) khusus kanggo tandha risiko rubber-stamp sing saya kuwat.

4. **Apa kita nandhai cacat miturut apa kode asale umume diasilake AI, lan yen ya, apa sing ditunjukake data kuwi nganti saiki?** Yen saiki sampeyan ora nandhai iki, rembugen apa sing dibutuhake kanggo miwiti, amarga data iki langsung relevan kanggo apa asumsi kualitas historismu isih bener.

5. **Apa kita wis kanthi sengaja nijnjau maneh piagam metrik kita (topik 1.4) ing cahya pergeseran iki, utawa praktik pangukuran kita mung terus ora owah?** Yen jawaban jujure sing terakhir, celah kuwi persis sing disaranake topik iki kanggo ditutup dhisik.

6. **Kaya apa yen organisasi kita kecekel ora siyaga dening pergeseran iki, ngrayakake metrik sing wis mandheg tegese apa sing dikira?** Eksperimen pikiran konkret lan rada ora kepenak iki mbantu motivasi audit sing disaranake topik iki sadurunge, dudu sawise, skenario kuwi sejatine kedadeyan.

## Pandhangan miturut sektor

**Startup.** Adopsi piranti AI sing cepet iku umum lan asring kauntungan kompetitif sejati, nanging kacepetan sing padha sing ndadekake adopsi narik ndadekake drift metrik sing ora ditliti luwih mungkin. Bangun kebiasaan mriksa metrik asil (Bagian 5) bareng efisiensi apa wae sing sampeyan laporake saka adopsi AI, tinimbang nglaporake perbaikan kacepetan piyambak.

**Usaha cilik.** Bantuan coding AI bisa nggedhekake kapasitas tim cilik kanthi bermakna, nanging tolak godaan nglaporake kenaikan output mentah minangka sukses sing ora ambigu tanpa mriksa pager pengaman kualitas; tim cilik duwe kapasitas luwih kurang kanggo nyerep masalah kualitas sing ora kedeteksi tinimbang organisasi luwih gedhe kanthi redundansi luwih akeh.

**Perusahaan gedhe.** Skala risiko iki nambah kanthi signifikan ing kene, amarga adopsi AI ing puluhan utawa atusan tim bebarengan bisa mindhah validitas metrik saindhenging organisasi sadurunge tim siji weruh pola kanthi lokal. Lakokna audit set-metrik sing disaranake topik iki ing tingkat organisasi, ora mung tim demi tim, lan anyari tata kelola (topik 1.4) kanthi pusat lan eksplisit.

**Pamarentah.** Organisasi sektor publik asring ngadopsi teknologi anyar luwih ati-ati, nanging metrik lan tolok ukur sing digunakake kanggo ngevaluasi program teknologi pamarentah asring dijupuk saka utawa dibandhingake karo data industri sektor swasta sing dhewe obah ing sangisore tekanan padha iki. Pahami kanthi eksplisit tolok ukur industri endi sing sampeyan bandhingake sing wis kena pengaruh pergeseran iki sadurunge nggunakake kanggo nyetel pangarep-arep utawa ngevaluasi kinerja.

## Conto

**Perusahaan gedhe.** Pimpinan rekayasa perusahaan teknologi finansial weruh frekuensi deployment wis mundhak meh 40% ing rong kuartal sawise adopsi asisten coding AI sing amba, lan kawitan nglaporake iki minangka kemenangan produktivitas sing prasaja ing presentasi dewan. Analisis tindak lanjut sing luwih ati-ati, dipicu pitakon anggota dewan skeptis babagan apa kualitas wis dicek, nemokake change failure rate wis mundhak meh bareng karo frekuensi deployment, sacara lengkap ngimbangi keuntungan sing katon sawise metrik stabilitas sing dipasangake sejatine dipriksa. Pelaporan perusahaan sing direvisi saiki nampilake frekuensi deployment lan change failure rate bareng kanthi eksplisit nalika klaim produktivitas sing dibantu AI digawe, ngindhari klaim sing nyasarake lan meh umum sadurunge.

**Pamarentah.** Departemen TI pamarentah negara bagian sing nyoba bantuan coding AI kanggo subset tim rekayasane nemokake yen output kode mentah saben insinyur wis mundhak kanthi substansial, angka sing kawitan dikutip kanthi apik ing review pilot internal. Analisis sing luwih cedhak, dipicu pituduh buku iki dilebokake menyang kerangka evaluasi departemen, mriksa laju cacat sing lolos kanggo karya sing dibantu AI versus ora dibantu AI khusus lan nemokake laju cacat sing rada mundhak ing kohort sing dibantu AI, konsentrasi ing panangan kasus pinggir kanggo kahanan warga sing ora lumrah sing ora kapapar piranti AI sajrone latihan. Temuan iki ora mandhegake pilot nanging nuntun kenaikan spesifik lan ditargetake ing ketatan review kanggo owah-owahan sing dibantu AI sing nyentuh logika kasus-pinggir kelayakan, ngatasi risiko sejati sing metrik output mentah piyambak ora bakal tau mbukak.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka nglakokake audit iki kanthi proaktif yaiku ngindhari rasa isin umum utawa tingkat dewan saka nglaporake metrik sing, ing sangisore pengawasan, ora ngukur apa-apa sing nyata, persis skenario sing meh diasilake conto teknologi finansial ing ndhuwur. Organisasi sing mlaku ngarep saka pergeseran iki njaga kredibilitas karo pemangku kepentingane; sing kecekel nglaporake metrik kothong mbayar biaya reputasi sing nyata, lan umume bisa dihindari.

Total biaya kepemilikan yaiku upaya analitis kanggo ngaudit set metrik sing wis ana, ngencengi pager pengaman, lan nganyari dokumentasi tata kelola, investasi sepisan lan moderat relatif marang risiko terus-terusan saka terus nglaporake metrik sing meneng-meneng wis mandheg ngukur apa sing diklaim. Biaya iki uga bola-bali ing tingkat sing luwih kurang, amarga pergeseran iki terus-terusan, dudu kedadeyan sepisan, lan audit ulang périodik nalika piranti lan pola adopsi terus berkembang iku tambahan permanen sing wajar kanggo irama tata kelola metrik.

## Anti-pola lan jebakan

- **Terus nglaporake metrik aktivitas jaman-sadurunge-AI tanpa owah lan tanpa kritis:** ngrisiko ngrayakake metrik sing meneng-meneng wis mandheg gegandhengan karo nilai nyata.
- **Nglaporake kenaikan frekuensi deployment utawa volume output tanpa pager pengaman stabilitas sing dipasangake:** mbaleni peringatan topik 2.10 kanthi taruhan luwih dhuwur banget ing sangisore pangembangan sing dibantu AI.
- **Nganggep kode sing diasilake AI nggawa profil cacat padha karo kode sing ditulis manungsa tanpa mriksa:** asumsi sing ora diuji sing bisa aktif salah.
- **Ngidini ambane review erosi meneng-meneng ing sangisore volume kode sing diasilake AI sing ditambah:** risiko rubber-stamp saka topik 2.9, dikuwatake.
- **Nganggep pergeseran iki minangka panyesuaian sepisan tinimbang kuwatir terus-terusan:** piranti lan pola adopsie terus berkembang, lan praktik pangukuran butuh njaga kacepetan.
- **Mbandhingake karo tolok ukur industri tanpa ngerti apa tolok ukur kuwi dhewe wis obah ing sangisore tekanan padha:** ngrisiko rasa kinerja relatif sing palsu.

## Model kematangan

- **Tingkat 1, Miwiti:** Metrik jaman-sadurunge-AI dilaporake tanpa owah, tanpa kesadaran yen adopsi AI bisa mengaruhi validitase.
- **Tingkat 2, Ngembangake:** Sawetara kesadaran babagan pergeseran ana, nanging ora ana audit sistematis saka set metrik sing wis ana.
- **Tingkat 3, Standarisasi:** Audit set-metrik lengkap wis dilakokake, kanthi pager pengaman diencengi lan metrik didokumentasi minangka kena pengaruh utawa tahan, saindhenging organisasi.
- **Tingkat 4, Ngatur:** Cacat lan asil kualitas ditandhai kanthi aktif lan dilacak miturut tingkat bantuan AI kanggo nguji, dudu nganggep, apa hubungan kualitas historis organisasi isih bener.
- **Tingkat 5, Orkestrasi:** Organisasi duwe praktik dewasa lan terus-terusan kanggo nijnjau maneh metrike nalika piranti AI lan pola adopsi terus berkembang, lan bisa nuduhake keputusan tata kelola spesifik sing digawe kanthi proaktif kanggo nanggapi pergeseran iki tinimbang kanthi reaktif sawise masalah muncul.

## Gagasan kanggo dirembug

1. Metrik endi saka kita saiki sing bakal paling ngluhurake tim sing nggunakake bantuan AI abot nanging ora ngasilake nilai nyata luwih akeh?
2. Apa frekuensi deployment kita mundhak wiwit adopsi AI, lan apa change failure rate obah bareng?
3. Apa kita nandhai asil kualitas miturut tingkat bantuan AI, lan apa sing bakal ditunjukake data kuwi?
4. Apa kapasitas review kita nyukupi kenaikan volume kode sing diasilake AI?
5. Tolok ukur industri apa sing saiki kita bandhingake, lan apa tolok ukur kuwi dhewe wis obah ing sangisore tekanan iki?

## Poin utama

- AI generatif iku **pergeseran paradigma ing apa sing diukur sawetara metrik sing wis ana**, dudu owah-owahan piranti incremental; sawetara metrik meneng-meneng wis mandheg tegese apa sing biyen dikarepake.
- **Metrik aktivitas lan output mentah paling kena**; metrik asil (Bagian 5) relatif tahan.
- **Kencengna pager pengaman, utamane change failure rate**, sebanding karo adopsi pangembangan sing dibantu AI.
- **Uji, dudu anggep, apa kode sing diasilake AI nggawa profil cacat beda** saka kode sing ditulis manungsa, nggunakake data cacat sing lolos sing ditandhai.
- Perlakokna iki minangka **kuwatir tata kelola terus-terusan, dudu sepisan** (topik 1.4), amarga piranti lan pola adopsie terus berkembang.

## Referensi lan bacaan luwih lengkap

- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (dhasar pangukuran adhedhasar asil sing dipratelakake topik iki dadi luwih, dudu kurang, penting ing sangisore pergeseran iki).
- Riset GitHub babagan AI pair programming lan produktivitas pangembang (riset industri babagan efek sing bisa diukur saka pangembangan sing dibantu AI).
- Program DevOps Research and Assessment saka Google Cloud, [dora.dev](https://dora.dev/) (riset State of DevOps terus-terusan sing nggabungake temuan adopsi AI ing taun-taun pungkasan).
- *The Tyranny of Metrics*, dening Jerry Z. Muller (kasus umum kanggo skeptisisme marang metrik adhedhasar volume, langsung relevan nalika volume output dadi murah).

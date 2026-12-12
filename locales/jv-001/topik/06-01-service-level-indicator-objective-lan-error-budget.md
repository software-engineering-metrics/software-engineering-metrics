# 6.1 Service level indicator, objective, lan error budget

## Ringkesan lan motivasi

**[Site reliability engineering](https://en.wikipedia.org/wiki/Site_reliability_engineering) (SRE)**, disiplin sing dipelopori ing Google lan didokumentasi ing buku *Site Reliability Engineering*, nyumbang kosakata sing dibangun topik iki langsung: **service level indicator (SLI)** iku sinyal kesehatan layanan sing diukur langsung, latensi request, laju kesalahan, ketersediaan. **Service level objective (SLO)** iku rentang target kanggo indikator kuwi, 99,9% request kasil ing 200 milidetik, umpamane. Lan **error budget** iku kekurangan sing diidini, 0,1% request sing diijini gagal, dianggep dudu cacat sing kudu dibusak nanging sumber daya sing bisa dibelanjakake sing bisa digunakake kanthi sengaja kanggo njupuk risiko: ngirim owah-owahan beresiko, nglakokake eksperimen, utawa mung nampa yen keandalan sampurna ora bisa dicapai lan, ngluwihi titik tartamtu, ora sepadan karo biayane.

Gagasan pungkasan iki, error budget minangka sumber daya sing bisa dibelanjakake tinimbang angka sing diminimalake menyang nol, iku konsep paling penting ing topik iki lan bisa dikandhakake ing kabeh bagian iki. Ngatasi ketegangan sing ngganggu akeh organisasi: rekayasa pengin ngirim fitur lan njupuk risiko sing wajar; operasi pengin stabilitas maksimal. Tanpa error budget sing dibagi lan kaukur, iki dadi negosiasi tanpa mandheg lan sarat politik. Kanthi iku, dadi aturan prasaja lan obyektif: belanja bebas nalika anggaran isih ana, alon lan prioritasake karya stabilitas kanthi otomatis sawise entek. Iki ngowahi ora setuju filosofis dadi aritmatika.

Kanggo tim gedhe, SLO lan error budget sing ndadekake keandalan bisa diukur lan bisa dirundingake tinimbang absolut sing ora bisa dicapai lan ora dinyatakake sing saben tim meneng-meneng gagal nyukupi nalika rumangsa salah samar. Organisasi enterprise nggunakake SLO kanggo netepake pangarep-arep cetha lan kontraktual antar tim lan karo pelanggan; organisasi pamarentah sing ngoperasikake infrastruktur publik kritis nggunakake kanggo netepake target keandalan sing bisa dipertahanake lan bisa dibenerake kanthi umum tinimbang standar kasampurnan mokal sing ora bisa ditahan sistem nyata apa wae.

## Prinsip utama

- **Keandalan 100% iku target sing salah kanggo meh sistem apa wae.** Biasane ora bisa dicapai, lan ngoyak ngluwihi titik tartamtu kanthi aktif ngobral kacepetan tanpa manfaat pangguna sing bermakna.
- **SLO kudu nggambarake apa sing sejatine disadari lan dipeduleni pangguna**, dudu angka bunder sembarangan sing dipilih amarga muni nyenengake.
- **Error budget ngowahi keandalan dadi sumber daya sing bisa dibelanjakake**, menehi rekayasa lan operasi aturan obyektif lan bareng kanggo kapan ngirim cepet lan kapan alon.
- **SLI kudu diukur saka pengalaman pangguna sejati** ing ngendi bisa, ora mung saka kesehatan sistem internal sing dilaporake dhewe.
- **Entek error budget micu tanggapan sing wis ditemtokake lan disepakati**, dudu bantahan ad hoc saben kedadeyan.

## Rekomendasi

### Pilih SLI sing nggambarake pengalaman pangguna sejati

Pilih indikator sing diukur sacedhak mungkin karo pengalaman pangguna sejati: laju sukses request lan latensi sing diukur ing edge utawa load balancer, ora mung health check layanan internal sing bisa nglaporake "sehat" nalika pangguna ngalami masalah nyata. SLI sing ngukur perkara sing ora tau sejatine disadari pangguna, komponen internal sing sacara teknis urip nalika request sakabehe isih gagal, ngukur perkara sing salah sepira gampang instrumentasine.

### Setel target SLO adhedhasar apa sing sejatine dibutuhake pangguna, dudu angka bunder sembarangan

Tolak refleks nyetel target kaya "uptime 99,99%" mung amarga muni ketat kanthi nyengsemake. Tinimbang, riset tingkat keandalan apa sing sejatine disadari lan dipeduleni pangguna, diinformasikake data insiden historis, riset pangguna, lan biaya sing wis dituduhake kanggo nggayuh saben tambahan keandalan, amarga saka 99,9% menyang 99,99% asring butuh upaya rekayasa luwih akeh banget tinimbang saka 99% menyang 99,9%, kanggo manfaat sing nyusut lan pungkasane ora bisa dirasakake pangguna.

### Perlakokna error budget minangka sumber daya sing bisa dibelanjakake kanthi tanggapan wis ditemtokake kanggo entek

Itungen error budget langsung saka SLO (target ketersediaan 99,9% sajrone 30 dina ngidini kira-kira 43 menit downtime sing diidini) lan lacaken belanja marang terus-terusan. Sepakati, sadurunge lan sadurunge insiden spesifik apa wae, apa sing kedadeyan nalika anggaran entek: kebijakan umum lan efektif yaiku karya fitur mandheg lan prioritas tim pindah kanthi otomatis menyang karya keandalan nganti anggaran pulih. Aturan sing wis ditemtokake iki nyingkirake kabutuhan ngrembug maneh kompromi ing sangisore tekanan nalika saben insiden individu.

### Gunakna error budget kanggo nggawe keputusan risiko sing sengaja lan diinformasikake

Error budget sing sehat lan ora kebelanjakake dudu perkara sing kudu ditimbun; iku ijin kanggo njupuk risiko sing wajar, ngirim owah-owahan kanthi risiko dhuwur nanging bisa ditampa, nglakokake eksperimen chaos engineering (topik chaos engineering ing buku sedulur `software-engineering-guide` mbahas iki langsung), utawa nampa owah-owahan arsitektur sing luwih beresiko, amarga anggaran ana khusus kanggo dibelanjakake kanthi sengaja tinimbang dilestarekake tanpa disentuh. Error budget sing ora tau kebelanjakake nuduhake salah siji tim sing kakehan konservatif utawa SLO sing disetel kakehan longgar relatif marang keandalan sing sejatine dicapai, loro-lorone pantes diselidiki.

### Tinjaunen lan revisi SLO périodik, adhedhasar bukti, dudu inersia

SLO sing disetel pirang-pirang taun kepungkur bisa ora nggambarake maneh pangarep-arep pangguna saiki, arsitektur sistem, utawa prioritas bisnis. Tinjaunen SLO ing irama reguler, mriksa keandalan historis sing dicapai, umpan balik pangguna, lan apa target isih makili titik kompromi bermakna tinimbang salah siji target sing gampang kecekel sing bisa dikenceng kanggo ngidini luwih akeh kacepetan ing panggonan liya, utawa sing ora realistis sing wis efektif ditinggal tim kanggo dicekel.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Ora ana SLO resmi ("sehandal mungkin" implisit) | Ora ana beban nyetel | Negosiasi tanpa mandheg lan ora ana dhasar antarane kacepetan lan stabilitas; ora ana aturan bareng |
| SLO aspirasional lan dhuwur banget (99,99%+) | Menehi sinyal keseriusan babagan keandalan | Asring biaya ora perlu; asil nyusut ngluwihi apa sing sejatine disadari pangguna |
| SLO adhedhasar bukti lan dhasar pengalaman pangguna | Nggambarake nilai sejati; bisa dipertahanake lan bisa dicapai | Mbutuhake data lan analisis nyata kanggo nyetel kanthi bener |
| Error budget kanthi tanggapan entek sing wis ditemtokake | Nyingkirake negosiasi ad hoc; keputusan obyektif lan cepet | Mbutuhake dhukungan organisasi lan disiplin kanggo sejatine nuruti aturan sing wis ditemtokake |

Ketegangan utama yaiku **aspirasi versus kemampuan dicapai**. SLO aspirasional lan dhuwur rumangsa menehi sinyal keseriusan babagan kualitas, nanging ngoyak keandalan ngluwihi apa sing sejatine disadari pangguna ngobral kacepetan nyata tanpa manfaat sejati, lan target ora realistis sing tim ora tau sejatine nyukupi ngajari kabeh wong mandheg nganggep SLO kanthi serius babar pisan. Selesekna ketegangan kuwi kanthi ndhasari SLO ing bukti nyata, apa sing disadari pangguna, apa sing sejatine wis dicapai sistem ing sejarah, pira biaya saben tambahan, tinimbang ing aspirasi utawa kepengin katon ketat ing kartu skor.

## Pitakon kanggo dirembug karo tim

1. **Apa SLO kita saiki didhasarake ing bukti babagan apa sing sejatine disadari pangguna, utawa disetel kanthi aspirasional amarga angka dhuwur rumangsa cocog serius?** Lacaken asal target saiki, yen bisa, lan nilai kanthi jujur apa nggambarake riset pangguna nyata utawa intuisi rekayasa piyambak.

2. **Apa kita duwe tanggapan sing wis ditemtokake lan disepakati kanggo entek error budget, utawa kompromi dirembug maneh saben kedadeyan?** Yen jawaban jujure sing terakhir, celah kuwi pantes ditutup sadurunge insiden sabanjure meksa bantahan ing sangisore tekanan.

3. **Apa error budget kita tau sejatine dibelanjakake kanthi sengaja, ing owah-owahan risiko sing diitung utawa eksperimen, utawa mung tau dikonsumsi kanthi ora sengaja liwat insiden?** Anggaran sing ora tau kebelanjakake kanthi sengaja bisa nuduhake tim sing kakehan ati-ati sing kelewatan kesempatan sah sing ana anggaran kanggo ngaktifake.

4. **Apa SLI kita diukur saka pengalaman pangguna sejati, utawa saka kesehatan sistem internal sing bisa ora nggambarake apa sing sejatine dialami pangguna?** Priksa instrumentasi saiki marang pembedaan spesifik iki; iki celah umum sanajan ing program keandalan sing wis dewasa.

5. **Kapan pungkasan kita nijnjau SLO marang bukti saiki, lan apa ana sing owah, pangarep-arep pangguna, arsitektur sistem, prioritas bisnis, sing mbenerake revisi?** Yen sampeyan ora kelingan tinjauan anyar, ora anane kuwi dhewe pantes dirembug.

6. **Regane pira kanggo kita, ing upaya rekayasa, kanggo munggahake SLO saiki kanthi siji "sanga" keandalan tambahan, lan apa biaya kuwi dibenerake dening manfaat pangguna sejati apa wae?** Pambingkaian biaya-manfaat konkret iki mbantu ndhasari ketegangan aspirasi-versus-kemampuan-dicapai ing angka nyata tinimbang preferensi abstrak.

## Pandhangan miturut sektor

**Startup.** SLO resmi asring ora perlu banget awal, nalika tim bisa nanggapi masalah keandalan langsung lan ora resmi. Adopsi paling ora SLO kasar lan ora resmi sawise sampeyan duwe pelanggan mbayar nyata sing gumantung marang uptime, amarga disiplin target eksplisit, sanajan dilacak longgar, mbantu prioritasake karya keandalan marang tekanan fitur luwih awal tinimbang sing dipikir umume perusahaan enom.

**Usaha cilik.** Umume platform hosting lan observability modern nglaporake data uptime lan latensi dhasar kanthi persiapan minimal; gunakna iki kanggo nyetel SLO prasaja lan bisa dicapai tinimbang sing aspirasional sing sampeyan ora bisa realistis nglacak utawa tumindak karo kapasitas operasional winates.

**Perusahaan gedhe.** SLO ing skala iki asring dadi dhasar service level agreement kontraktual kanthi akibat finansial nyata, sing ndadekake penetapan target adhedhasar bukti lan manajemen error-budget sing disiplin utamane penting. Investasia ing SLI sing didhasarake pengalaman pangguna sejati tinimbang health check internal sing gampang, lan tetepna kebijakan tanggapan-entek sing wis ditemtokake kanthi resmi, kanthi dhukungan eksekutif, sadurunge dibutuhake ing sangisore tekanan.

**Pamarentah.** Target keandalan sektor publik kanggo infrastruktur kritis kadhang nggawa bobot hukum utawa regulasi, lan target ora realistis lan ora kecekel sing ditemokake nalika audit utawa insiden publik ngrusak kredibilitas institusi kanthi signifikan. Setel target adhedhasar kabutuhan pangguna lan misi sing sejati lan didokumentasi, lan transparan kanthi umum babagan kompromi sengaja sing diwakili error budget, tinimbang nuduhake standar kasampurnan sing ora bisa dicapai.

## Conto

**Perusahaan gedhe.** Perusahaan panyimpenan cloud, pirang-pirang taun, nargetake "uptime maksimal" tanpa SLO resmi, nuntun ketegangan kronis lan ora rampung antarane tim produk (pengin ngirim fitur cepet) lan tim infrastruktur (pengin ati-ati maksimal), dirembug anyar ing saben rapat perencanaan rilis. Ngadopsi SLO ketersediaan 99,95% resmi kanthi error budget eksplisit lan kebijakan sing wis ditemtokake, karya fitur mandheg kanthi otomatis nalika anggaran entek, ngrampungake negosiasi sing bola-bali kanthi lengkap: loro tim bisa ndeleng angka sing padha lan setuju marang aturan sing padha, lan perusahaan nglaporake kenaikan sing kaukur ing fitur sing dikirim sajrone periode anggaran sehat bareng perlambatan sing kaukur lan sengaja sajrone rong periode ing taun sabanjure nalika anggaran sejatine entek, persis kaya sing dimaksudake kebijakan.

**Pamarentah.** Sistem tandha peringatan publik layanan cuaca nasional wis ngoperasikake pirang-pirang taun ing sangisore pangarep-arep ora resmi "tansah kasedhiya," tanpa target sing didokumentasi lan tekanan operasional sing signifikan lan ora ditangani marang tim on-call sing nyoba nyukupi standar sing ora dinyatakake lan efektif mokal. SLO resmi sing anyar diadopsi, ketersediaan 99,9% kanthi panjlentrehan error budget umum sing dikomunikasekake kanthi cetha, menehi tim operasi ijin eksplisit lan bisa dipertahanake kanggo njadwalake jendela pangreksan terencana ing njero anggaran, perkara sing dadi angel sacara politik dening pangarep-arep "tansah kasedhiya" sing ora dinyatakake sadurunge sanajan tenan dibutuhake kanggo kesehatan sistem jangka dawa. Komunikasi umum sing nerangake konsep error budget langsung, tinimbang ndhelikake, ditampa kanthi apik minangka tandha praktik operasional sing jujur lan dewasa tinimbang nyuda komitmen marang kualitas layanan.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka ngadopsi SLO lan error budget kanthi resmi yaiku ngrampungake negosiasi tanpa mandheg lan larang sacara politik antarane kacepetan lan stabilitas nganggo siji aturan sing dibagi lan obyektif. Conto panyimpenan cloud ing ndhuwur nuduhake iki kanthi konkret: pirang-pirang taun ketegangan bola-bali lan ora rampung antarane rong tim dirampungake nganggo siji target resmi lan kebijakan sing wis ditemtokake, mbebasake energi organisasi sing signifikan sing sadurunge dienggo mbaleni rembugan kompromi sing padha.

Total biaya kepemilikan kalebu upaya analisis kanggo nyetel target adhedhasar bukti kanthi bener lan disiplin kanggo nuruti tanggapan entek sing wis ditemtokake sanajan ing sangisore tekanan kanggo ngirim fitur sing utamane dikarepake. Biaya disiplin kuwi nyata, nanging luwih murah banget tinimbang biaya terus-terusan negosiasi kronis lan ora rampung sing nguras energi organisasi ing saben siklus perencanaan tanpa wates.

## Anti-pola lan jebakan

- **Nyetel SLO aspirasional tanpa bukti ing mburine:** ngasilake target ora realistis sing mandheg dianggep serius dening tim, utawa sing larang banget ngoyak manfaat sing ora disadari pangguna.
- **Ora ana tanggapan sing wis ditemtokake kanggo entek error budget:** meksa bantahan kompromi angel sing padha ing sangisore tekanan saben kedadeyan.
- **Ngukur SLI saka kesehatan sistem internal tinimbang pengalaman pangguna sejati:** bisa nglaporake "sehat" nalika pangguna ngalami masalah nyata.
- **Ora tau sejatine mbelanjakake error budget sehat kanthi sengaja:** bisa nuduhake kakehan ati-ati lan kesempatan sah sing kelewatan.
- **Nyetel target sepisan lan ora tau ngunjungi maneh:** SLO bisa dadi basi nalika pangarep-arep pangguna, arsitektur, lan prioritas owah.
- **Nganggep kebijakan error budget opsional ing sangisore tekanan:** aturan sing wis ditemtokake sing diganti saben ora kepenak ora menehi nilai pengambilan keputusan nyata.

## Model kematangan

- **Tingkat 1, Miwiti:** Target keandalan iku implisit utawa aspirasional, tanpa SLO, SLI, utawa error budget resmi sing ditetepake.
- **Tingkat 2, Ngembangake:** Sawetara layanan duwe SLO ora resmi, nanging SLI bisa ora nggambarake pengalaman pangguna sejati lan ora ana kebijakan entek sing wis ditemtokake.
- **Tingkat 3, Standarisasi:** SLO adhedhasar bukti kanthi SLI pengalaman-pangguna sejati lan kebijakan entek error-budget sing wis ditemtokake wis mapan kanthi konsisten ing layanan kritis.
- **Tingkat 4, Ngatur:** Error budget dibelanjakake kanthi aktif lan sengaja kanggo njupuk risiko sing diitung, lan SLO ditinjau lan direvisi ing irama reguler lan adhedhasar bukti.
- **Tingkat 5, Orkestrasi:** SLO lan error budget diintegrasekake saindhenging organisasi minangka mekanisme bareng lan obyektif kanggo nyeimbangake kacepetan lan stabilitas, lan organisasi bisa nuduhake keputusan spesifik sing ditindakake kerangka sing ora bakal dirampungake kanthi efektif dening negosiasi tanpa dhasar.

## Gagasan kanggo dirembug

1. Apa SLO kita saiki didhasarake ing bukti, utawa ing aspirasi?
2. Apa kita duwe tanggapan sing wis ditemtokake kanggo entek error budget sing bakal sejatine kita turuti ing sangisore tekanan?
3. Kapan pungkasan kita sengaja mbelanjakake error budget sehat kanggo risiko sing diitung?
4. Apa SLI kita ngukur pengalaman pangguna sejati utawa health check internal sing gampang?
5. Regane pira kanggo kita munggahake SLO kanthi siji "sanga" tambahan, lan apa biaya kuwi dibenerake?

## Poin utama

- **Service level indicator (SLI)** ngukur pengalaman pangguna sejati; **service level objective (SLO)** iku target adhedhasar bukti; **error budget** iku kekurangan sing diidini lan bisa dibelanjakake kanthi sengaja.
- **Keandalan 100% biasane target sing salah**; dhasari SLOmu ing apa sing sejatine disadari pangguna lan apa sing sejatine regane saben tambahan.
- Perlakokna error budget minangka **sumber daya sing bisa dibelanjakake kanthi tanggapan entek sing wis ditemtokake**, nyingkirake kabutuhan ngrembug maneh kacepetan-versus-stabilitas ing sangisore tekanan saben wektu.
- Ukur SLI saka **pengalaman pangguna sejati**, dudu mung health check internal sing gampang.
- **Tinjaunen lan revisi SLO périodik**, adhedhasar bukti, amarga target basi ilang migunane nalika sistem lan pangguna owah.

## Referensi lan bacaan luwih lengkap

- *Site Reliability Engineering: How Google Runs Production Systems*, dening Betsy Beyer, Chris Jones, Jennifer Petoff, lan Niall Richard Murphy, eds. (teks dhasar sing nemtokake SLI, SLO, lan error budget).
- *The Site Reliability Workbook*, dening Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara, lan Stephen Thorne, eds. (pituduh praktis babagan ngimplementasekake SLO lan error budget).
- *Implementing Service Level Objectives*, dening Alex Hidalgo (pituduh komprehensif lan fokus-praktisi kanggo ngrancang lan ngoperasikake SLO).
- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (hubungan antarane praktik keandalan lan kinerja pangiriman).

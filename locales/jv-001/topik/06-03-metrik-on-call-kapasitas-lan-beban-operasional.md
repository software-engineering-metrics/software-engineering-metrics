# 6.3 Metrik on-call, kapasitas, lan beban operasional

## Ringkesan lan motivasi

Keandalan sing dienalake topik 6.1 lan tanggapan insiden sing diukur topik 6.2 loro-lorone gumantung marang sistem manungsa sing diukur topik iki langsung: rotasi on-call, insinyur sing nggawa pager lan nanggapi nalika ana sing rusak, lan kapasitas infrastruktur sing nemtokake pira beban sing bisa diserep sistem sadurunge wiwit rusak. Organisasi bisa duwe SLO apik banget, error budget sing dirancang kanthi apik, lan budaya insiden sing tenan tanpa nyalahake, nanging isih nggawe insinyur on-call kelelahan liwat beban sing ora lestari sing pungkasane nurunake keandalan sing dibangun praktik liyane kuwi kanggo dilindhungi.

Topik iki nganggep beban operasional minangka kulawarga metrik dhewe, nyambung langsung karo pangukuran kesejahteraan lan [burnout](https://en.wikipedia.org/wiki/Occupational_burnout) topik 3.2 nanging spesifik kanggo stres akut tartamtu saka nggawa pager: turu keganggu, biaya psikologis saka on-call sanajan ora ana kedadeyan, lan beban kumulatif saka beban insiden sing kerep lan disebar ala. Organisasi sing ngukur keandalan sistemé kanthi tliti nanging ora tau ngukur kelestarian manungsa sing njaga sistem kuwi tetep andal mung ngukur setengah gambar, lan setengah sing ora diukur cenderung pungkasane muncul minangka attrition, kualitas tanggapan insiden sing mudhun saka penanggap sing kelelahan, utawa loro-lorone.

Kanggo tim gedhe, metrik on-call lan kapasitas mbukak masalah penyeimbangan beban sing niru kuwatir konsentrasi pengetahuan topik 3.5: sawetara cilik insinyur nyerep bagean ora proporsional saka page, asring wong paling berpengalaman persis amarga bisa ngrampungake insiden paling cepet, sing nggawe risiko burnout lan risiko bus-factor bebarengan. Organisasi enterprise lan pamarentah sing mlaku layanan kritis sadina-natas gumantung marang metrik topik iki kanggo nyusun rotasi on-call kanthi lestari tinimbang nemokake biaya sejati mung liwat attrition.

## Prinsip utama

- **Beban on-call iku sumber daya sing bisa diukur lan diatur**, dudu beban ora bisa dihindari lan tanpa wates sing mung kudu diserep insinyur.
- **Frekuensi page lan distribusi page loro-lorone penting.** Rata-rata saindhenging tim bisa ndhelikake konsentrasi abot ing sawetara cilik individu.
- **Gangguan sajrone on-call nggawa biaya sanajan ora ana insiden sejatine kedadeyan**, bobot psikologis saka bisa dihubungi lan tanggung jawab.
- **Perencanaan kapasitas lan beban on-call nyambung.** Infrastruktur sing kurang disediakake ngasilake luwih akeh page, langsung nambah beban on-call.
- **Sistem on-call sing lestari nglindhungi keandalan dhewe**, amarga penanggap sing kelelahan nggawe keputusan sing luwih alon lan luwih gampang salah sajrone insiden.

## Rekomendasi

### Lacaken frekuensi lan distribusi page, ora mung rata-rata tingkat tim

Ukur pira page sing ditampa saben insinyur on-call individu, ora mung rata-rata saindhenging tim sing bisa ndhelikake konsentrasi abot. Padha karo kuwatir bus-factor topik 3.5 lan beban reviewer topik 2.9, beban on-call asring konsentrasi ing sawetara cilik wong berpengalaman sing bisa ngrampungake insiden paling cepet, persis pola sing nggawe risiko burnout lan titik kegagalan tunggal sing mbebayani. Seimbangna maneh rotasi kanthi sengaja nalika konsentrasi iki muncul.

### Ukur biaya psikologis on-call, ora mung wektu insiden aktif

On-call nggawa biaya nyata sanajan sajrone shift kanthi nol page sejati: kualitas turu sing suda saka ngarepake kemungkinan gangguan, aktivitas pribadi sing diwatesi, lan stres tingkat kurang saka tanggung jawab terus-terusan. Ing ngendi bisa, tangkepen iki liwat data survei (topik 3.7) khusus babagan pengalaman on-call, kapisah saka kepuasan umum, amarga tim bisa nglaporake kepuasan umum sing wajar nalika on-call khusus meneng-meneng ngrusak kesejahteraan.

### Setel watesan eksplisit babagan frekuensi on-call sing lestari

Tetepna frekuensi maksimal sing wajar kanggo sepira kerep individu apa wae kudu on-call, umume ora luwih saka sak minggu ing patang utawa lima, lan lacaken frekuensi rotasi sejati marang watesan kuwi. Rotasi sing sacara teknis duwe wong cukup ing dhaptar nanging kanthi efektif gumantung marang loro utawa telu amarga celah katrampilan utawa kendala kasedhiyan sejatine ora nyukupi watesan, ora preduli apa sing dituduhake jadwal nominal.

### Sambungna perencanaan kapasitas langsung karo beban on-call

Infrastruktur sing kurang disediakake, headroom ora cukup kanggo lonjakan lalu lintas, konfigurasi auto-scaling sing ora nyukupi, ngasilake luwih akeh page miturut definisi, langsung nambah beban on-call. Lacaken pemanfaatan kapasitas infrastruktur lan korelasikna karo frekuensi page: layanan sing rutin mlaku cedhak watesan kapasitas lan ngasilake bagean ora proporsional saka page iku argumen langsung lan bisa diukur kanggo investasi kapasitas, dudu mung keluhan operasional samar.

### Gunakna metrik on-call kanggo menehi informasi marang keputusan staf lan rekrutmen, dudu evaluasi individu

Agregatna data beban on-call ing tingkat tim kanggo nggawe kasus kanggo headcount tambahan, piranti sing luwih apik kanggo nyuda page positif palsu, utawa investasi arsitektur kanggo nyuda frekuensi insiden sejati. Ngetutake pituduh konsisten buku iki kanggo metrik apa wae sing nyentuh individu langsung (topik 1.2, topik 3.4), ora tau nggunakake metrik tanggapan-page individu kanggo ngevaluasi kinerja insinyur spesifik; tujuane yaiku staf lan desain sistem sing lestari, dudu nyathet skor individu.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Ora ana pelacakan beban on-call resmi | Ora ana beban | Risiko burnout lan konsentrasi bus-factor tetep ora katon nganti muncul minangka attrition |
| Frekuensi page rata-rata tim mung | Prasaja diitung | Ndhelikake konsentrasi individu sing abot |
| Pelacakan distribusi page tingkat individu | Mbukak konsentrasi lan risiko burnout langsung | Mbutuhake ati-ati supaya mung digunakake kanthi agregat, ora tau kanggo evaluasi individu |
| Investasi kapasitas kanggo nyuda volume page ing sumber | Ngatasi sebab dhasar, nyuda beban kanthi lestari | Mbutuhake investasi infrastruktur ngarep |

Ketegangan utama yaiku **panampa versus investasi**. Gampang nganggep volume page dhuwur minangka biaya ora bisa dihindari saka ngoperasikake layanan sing andal lan njaluk insinyur on-call nyerepake, nanging panampa kuwi pungkasane regane organisasi liwat attrition lan kualitas tanggapan insiden sing mudhun saka penanggap sing kelelahan. Selesekna ketegangan kuwi kanthi nganggep beban on-call sing dhuwur minangka sinyal sing nuntut investasi sejati, perbaikan kapasitas, alerting sing luwih apik kanggo nyuda positif palsu, staf rotasi sing ditambah, tinimbang beban ora bisa dihindari sing mung ditahan tanpa wates.

## Pitakon kanggo dirembug karo tim

1. **Kepriye distribusi page sejati kita ing antarane individu ing rotasi, ora mung rata-rata tim?** Tarik data tingkat individu nyata; rata-rata tim sing katon wajar bisa ndhelikake siji utawa loro wong sing nyerep bagean ora proporsional banget.

2. **Apa kita tau ngukur biaya psikologis on-call kanthi kapisah saka kepuasan umum?** Yen durung, rembugen apa pitakon survei khusus lan singkat babagan pengalaman on-call bakal mbukak apa sing saiki kelewatan survei kepuasan umum kita (topik 3.2).

3. **Apa jadwal rotasi on-call nominal kita nggambarake kasunyatan, utawa kanthi efektif gumantung mung marang loro utawa telu wong amarga celah katrampilan utawa kasedhiyan?** Jujura babagan iki; jadwal sing nyebut wolu jeneng nanging kanthi efektif gumantung marang loro ora nyukupi watesan kelestarian sing wajar apa wae.

4. **Layanan endi saka kita sing ngasilake bagean ora proporsional saka page relatif marang headroom kapasitase, lan apa investasi infrastruktur tambahan bakal nyuda beban kuwi langsung?** Cek silang frekuensi page marang data pemanfaatan kapasitas kanthi eksplisit kanggo mbangun kasus iki karo bukti nyata.

5. **Apa data beban on-call tau digunakake, sanajan ora resmi, kanggo ngevaluasi kinerja individu tinimbang menehi informasi marang keputusan staf lan arsitektur?** Iki ngrisiko jebakan evaluasi-individu padha sing diperingatake topik 3.4 kanggo data aktivitas, ditrapake ing kene marang beban operasional.

6. **Regane pira kanggo kita yen ilang insinyur on-call sing paling kerep di-page amarga burnout utawa attrition, lan kepriye dibandhingake karo biaya nyeimbangake maneh rotasi utawa nandur modal ing perbaikan sebab dhasar saiki?** Perbandingan konkret iki asring nggawe kasus sing luwih kuwat kanggo investasi proaktif tinimbang ajakan abstrak marang kelestarian piyambak.

## Pandhangan miturut sektor

**Startup.** On-call asring ora resmi lan kakumpul ing pendiri utawa tim rekayasa awal cilik amarga kabutuhan. Risikone yaiku nganggep lumrah kacepetan sing ora lestari awal, sadurunge desain rotasi sing sengaja tau dipikirake, sing dadi luwih angel dibalekake yen wis dadi pangarep-arep standar kanggo karyawan anyar sing gabung mengko.

**Usaha cilik.** Jadwal rotasi prasaja lan eksplisit kanthi watesan kelestarian sing cetha (ora luwih saka sak minggu ing patang, umpamane) bisa dicapai sanajan tanpa piranti on-call khusus. Disiplin utama yaiku mung ndadekake rotasi lan keadilane katon lan eksplisit tinimbang ninggalake minangka pangaturan ora resmi lan ora dinyatakake.

**Perusahaan gedhe.** Konsentrasi distribusi page lan risiko burnout lan bus-factor sing gegandhengan skala ala ing kene, amarga luwih akeh layanan lan kerumitan umume tegese luwih akeh page potensial, lan konsentrasi keahlian nambah masalah. Investasia ing pelacakan beban tingkat individu (digunakake mung kanthi agregat kanggo keputusan staf), investasi kapasitas kanggo nyuda volume page ing sumber, lan penyeimbangan maneh rotasi sing sengaja.

**Pamarentah.** Infrastruktur publik kritis asring mbutuhake cakupan on-call sadina-natas kanthi akibat nyata yen tanggapan ditundha, sing munggahake loro-lorone pentinge staf sing lestari lan angele nggayuh ing sangisore kendala headcount sektor publik sing khas. Gunakna data beban on-call kanthi eksplisit lan langsung kanggo mbenerake panjaluk staf, mbingkai kapasitas on-call lestari minangka syarat keandalan langsung lan bisa diukur tinimbang preferensi staf diskresioner.

## Conto

**Perusahaan gedhe.** Perusahaan infrastruktur cloud nemokake, sawise pungkasane narik data page tingkat individu kanggo pisanan, yen rong insinyur senior saka rotasi on-call limalas wong wis pribadi nangani luwih saka 60% kabeh page ing taun sadurunge, loro-lorone amarga dheweke paling cepet ngrampungake insiden kompleks lan amarga anggota rotasi liyane wis sinau ngalah marang dheweke sacara ora resmi tinimbang nyoba resolusi dhewe. Loro insinyur nglaporake gejala burnout signifikan ing survei kesejahteraan perusahaan (topik 3.2) tanpa pimpinan sadurunge nyambungake sinyal survei kuwi karo data konsentrasi on-call sing spesifik lan bisa diukur. Upaya penyeimbangan maneh sing sengaja, kalebu pelatihan sing ditargetake kanggo mbangun kapercayan resolusi ing rotasi sing luwih amba lan watesan resmi babagan pira page berturut-turut sing bisa ditugasake marang individu apa wae, nyuda bagean loro insinyur dadi kurang saka 25% sajrone nem sasi, kanthi perbaikan sing cocog ing kesejahteraan sing dilaporake.

**Pamarentah.** Tim rekayasa on-call sawijining perusahaan banyu regional wis ngoperasikake kanthi rotasi nominal papat wong kanggo monitoring infrastruktur kritis, nanging data pemanfaatan kapasitas mbukak yen siji stasiun pompa tuwa spesifik, mlaku terus-terusan cedhak ceiling operasionale, ngasilake meh setengah kabeh page ing kabeh rotasi. Upgrade kapasitas kanggo stasiun pompa siji kuwi, dibiayai langsung nggunakake korelasi frekuensi-page-versus-kapasitas minangka bukti pendhukung konkret ing panjaluk anggaran, nyuda total volume page saindhenging organisasi kira-kira 40% sajrone taun sabanjure, nuduhake yen beban on-call wis umume masalah kapasitas sing nyamar tinimbang mung masalah staf utawa proses.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka ngatur beban on-call lan kapasitas kanthi sengaja yaiku attrition sing dihindari lan degradasi keandalan sing dihindari saka penanggap kelelahan sing nggawe keputusan luwih alon lan luwih gampang salah. Conto infrastruktur cloud ing ndhuwur nuduhake risiko nambah langsung: konsentrasi sing ora diatur nggawe paparan burnout lan bus-factor bebarengan sing diatasi upaya penyeimbangan maneh sing prasaja lan adhedhasar data kanthi biaya moderat dibandhingake risiko ilang salah siji insinyur senior amarga attrition.

Total biaya kepemilikan kalebu instrumentasi kanggo nglacak distribusi page tingkat individu (digunakake kanthi ati-ati, mung kanthi agregat) lan, ing ngendi dituduhake, investasi kapasitas sejati kanggo nyuda volume page ing sumber. Conto perusahaan banyu nuduhake yen investasi iki bisa mbayar dhewe langsung lan kanthi kaukur, amarga siji perbaikan kapasitas sing ditargetake kanthi apik nyuda beban operasional saindhenging organisasi kanthi substansial.

## Anti-pola lan jebakan

- **Nglacak mung cacah page rata-rata tingkat tim:** ndhelikake konsentrasi individu abot sing ndorong risiko burnout lan bus-factor.
- **Nganggep jadwal rotasi nominal nggambarake kasunyatan:** jadwal sing kanthi efektif gumantung marang loro utawa telu wong ora lestari ora preduli pira jeneng sing kadhaptar.
- **Nggunakake data tanggapan-page individu kanggo ngevaluasi kinerja:** mbaleni jebakan evaluasi-individu sing diperingatake buku iki sajrone, ditrapake ing kene marang beban operasional.
- **Nampa volume page dhuwur minangka biaya keandalan sing ora bisa dihindari tinimbang nyelidiki kapasitas minangka sebab dhasar:** kelewatan perbaikan langsung sing asring kasedhiya.
- **Ora tau nyambungake data beban on-call karo data survei kesejahteraan:** kelewatan kesempatan ngidentifikasi lan tumindak marang risiko burnout sing nambah sadurunge muncul minangka attrition.
- **Ora nggatekake biaya psikologis on-call kanthi nol page sejati:** nyuda cacah beban sejati rotasi.

## Model kematangan

- **Tingkat 1, Miwiti:** Beban on-call ora dilacak babar pisan, utawa dilacak mung minangka rata-rata saindhenging tim sing ndhelikake konsentrasi individu.
- **Tingkat 2, Ngembangake:** Sawetara data page tingkat individu ana, nanging ora disambungake karo data survei kesejahteraan utawa keputusan investasi kapasitas.
- **Tingkat 3, Standarisasi:** Distribusi page tingkat individu lan korelasi pemanfaatan-kapasitas dilacak kanthi konsisten, kanthi watesan kelestarian eksplisit babagan frekuensi rotasi.
- **Tingkat 4, Ngatur:** Data beban on-call digunakake kanthi aktif kanggo ndorong investasi kapasitas lan penyeimbangan maneh rotasi, disambungake kanthi eksplisit karo sinyal survei kesejahteraan.
- **Tingkat 5, Orkestrasi:** Organisasi bisa nuduhake perbaikan spesifik lan kaukur ing beban operasional lan kesejahteraan saka investasi kapasitas sing ditargetake lan desain ulang rotasi, lan staf on-call lestari iku input rutin lan dibenerake kanthi apik kanggo perencanaan headcount lan infrastruktur.

## Gagasan kanggo dirembug

1. Kaya apa distribusi page tingkat individu sejati kita saiki?
2. Apa jadwal rotasi nominal kita nggambarake sapa sing sejatine ngrampungake umume insiden?
3. Investasi kapasitas siji endi sing bakal paling nyuda volume page kita saiki?
4. Apa kita tau nyambungake data beban on-call karo sinyal survei kesejahteraan?
5. Regane pira kanggo kita yen ilang insinyur kita sing paling kerep di-page amarga burnout?

## Poin utama

- Beban on-call iku **sumber daya sing bisa diukur lan diatur**; lacaken distribusi tingkat individu, ora mung rata-rata saindhenging tim sing bisa ndhelikake konsentrasi abot.
- On-call nggawa **biaya psikologis sanajan ora ana page sejati**; ukur iki kanthi kapisah saka kepuasan umum.
- **Perencanaan kapasitas lan beban on-call nyambung langsung**; infrastruktur sing kurang disediakake ngasilake luwih akeh page lan luwih akeh beban.
- Gunakna data on-call kanggo **keputusan staf lan kapasitas**, ora tau kanggo evaluasi kinerja individu.
- Sistem on-call sing lestari **nglindhungi keandalan dhewe**, amarga penanggap sing kelelahan nggawe keputusan sing luwih alon lan luwih gampang salah.

## Referensi lan bacaan luwih lengkap

- *Site Reliability Engineering: How Google Runs Production Systems*, dening Betsy Beyer, Chris Jones, Jennifer Petoff, lan Niall Richard Murphy, eds. (praktik on-call lan beban operasional lestari).
- *The Site Reliability Workbook*, dening Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara, lan Stephen Thorne, eds. (pituduh praktis desain rotasi on-call).
- *The Burnout Challenge: Managing People to Avoid Burnout and Improve Wellbeing*, dening Christina Maslach lan Michael P. Leiter (sebab organisasi lan intervensi kanggo burnout, ditrapake kanggo stres on-call).
- *Seeking SRE: Conversations About Running Production Systems at Scale*, disunting dening David N. Blank-Edelman (perspektif praktisi babagan praktik operasi lestari).

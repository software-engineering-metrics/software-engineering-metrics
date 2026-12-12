# 2.10 Kerangka metrik DORA

## Ringkesan lan motivasi

**[Metrik DORA](https://dora.dev/guides/dora-metrics/)** asale saka program riset [DevOps](https://en.wikipedia.org/wiki/DevOps) Research and Assessment, upaya riset pirang-pirang taun, sing banjur diterbitake minangka buku *Accelerate* dening Nicole Forsgren, Jez Humble, lan Gene Kim, sing nyurvei puluhan ewu profesional rekayasa kanggo nemokake praktik pangiriman endi sing gegandhengan karo kinerja organisasi. Asile papat metrik, dipasangake loro-loro: frekuensi deployment lan lead time kanggo owah-owahan ngukur kacepetan; change failure rate lan wektu pemulihan deployment gagal, asring disingkat mean time to recovery (MTTR), ngukur stabilitas. Temuan riset sing ndadekake kerangka iki penting yaiku yen pelaku elit cepet lan stabil bebarengan, mbalikake anggepan yen kacepetan lan keamanan saling nukar, lan temuan kuwi isih dadi conto kerja paling cetha sing duwe buku iki babagan prinsip pasangan pager pengaman topik 1.2: metrik kacepetan sing dikarepake, dipasangake karo pager pengaman stabilitas, iku sing sejatine ditindakake organisasi sing kinerjane paling apik.

Buku iki mbahas DORA pungkasan ing bagian iki, kanthi sengaja, tinimbang minangka kerangka pangatur bagian. Panggonan kuwi dudu nolak riset, sing isih tenan ketat lan pantes dienggo. Iku nggambarake watesan spesifik lan nyata: DORA ngukur sepira cepet lan sepira aman saluran obah, nanging meneng babagan apa sing obah liwat saluran. Tim bisa nuduhake angka DORA sing apik banget dene output sejatine meneng-meneng geser menyang rework cacat utawa ngelaparake utang teknis lan karya keamanan saka kapasitas, pola sing Flow Framework topik 2.1 nganti 2.4 dibangun khusus kanggo mbukak lan DORA ora bisa ndeleng. Gunakna DORA kaya sing disajikake topik iki: ukuran referensi sing wis divalidasi apik lan luwih sempit saka mekanika saluran, dudu gambaran lengkap kesehatan pangiriman.

Kanggo tim gedhe, nilai sing isih ana lan sejati saka DORA yaiku bisa dibandhingake. Metrik sing diitung kanthi konsisten saka data saluran lan insiden ngidini organisasi mbandhingake kapabilitas pangiriman ing akeh tim sing makarya ing domain beda tanpa masalah apel-karo-jeruk sing ngrusak umume perbandingan antar tim. Organisasi enterprise isih nggunakake kanggo prioritas investasi platform; organisasi pamarentah isih nggunakake kanggo nuduhake, nganggo bukti, yen program modernisasi kanthi kaukur nambah mekanika pangiriman. Anggepen kuwi tugas DORA sing bener lan winates, lan gunakna topik Flow Framework sadurunge ing bagian iki kanggo pitakon sing luwih amba apa barang sing bener sejatine dikirim.

## Prinsip utama

- **DORA ngukur saluran, dudu nilai sing mili ing njerone.** Topik 2.1 nyebutake celah iki langsung; gunakna flow distribution (topik 2.3) kanggo ndeleng apa sing ora bisa dideleng DORA.
- **Kacepetan lan stabilitas diukur bebarengan, ora tau kapisah.** Dashboard sing dilandasi DORA tanpa loro separo ora tenan nggunakake kerangka.
- **Konsistensi definisi luwih penting tinimbang angka mentah.** Tim sing pindhah saka performa "medium" menyang "high" ing metrik sing ditetepake kanthi konsisten iku sinyal nyata; mbandhingake rong tim sing diitung beda ora.
- **DORA ngukur sistem, dudu individu.** Nerapake metrik iki marang insinyur individu ngrusak dhasar statistik kerangka lan ngundang persis pangakalan sing diperingatake topik 1.2.
- **Kabeh papat metrik iku proksi, dudu tujuan.** Gegandhengan karo kinerja organisasi; ngoyak angkane dhewe, kepisah saka perbaikan pangiriman sejati, ngalahake tujuan kerangka.

## Rekomendasi

### Instrumentasikna frekuensi deployment saka saluran, ngitung mung rilis produksi

**Frekuensi deployment** ngukur sepira kerep tim kasil ngrilis menyang produksi. Itungen mung deployment produksi sing sukses, diinstrumentasi kanthi otomatis saka data saluran CI/CD, ora tau dilaporake dhewe. Waspadai khusus pangakalan substitusi, mecah siji owah-owahan bermakna dadi pirang-pirang deploy sepele mung kanggo nggelembungake cacah, kanthi nglacak ukuran deploy bareng frekuensi: rata-rata ukuran sing nyusut ing sisih cacah sing mundhak iku tandha paling cetha yen iki kedadeyan.

### Instrumentasikna lead time kanggo owah-owahan saka commit pisanan nganti produksi

**Lead time kanggo owah-owahan** ngukur wektu saka commit pisanan owah-owahan kode nganti deployment sing sukses ing produksi. Laporna median lan persentil dhuwur, ora mung rata-rata, ngetutake pituduh topik 1.6 babagan data adhedhasar wektu sing miring, lan waspadai drift definisi ing salah siji ujung, sing ngluhurake angka tanpa perbaikan sejati.

### Tetepna change failure rate kanthi tinulis sadurunge mbandhingake antar tim

**Change failure rate** ngukur persentase deployment sing nyebabake kegagalan sing butuh remediasi, rollback, hotfix, utawa insiden. Iki sing paling angel ditetepake kanthi konsisten saka papat, amarga "kegagalan" ora jelas obyektif dhewe. Sepakatana definisi tinulis sadurunge mbandhingake tim; tanpa kuwi, perbandingan sing katon adil bisa nyasarake banget. Waspadai perbaikan sing cepet banget tanpa owah-owahan proses ing mburine, tandha paling cetha pangakalan definisi tinimbang kemajuan sejati.

### Ukuren wektu pemulihan saka deteksi, dudu saka acara deploy

**Wektu pemulihan deployment gagal** ngukur sepira suwe butuh kanggo mulihake layanan sawise deployment nyebabake kegagalan. Wiwiti jam ing deteksi, dudu ing acara deploy dhewe, supaya angka nggambarake tundha pemulihan sejati tinimbang celah monitoring. Investasia ing kemampuan rollback otomatis khusus, tuas paling umum kanggo nambah metrik iki kanthi tenan tinimbang kanthi ngumumake insiden rampung sadurunge wektune.

### Gunakna metrik alur, dudu DORA, kanggo ndiagnosis kenapa angka obah

Nalika metrik DORA geser, papat angka piyambak arang nerangake kenapa. Gunakna urai cycle time (topik 2.6), flow load (topik 2.4), lan flow distribution (topik 2.3) minangka lapisan diagnostik ing ngisor angka ringkesan DORA, lan aja nggunakake metrik DORA ing review kinerja individu, penyalahgunaan paling ngrusak sing kena kerangka iki.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Kerangka DORA lengkap, kabeh papat metrik dipasangake | Divalidasi riset, tahan pangakalan liwat pasangan, ngidini perbandingan antar tim sing adil | Meneng babagan jinis nilai sing dikirim; butuh Flow Framework bareng kanggo gambaran kuwi |
| DORA minangka siji-sijine set metrik pangatur bagian iki | Prasaja, wis dikenal umume pimpinan rekayasa | Kelewatan pitakon campuran nilai babar pisan, alesan buku iki ngurangi prioritas ing kene |
| DORA plus Flow Framework bebarengan | Mekanika saluran lan campuran nilai loro-lorone katon | Mbutuhake njaga rong kosakata metrik tinimbang siji |
| DORA ditrapake ing tingkat individu | Krasa bisa ditindakake langsung kanggo sawetara manajer | Ngrusak validitas statistik kerangka; kena kuat hukum Goodhart |

Ketegangan utama yaiku **ketatan mekanis versus keterbacaan bisnis**. Papat metrik DORA ditetepake kanthi persis lan divalidasi riset, sing ndadekake apik banget kanggo mbandhingake kinerja saluran ing antarane tim, nanging presisi sing padha kuwi winates marang saluran dhewe lan ora ngandhani apa-apa babagan apa karya sing bener mili liwat. Selesekna ketegangan kuwi kanthi njaga DORA minangka lapisan referensi kanggo kesehatan saluran, panggonan topik 2.10 sing bener ing struktur buku iki, nalika nggunakake topik Flow Framework sadurunge ing bagian iki kanggo pitakon campuran nilai sing madhep bisnis, tinimbang nyoba nggawe DORA njawab pitakon sing ora tau dirancang kanggo njawab.

## Pitakon kanggo dirembug karo tim

1. **Apa kita nginstrumentasi kabeh papat metrik DORA saka saluran, utawa sawetara kuwi prakiraan sing dilaporake dhewe?** Kerangka sing dibangun ing pangukuran obyektif lan divalidasi riset ilang akeh nilaine nalika angka dadi tebakan. Auditen sumber data saben metrik sejatine (topik 1.5).

2. **Apa kabeh tim sing kita bandhingake nganggo metrik DORA nuduhake definisi padha babagan deployment, owah-owahan, lan kegagalan?** Perbandingan antarane tim sing nggunakake definisi beda dudu perbandingan sejati, lan bisa ngasilake pangadilan sing ora adil babagan kinerja relatif.

3. **Apa ana wong ing organisasi kita sing nggunakake metrik DORA ing review kinerja individu, resmi utawa ora resmi?** Iki penyalahgunaan kerangka paling ngrusak lan asring kedadeyan meneng-meneng. Takon langsung lan siap marang jawaban sing ora kepenak nanging perlu.

4. **Apa angka DORA kita bisa apik banget dene flow distribution kita (topik 2.3) meneng-meneng geser menyang rework utawa adoh saka fitur?** Iki persis celah sing ora bisa dideleng DORA piyambak. Tarik loro set angka bebarengan lan priksa apa nyritakake crita sing konsisten.

5. **Nalika siji metrik DORA kita obah, apa kita duwe diagnostik metrik alur kanggo nerangake kenapa?** Angka DORA piyambak ngandhani yen ana sing owah, dudu apa. Priksa apa tim sampeyan bisa njawab "kenapa lead time mundhak sasi iki" nganggo data, utawa mung spekulasi.

6. **Kepriye papat angka DORA kita bakal owah yen kita kanthi sengaja nyoba ngakali saben siji, lan apa kita bakal weruh?** Telusuri frekuensi deployment, lead time, change failure rate, lan wektu pemulihan siji-siji, penerapan praktis disiplin inti topik 1.2 ing kerangka spesifik iki.

## Pandhangan miturut sektor

**Startup.** Metrik kacepetan DORA biasane teka kanthi alami kanggo tim cilik sing wis kerep deploy; disiplin sing luwih angel yaiku nginstrumentasi change failure rate lan wektu pemulihan kanthi jujur tinimbang nganggep stabilitas amarga durung ana sing rusak parah. Masangake DORA karo pamisah flow-item ora resmi sanajan (topik 2.2) awal nyegah mbangun rasa kesehatan pangiriman palsu mubeng kacepetan saluran piyambak.

**Usaha cilik.** Umume platform CI/CD lan version control modern ngekspor data frekuensi deployment lan lead time kanthi persiapan minimal; nyambungake deploy menyang insiden kanggo change failure rate biasane butuh upaya manual luwih akeh. Wiwiti karo rong metrik kacepetan lan tambahna pelacakan stabilitas sanalika log insiden ora resmi ana kanggo disambungake.

**Perusahaan gedhe.** Nilai paling gedhe DORA sing isih ana ing skala iki yaiku perbandingan antar tim sing adil lan konsisten kanggo keputusan investasi platform. Standarisasikna definisi saindhenging organisasi (topik 1.4), otomatisasikna instrumentasi kanthi pusat, lan pasangna saben laporan DORA karo tampilan flow distribution supaya pimpinan ndeleng kacepetan saluran lan campuran nilai bebarengan, dudu siji tanpa liyane.

**Pamarentah.** Metrik DORA isih menehi program modernisasi cara sing bisa dipertahanake lan didhukung riset kanggo nuduhake perbaikan mekanika pangiriman marang badan pengawas. Laporna kabeh papat metrik bebarengan, aja milih separo sing nyenengake, lan pasangna karo flow distribution supaya laporan uga njawab pitakon sing luwih angel lan luwih penting babagan apa sing sejatine dikirim saluran sing luwih cepet.

## Conto

**Perusahaan gedhe.** Program modernisasi platform sawijining perusahaan telekomunikasi gedhe nginstrumentasi kabeh papat metrik DORA kanthi konsisten ing patang puluh tim produk lan nuduhake gerakan sejati saka pita performa kurang menyang performa dhuwur sajrone wolulas sasi, frekuensi deployment munggah kira-kira sepuluh kali, lead time mudhun saka minggu dadi dina, change failure rate tetep rata. Anggota dewan, nalika mriksa presentasi, takon pitakon sing ora bisa dijawab angka DORA piyambak: pira saka pangiriman sing luwih cepet kuwi nilai pelanggan anyar versus rework. Organisasi rekayasa ora duwe jawaban nganti ngadopsi klasifikasi flow-item ing kuartal sabanjure, sing nuduhake karya fitur sejatine wis mudhun minangka bagean saka total output sanajan angka kacepetan DORA nambah, temuan sing ngowahi prioritas program taun ngarep.

**Pamarentah.** Kantor modernisasi TI sawijining pamarentah negara bagian ngadopsi metrik DORA minangka syarat kontrak kanggo mbandhingake kapabilitas pangiriman pirang-pirang tim vendor saingan, panggunaan efektif saka kemampuan bandhing kerangka. Frekuensi deployment dhuwur siji vendor kababar, sawise change failure rate dijaluk bareng, gegandhengan karo laju gagal meh telung kali luwih dhuwur tinimbang sing liyane, informasi sing langsung dadi dhasar keputusan perpanjangan kontrak kantor. Kantor banjur nambah syarat flow-distribution ing kontrak sing padha sawise nemokake yen vendor kanthi angka DORA paling apik uga sing nggunakake bagean kapasitas paling cilik kanggo karya remediasi keamanan sing dijaluk kontrak kanthi khusus.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka ngadopsi DORA kanthi apik, ing ruang lingkup sing bener, yaiku jawaban adhedhasar bukti lan bisa dipertahanake kanggo "apa saluran pangiriman kita saya cepet lan saya aman," sing tetep dadi salah siji pitakon rekayasa sing luwih bisa ditangani kanggo dijawab kanthi yakin. Jawaban kuwi mbenerake investasi platform lan piranti nganggo angka nyata, lan ngidini pimpinan mbandhingake investasi saingan kanthi dhasar sing adil lan konsisten, kaya biasane.

Total biaya kepemilikan yaiku karya integrasi sing nyambungake acara deploy menyang cathetan insiden kanggo change failure rate lan wektu pemulihan, ora sepele ing lanskap piranti sing gedhe lan heterogen. Biaya tambahan masangake DORA karo topik Flow Framework sadurunge ing bagian iki relatif cilik, amarga klasifikasi flow-item iku konvensi pelaporan sing dilapisi ing karya sing ana, dudu sistem pangukuran paralel, lan bali modale, nyekel persis titik buta campuran-nilai sing digambarake conto telekomunikasi ing ndhuwur, sepadan banget karo investasi tambahan sing moderat iki.

## Anti-pola lan jebakan

- **Nganggep DORA minangka gambaran lengkap kesehatan pangiriman:** vektor pangakalan sing dirancang dilawan panggonan topik iki. Organisasi bisa nyajikake angka DORA sing tenan apik banget, deployment sing cepet, kerep, lan stabil, dene nilai sing sejatine dikirim meneng-meneng geser menyang rework utawa adoh saka fitur, lan papat metrik DORA piyambak ora bakal tau mbukak pergeseran kuwi amarga ora tau dirancang kanggo ngukur. Pager pengamane yaiku masangake saben laporan DORA karo flow distribution (topik 2.3), supaya saluran cepet lan stabil sing ngirim campuran karya sing salah katon, ora salah dianggep kesehatan pangiriman sejati.
- **Nglaporake mung separo kacepetan DORA:** ngalahake temuan inti kerangka yen kacepetan lan stabilitas obah bareng ing pelaku dhuwur.
- **Nggunakake metrik DORA ing review kinerja individu:** ngrusak validitas statistik kerangka lan ngundang pangakalan kuwat.
- **Mbandhingake tim kanthi definisi sing ora konsisten:** ngasilake perbandingan sing katon adil nanging ora.
- **Angka DORA sing dilaporake dhewe tinimbang sing diinstrumentasi saluran:** ngenalake persis bias sing dirancang dihapus kerangka.
- **Nganggep DORA minangka diagnostik tinimbang ringkesan:** ninggalake tim ora bisa nerangake kenapa angka obah tanpa lapisan metrik alur ing ngisore.

## Model kematangan

- **Tingkat 1, Miwiti:** Metrik DORA, yen dilacak babar pisan, dilaporake dhewe, ditetepake ora konsisten, lan ora tau dipasangake karo data alur.
- **Tingkat 2, Ngembangake:** Sawetara tim nginstrumentasi DORA saka saluran, nanging definisi beda-beda lan ora ana pasangan flow-distribution kanggo dicek.
- **Tingkat 3, Standarisasi:** Kabeh papat metrik DORA diinstrumentasi kanthi konsisten saka data saluran lan insiden, kanthi definisi bareng, lan rutin ditampilake bareng flow distribution.
- **Tingkat 4, Ngatur:** DORA lan metrik alur ditinjau bebarengan minangka pasangan standar ing saben tingkat organisasi, lan DORA ora tau dienggo kanggo evaluasi individu.
- **Tingkat 5, Orkestrasi:** Organisasi bisa nuduhake kasus tartamtu nalika flow distribution nyekel masalah campuran-nilai sing ditutupi angka DORA sing apik banget piyambak, lan nggunakake loro kerangka kanthi sengaja kanggo pitakon beda sing dijawab saben.

## Gagasan kanggo dirembug

1. Ing ngendi papat metrik DORA kita saiki nempatake kita ing spektrum tingkat kinerja, kanthi jujur?
2. Apa angka DORA kita bisa katon apik banget dene flow distribution kita meneng-meneng geser? Apa kita tau mriksa?
3. Apa tau ana wong nggunakake angka DORA kanggo ngadili individu, sanajan ora resmi?
4. Yen pesaing nerbitake angka DORA-ne, apa angka kita bakal dibandhingake apik, lan apa perbandingan kuwi bakal sejatine ngandhani sapa sing ngirim nilai nyata luwih akeh?

## Poin utama

- Papat metrik DORA, **frekuensi deployment, lead time, change failure rate, lan wektu pemulihan**, masangake kacepetan karo stabilitas kanthi desain lan tetep divalidasi riset kanthi tenan.
- Buku iki nempatake DORA **pungkasan ing bagian iki** amarga ngukur saluran, dudu nilai sing mili ing njerone; pasangna karo flow distribution (topik 2.3) kanggo gambaran sing luwih lengkap.
- Vektor pangakalan utama topik iki yaiku **salah nganggep angka DORA sing apik banget minangka kesehatan pangiriman sing lengkap**; pager pengamane yaiku tansah nglaporake DORA bareng flow distribution.
- **Aja nggunakake metrik DORA ing review kinerja individu**; validitas kerangka gumantung marang pangukuran tingkat sistem, dudu individu.
- Gunakna **metrik alur minangka lapisan diagnostik** ing ngisor angka ringkesan DORA nalika salah sijine obah.

## Referensi lan bacaan luwih lengkap

- Forsgren, Nicole, Jez Humble, lan Gene Kim. *Accelerate: The Science of Lean Software and DevOps*. IT Revolution Press, 2018.
- Google Cloud. DevOps Research and Assessment programme. [dora.dev](https://dora.dev/).
- Kim, Gene, Kevin Behr, lan George Spafford. *The Phoenix Project*. IT Revolution Press, 2013.
- Kim, Gene, Jez Humble, Patrick Debois, lan John Willis. *The DevOps Handbook*. IT Revolution Press, 2016.
- Kersten, Mik. *Project to Product: How to Survive and Thrive in the Age of Digital Disruption with the Flow Framework*. IT Revolution Press, 2018.

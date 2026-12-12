# 2.9 Metrik pull request lan code review

## Ringkesan lan motivasi

[Code review](https://en.wikipedia.org/wiki/Code_review) biasane dadi panyumbang wektu antre paling gedhe ing njero rincian cycle-time saka topik 2.6, lan uga tahap sing paling langsung ana ing kontrol tim dhewe kanggo didandani, beda karo bottleneck platform bareng utawa dependensi eksternal. Topik iki nutupi metrik spesifik sing manggon ing njero tahap review: time to first review, ukuran pull request, cacah iterasi review, lan distribusi beban reviewer, lan kepriye nggunakake kanggo nambah kacepetan review tanpa ngorbanake kauntungan kualitas sing sejatine diarepake saka review.

Risiko sing paling diwaspadai topik iki yaiku sing durung dibahas langsung ing buku iki: ngoptimalake kacepetan review bisa meneng-meneng ngrusak kualitas review yen dilakoni sembrono. Tim sing nyuda separo time-to-first-review kanthi nyetujoni kabeh nganggo stempel karet wis nambah metrik nalika ngrusak nilai sejati praktik kuwi. Saben rekomendasi ing topik iki ditulis kanthi nggatekake kompromi kuwi, amarga metrik pull request iku antarane sing paling gampang diakali ing buku iki kanthi cara sing katon apik ing dashboard nalika ndadekake basis kode ing ngisor kanthi kaukur saya ala.

Kanggo tim gedhe, metrik review mbukak masalah penyeimbangan beban sing ora katon: sawetara insinyur senior nyerep bagean beban review sing ora proporsional, tim utawa area basis kode tartamtu ing ngendi review konsisten macet, utawa pola pull request sing gedhe banget sing ndadekake review teliti meh ora mungkin ora preduli sepira tekun reviewer. Pola-pola iki nambah luwih akeh ing skala tinimbang ing tim cilik, ing ngendi saben wong bisa ndeleng ora imbang langsung tanpa butuh metrik kanggo mbukak.

## Prinsip utama

- **Time to first review biasane tuas paling gedhe, dudu ketelitian review dhewe.** Umume tundha teka saka pull request nunggu dideleng, dudu saka rembugan review sing suwe sawise diwiwiti.
- **Pull request sing luwih cilik ditinjau luwih cepet lan luwih teliti, ora mung luwih cepet.** Ukuran iku titik daya ungkit kanggo kacepetan lan kualitas bebarengan.
- **Kacepetan review lan kualitas review ora otomatis tegang, nanging bisa ditukar kanthi sembrono.** Jagaen saka tukaran kuwi kanthi eksplisit.
- **Ora imbang beban reviewer iku umum lan biasane ora katon tanpa metrik.** Sawetara wong asring nyerep bagean sing ora proporsional.
- **Metrik iki kena risiko pangakalan stempel karet.** Persetujuan cepet tanpa pengawasan nyata ngalahake kabeh tujuan review.

## Rekomendasi

### Lacaken time to first review minangka metrik kacepetan utama

Ukuren interval saka pull request dibukak nganti komentar substantif pisanan utawa persetujuan reviewer, diinstrumentasi kanthi otomatis saka platform version controlmu. Iki biasane panyumbang wektu antre dominan ing njero tahap review (topik 2.5, topik 2.6), lan nambah, liwat norma penugasan review sing luwih cetha, praktik notifikasi, utawa blok wektu review khusus, biasane ngasilake perbaikan tunggal paling gedhe kanggo cycle time sakabehe sing kasedhiya kanggo tim.

### Lacaken ukuran pull request lan aktif ndorong owah-owahan sing luwih cilik

Ukuren baris sing diowahi utawa file sing disentuh saben pull request, lan anggepen ukuran median sing gedhe terus-terusan minangka sinyal sing pantes ditangani langsung. Pull request sing luwih cilik ditinjau luwih cepet, ditinjau luwih teliti (reviewer bisa sejatine nyekel kabeh owah-owahan ing sirahe), lan luwih gampang dibalekake yen ana sing salah, nyambung langsung bali menyang prinsip ukuran batch ing mburine frekuensi deployment ing topik 2.10. Dorong mecah owah-owahan gedhe dadi urutan pull request sing luwih cilik lan bisa ditinjau mandiri ing ngendi wae karya ngidini.

### Pantau distribusi beban reviewer kanthi eksplisit

Lacaken cacah review sing rampung saben wong sajrone jendela bergulir, lan nonton khusus yen sawetara wong nyerep bagean sing ora proporsional. Pola iki umum, asring tiba ing insinyur paling senior utawa paling dipercaya, lan nggawe bottleneck (kasedhiyane wong-wong kuwi mbatesi throughput review kabeh tim) lan risiko burnout (topik 3.2 mbahas metrik kesejahteraan luwih jero). Rotasenana tanggung jawab review kanthi sengaja tinimbang dibiyarake numpuk dhewe ing sekitar sapa wae sing paling cepet nanggapi.

### Jagaen saka risiko pangakalan stempel karet kanthi eksplisit

Pasangna time-to-first-review karo sinyal kualitas: laju cacat utawa insiden sing dilacak bali menyang owah-owahan sing disetujoni tanpa komentar review babar pisan, utawa laju perbaikan sawise merge sing dibutuhake kanggo kode sing bubar ditinjau. Tim sing nambah kacepetan review kanthi nyetujoni tanpa pengawasan nyata bakal weruh pager pengaman iki mudhun, persis prinsip pasangan saka topik 1.2 sing ditrapake ing kulawarga metrik spesifik iki. Aja ngoyak kacepetan review tanpa metrik lawan iki katon.

### Gunakna cacah iterasi review kanggo nemokake gesekan, dudu kanggo ngadili individu

Cacah babak review sing dilewati pull request sadurunge merge bisa menehi sinyal gesekan nyata, syarat sing ora cetha, ora setuju babagan pendekatan, pangarepan gaya sing ora konsisten, sing pantes diselidiki ing tingkat proses. Aja nggunakake angka iki kanggo ngadili penulis utawa reviewer individu langsung; cacah iterasi sing dhuwur luwih kerep dadi sinyal sistem utawa komunikasi tinimbang pribadi, lan nganggep minangka kartu skor individu ngrisiko persis drift evaluatif sing diperingatake topik 1.1.

## Kompromi: kaluwihan lan kekurangan

| Pendekatan | Kaluwihan | Kekurangan |
| --- | --- | --- |
| Ngoptimalake murni kanggo time to first review | Sinyal cepet lan cetha, gampang diinstrumentasi | Bisa nyengkuyung review superfisial lan stempel karet yen ora dijaga |
| Ngoptimalake murni kanggo nyuda ukuran pull request | Nambah kacepetan lan ketelitian bebarengan | Ora kabeh karya bisa dipecah resik dadi tambahan cilik |
| Muter beban review kanthi rata | Nyuda risiko bottleneck lan burnout | Bisa nglambatake review kode khusus sing angel ditinjau lan butuh keahlian tartamtu |
| Konsentrasi review ing insinyur senior | Keahlian domain jero ditrapake kanthi konsisten | Nggawe bottleneck lan risiko burnout saka wektu menyang wektu |

Ketegangan utama yaiku **kacepetan versus ambane pengawasan**. Saben teknik ing topik iki kanggo nyepetake review, tanggapan pisanan sing luwih cepet, pull request luwih cilik, beban reviewer sing luwih disebar, nggawa sawetara risiko ngorbanake pengawasan nyata yen dikejar tanpa pager pengaman kualitas sing disaranake topik iki. Selesekna ketegangan kuwi kanthi masangake saben metrik kacepetan karo sinyal kualitas, dilacak ing periode sing padha, supaya tim bisa mbedakake perbaikan proses sejati saka standar review sing meneng-meneng ngrusak.

## Pitakon kanggo dirembug karo tim

1. **Pira time to first review kita sejatine, lan pira cycle time sakabehe sing dienggo tahap review?** Tarik angka nyata tinimbang ngandelake kesan; wektu antre review asring luwih gedhe tinimbang sing dianggep tim, persis amarga gampang nyepelekake wektu nunggu tinimbang kerja aktif.

2. **Pira ukuran median pull request kita, lan pira tundha review kita bakal nyusut yen ukuran kuwi mudhun?** Pull request gedhe luwih alon ditinjau lan luwih kemungkinan nampa review superfisial mung amarga reviewer ora bisa nyekel kabeh ing sirahe bebarengan. Delengen distribusi ukuran sejatimu, ora mung median.

3. **Apa beban review kakumpul ing sawetara wong, lan apa sing bakal kedadeyan marang throughput review kita yen salah siji ora ana rong minggu?** Pitakon iki mbukak risiko bottleneck lan risiko burnout bebarengan. Tarik data beban reviewer nyata tinimbang ngandelake kesan.

4. **Apa kita tau nambah metrik kacepetan review kanthi cara sing, yen dipikir maneh, nyuda pengawasan nyata?** Jujura ing kene; iki persis risiko stempel karet sing dijenengake topik iki, lan gampang kepleset tanpa keputusan sengaja.

5. **Apa sing biasane disinyalake cacah iterasi review dhuwur ing tim kita: ora setuju sejati, syarat sing ora cetha, utawa pangarepan gaya sing ora konsisten?** Delengen conto pull request kanthi cacah iterasi sing ora biasa dhuwur lan diagnosis pola sejatine, tinimbang nganggep nuduhake ala marang penulis utawa reviewer.

6. **Apa kita duwe pager pengaman kualitas sing dipasangake karo metrik kacepetan review kita, utawa nglacak kacepetan piyambak?** Yen jawaban jujure yaiku ora ana pager pengaman kuwi, iku celah sing pantes ditutup sadurunge ndorong kacepetan review luwih adoh, miturut prinsip pasangan topik 1.2.

## Pandhangan miturut sektor

**Startup.** Review asring cepet kanthi standar karo tim cilik, kadhang meh kecepetan, review siji-penyetuju kanthi pengawasan minimal amarga saben wong percaya saben wong. Risiko sing diwaspadai nalika tim tuwuh yaiku kualitas review ora skala bareng ukuran tim, amarga kapercayan ora resmi sing bisa kanggo lima insinyur ora otomatis bisa kanggo seket.

**Usaha cilik.** Umume platform version-control nglaporake statistik time-to-merge lan cacah review langsung saka kothak; gunakna iki tinimbang mbangun instrumentasi khusus. Disiplin utama sing pantes diadopsi mung eling yen beban review wis meneng-meneng kakumpul ing siji utawa rong wong nalika tim tuwuh.

**Perusahaan gedhe.** Ora imbang beban reviewer lan bottleneck pengetahuan khusus utamane umum ing kene, ing ngendi keahlian domain jero ing sistem kritis bisa nglumpukake tanggung jawab review ing klompok cilik ora preduli ukuran tim. Investasia ing nuduhake pengetahuan lan rotasi review sing disengaja kanggo nyebar keahlian, nyuda bottleneck lan risiko bus-factor saka keahlian sing manggon ing kakehan sithik wong.

**Pamarentah.** Proses review ing kene asring nggawa bobot kepatuhan bareng tujuan kualitas, sing bisa ndadekake pull request luwih gedhe lan review luwih alon kanthi desain. Yen syarat kepatuhan sejati nuntut review teliti, fokusna upaya perbaikan marang nyuda wektu antre (penugasan review sing luwih cepet, triase sing luwih cetha) tinimbang ngorbanake ambane review sejatine, lan dokumentasikna kompromi kanthi eksplisit yen pengawasan kudu tetep abot amarga alasan regulasi.

## Conto

**Perusahaan gedhe.** Organisasi rekayasa sawijining perusahaan keamanan siber nemokake yen sawetara insinyur utama ngrampungake luwih saka 40% kabeh code review ing organisasi rong atus wong, ora imbang sing ora ana sing ngukur langsung nganti data beban reviewer ditarik. Konsentrasi iki loro-lorone bottleneck, amarga kasedhiyane insinyur kuwi mbatesi throughput review kanggo kabeh organisasi, lan risiko burnout sing ditandhani kapisah dening survei keterlibatan (topik 3.2). Organisasi ngenalake program rotasi review sing terstruktur dipasangake karo sesi nuduhake pengetahuan sing ditargetake, lan sajrone rong kuartal beban review wis nyebar menyang klompok sing luwih amba, kanthi time to first review nambah minangka efek samping langsung saka bottleneck sing suda.

**Pamarentah.** Tim rekayasa sawijining otoritas pajak, ing sangisore tekanan kanggo nambah kacepetan pangiriman, netepake target kanggo nyuda separo time to first review. Sajrone siji kuartal, target kecekel, nanging audit kualitas sabanjure nemokake kenaikan tajem ing pull request perbaikan cacat sawise merge, kakumpul ing owah-owahan sing disetujoni nganggo siji komentar singkat. Perbaikan tim masangake target kacepetan karo pager pengaman kualitas eksplisit, laju perbaikan sawise merge sing dibutuhake sajrone rong minggu saka review, lan nglatih maneh tim babagan apa sing sejatine dibutuhake review substantif, mulihake pengawasan sejati nalika njaga umume peningkatan kacepetan sing teka saka penugasan review sing luwih apik lan ukuran pull request sing luwih cilik.

## Dasar bisnis: motivasi, ROI, lan TCO

Bali modal saka metrik review sing diatur kanthi apik yaiku pangiriman luwih cepet tanpa ngorbanake kualitas, kombinasi sing arang: umume perbaikan pangiriman nukar kacepetan karo risiko ing endi wae, nanging perbaikan tahap review, pull request luwih cilik, distribusi beban sing luwih apik, tanggapan pisanan luwih cepet, sejatine nambah loro-lorone bebarengan yen dikejar karo pager pengaman kualitas sing disaranake topik iki. Conto keamanan siber ing ndhuwur iku khas: mbenerake bottleneck nambah kacepetan dene kualitas review ing ngisor, yen ana, apik nalika keahlian nyebar luwih amba.

Total biaya kepemilikan kurang: umume metrik iki teka langsung saka data platform version-control sing wis ana kanthi instrumentasi tambahan minimal, lan owah-owahan proses sing ditudingake, rotasi review, nyengkuyung pull request luwih cilik, biayane umume disiplin tinimbang investasi piranti.

## Anti-pola lan jebakan

- **Ngoptimalake time to first review tanpa pager pengaman kualitas sing dipasangake:** ngundang persetujuan stempel karet sing ngalahake tujuan review.
- **Ora nggatekake konsentrasi beban reviewer:** nggawe bottleneck lan risiko burnout sing tetep ora katon nganti diukur.
- **Nganggep cacah iterasi review minangka kartu skor individu:** luwih kerep sinyal sistem utawa komunikasi tinimbang pribadi.
- **Nampa pull request gedhe terus-terusan minangka ora bisa dihindari:** umume owah-owahan gedhe bisa dipecah luwih adoh tinimbang sing dianggep awal dening tim.
- **Nerapake ambane review seragam ora preduli risiko owah-owahan:** mbuwang pengawasan ing owah-owahan risiko kurang nalika bisa kurang ngawasi sing risiko dhuwur.
- **Ngukur kacepetan review nanging ora tau mriksa apa pengawasan nyata mudhun bareng:** cara paling umum kulawarga metrik iki diakali kanthi ora sengaja.

## Model kematangan

- **Tingkat 1, Miwiti:** Metrik review ora dilacak; distribusi beban review lan ukuran pull request ora katon.
- **Tingkat 2, Ngembangake:** Sawetara data kacepetan review ana saka standar platform, nanging ora ana pager pengaman kualitas lan ora ana manajemen aktif beban reviewer.
- **Tingkat 3, Standarisasi:** Time to first review, ukuran pull request, lan beban reviewer dilacak kanthi konsisten, kanthi pager pengaman kualitas eksplisit dipasangake marang perbaikan kacepetan.
- **Tingkat 4, Ngatur:** Beban reviewer diseimbangake maneh kanthi aktif liwat rotasi lan nuduhake pengetahuan; pola cacah-iterasi diselidiki ing tingkat proses tinimbang tingkat individu.
- **Tingkat 5, Orkestrasi:** Metrik tahap review langsung dadi dhasar investasi proses, lan organisasi bisa nuduhake perbaikan bebarengan ing kacepetan review lan asil kualitas sing gegandhengan karo review sajrone periode sing dawa.

## Gagasan kanggo dirembug

1. Pira median time to first review kita saiki, lan wektu kuwi sejatine lunga menyang ngendi?
2. Apa beban review kita kakumpul ing sawetara wong, lan apa risikone yen salah siji ora ana?
3. Apa kita tau nambah kacepetan review kanthi ngorbanake pengawasan nyata, sanajan ora sengaja?
4. Pira median ukuran pull request kita, lan pira luwih cilik umume owah-owahan bisa kanthi realistis?
5. Apa kita nganggep cacah iterasi review dhuwur minangka sinyal sistem utawa pangadilan individu?

## Poin utama

- **Time to first review** biasane tuas tunggal paling gedhe ing njero tahap review, luwih saka dawane rembugan review dhewe.
- **Pull request sing luwih cilik** nambah kacepetan review lan ketelitian review bebarengan.
- **Ora imbang beban reviewer** iku umum lan biasane ora katon tanpa pangukuran langsung; nggawe bottleneck lan risiko burnout.
- Pasangna saben metrik kacepetan review karo **pager pengaman kualitas** eksplisit kanggo nyekel risiko pangakalan stempel karet sing utamane cenderung dialami kulawarga metrik iki.
- Gunakna **cacah iterasi review** kanggo ndiagnosis gesekan tingkat sistem, dudu kanggo ngadili penulis utawa reviewer individu.

## Referensi lan bacaan luwih lengkap

- *Accelerate: The Science of Lean Software and DevOps*, dening Nicole Forsgren, Jez Humble, lan Gene Kim (praktik code review lan hubungane karo kinerja pangiriman).
- Riset *Modern Code Review* dening Alberto Bacchelli lan Christian Bird (studi empiris praktik code review ing skala).
- *Peer Reviews in Software: A Practical Guide*, dening Karl E. Wiegers (desain proses review lan kompromine).
- *The Principles of Product Development Flow*, dening Donald G. Reinertsen (nalar ukuran batch sing ditrapake ing ukuran pull request).
